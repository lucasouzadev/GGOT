package app.ggot.backend;

import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.SecureRandom;
import java.sql.DriverManager;
import java.time.Duration;
import java.util.HexFormat;
import java.util.Map;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.springframework.boot.builder.SpringApplicationBuilder;
import org.springframework.boot.web.server.context.WebServerApplicationContext;
import org.springframework.core.env.MapPropertySource;
import org.testcontainers.containers.GenericContainer;
import org.testcontainers.containers.wait.strategy.Wait;
import org.testcontainers.utility.DockerImageName;
import org.testcontainers.utility.MountableFile;

import static org.assertj.core.api.Assertions.assertThat;

class DatabaseMigrationTest {
    private static final String IMAGE =
        "postgres:18.7@sha256:64c8b0d31e4ab6ea665e8426ea406a94bf52de3c05b3a4a8bf713704eefa9328";

    @Test
    void migratesFreshDatabaseAndRecoversReadinessAfterDatabaseUnavailable() throws Exception {
        try (var db = newDatabase()) {
            db.container().start();
            try (var application = new SpringApplicationBuilder(GgotApplication.class)
                    .profiles("db").initializers(context -> context.getEnvironment().getPropertySources()
                        .addFirst(new MapPropertySource("testDatabase", Map.of(
                            "server.port", "0",
                            "GGOT_DB_URL", db.url(),
                            "GGOT_DB_APP_PASSWORD", db.appPassword(),
                            "GGOT_DB_MIGRATOR_PASSWORD", db.migratorPassword())))).run();
                 var client = HttpClient.newHttpClient()) {
                int port = ((WebServerApplicationContext) application).getWebServer().getPort();
                assertProbe(client, port, "readiness", 200, "UP");
                assertThat(state(db, "initialized")).isEqualTo("v1");
                var docker = db.container().getDockerClient();
                String id = db.container().getContainerId();
                docker.pauseContainerCmd(id).exec();
                try {
                    assertProbe(client, port, "readiness", 503, "DOWN");
                    assertProbe(client, port, "liveness", 200, "UP");
                } finally {
                    docker.unpauseContainerCmd(id).exec();
                }
                assertProbe(client, port, "readiness", 200, "UP");
                assertThat(state(db, "initialized")).isEqualTo("v1");
            }
        }
    }

    @Test
    void upgradesFromV1AndRetainsExistingRows() throws Exception {
        try (var db = newDatabase()) {
            db.container().start();
            flyway(db, "1").migrate();
            try (var connection = DriverManager.getConnection(db.url(), "ggot_migrator", db.migratorPassword());
                 var statement = connection.prepareStatement("INSERT INTO ggot.bootstrap_state VALUES (?, ?)")) {
                statement.setString(1, "upgrade-verify");
                statement.setString(2, "preserved");
                statement.executeUpdate();
            }
            var upgrade = flyway(db, "2");
            assertThat(upgrade.migrate().migrationsExecuted).isEqualTo(1);
            assertThat(state(db, "upgrade-verify")).isEqualTo("preserved");
            upgrade.validate();
            assertThat(upgrade.migrate().migrationsExecuted).isZero();
        }
    }

    private static Flyway flyway(Database db, String target) {
        return Flyway.configure().dataSource(db.url(), "ggot_migrator", db.migratorPassword())
            .defaultSchema("ggot").schemas("ggot").createSchemas(false).target(target).load();
    }

    private static String state(Database db, String name) throws Exception {
        try (var connection = DriverManager.getConnection(db.url(), "ggot_app", db.appPassword());
             var statement = connection.prepareStatement(
                 "SELECT value FROM ggot.bootstrap_state WHERE name = ? AND updated_at IS NOT NULL")) {
            statement.setString(1, name);
            try (var result = statement.executeQuery()) {
                assertThat(result.next()).isTrue();
                return result.getString(1);
            }
        }
    }

    private static void assertProbe(HttpClient client, int port, String group, int status, String state)
            throws Exception {
        var uri = URI.create("http://127.0.0.1:" + port + "/actuator/health/" + group);
        var request = HttpRequest.newBuilder(uri).timeout(Duration.ofSeconds(8)).GET().build();
        var response = client.send(request, HttpResponse.BodyHandlers.ofString());
        assertThat(response.statusCode()).isEqualTo(status);
        assertThat(response.body()).isEqualTo("{\"status\":\"" + state + "\"}");
    }

    private static Database newDatabase() {
        String appPassword = password();
        String migratorPassword = password();
        var roles = Path.of("../../infra/postgres/10-roles.sh").toAbsolutePath().normalize();
        assertThat(Files.isRegularFile(roles)).isTrue();
        var container = new GenericContainer<>(DockerImageName.parse(IMAGE))
            .withEnv("POSTGRES_DB", "ggot")
            .withEnv("POSTGRES_USER", "postgres")
            .withEnv("POSTGRES_PASSWORD", password())
            .withEnv("GGOT_DB_APP_PASSWORD", appPassword)
            .withEnv("GGOT_DB_MIGRATOR_PASSWORD", migratorPassword)
            .withCopyFileToContainer(MountableFile.forHostPath(roles), "/docker-entrypoint-initdb.d/10-roles.sh")
            .withExposedPorts(5432)
            .waitingFor(Wait.forListeningPort().withStartupTimeout(Duration.ofSeconds(90)));
        return new Database(container, appPassword, migratorPassword);
    }

    private static String password() {
        var bytes = new byte[24];
        new SecureRandom().nextBytes(bytes);
        return HexFormat.of().formatHex(bytes);
    }

    private record Database(GenericContainer<?> container, String appPassword, String migratorPassword)
            implements AutoCloseable {
        String url() {
            return "jdbc:postgresql://" + container.getHost() + ":" + container.getMappedPort(5432) + "/ggot";
        }

        @Override
        public void close() {
            container.close();
        }
    }
}
