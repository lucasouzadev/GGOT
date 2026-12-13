package app.ggot.backend.identity;

import java.nio.file.Path;
import java.security.SecureRandom;
import java.time.Duration;
import java.time.Instant;
import java.util.HexFormat;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.postgresql.ds.PGSimpleDataSource;
import org.testcontainers.containers.GenericContainer;
import org.testcontainers.containers.wait.strategy.Wait;
import org.testcontainers.utility.DockerImageName;
import org.testcontainers.utility.MountableFile;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

class IdentityStoreIntegrationTest {
    @Test
    void provisionIsStableAndKeepsSessionBindingAndRevocation() throws Exception {
        String appPassword = password();
        String migratorPassword = password();
        String image = "postgres:18.7@sha256:64c8b0d31e4ab6ea665e8426ea406a94bf52de3c05b3a4a8bf713704eefa9328";
        Path roles = Path.of("../../infra/postgres/10-roles.sh").toAbsolutePath().normalize();
        try (var database = new GenericContainer<>(DockerImageName.parse(image))
                .withEnv("POSTGRES_DB", "ggot")
                .withEnv("POSTGRES_USER", "postgres")
                .withEnv("POSTGRES_PASSWORD", password())
                .withEnv("GGOT_DB_APP_PASSWORD", appPassword)
                .withEnv("GGOT_DB_MIGRATOR_PASSWORD", migratorPassword)
                .withCopyFileToContainer(MountableFile.forHostPath(roles), "/docker-entrypoint-initdb.d/10-roles.sh")
                .withExposedPorts(5432)
                .waitingFor(Wait.forListeningPort().withStartupTimeout(Duration.ofSeconds(90)))) {
            database.start();
            var url = "jdbc:postgresql://" + database.getHost() + ":" + database.getMappedPort(5432) + "/ggot";
            var migrator = source(url, "ggot_migrator", migratorPassword);
            Flyway.configure().dataSource(migrator).defaultSchema("ggot")
                .schemas("ggot").createSchemas(false).load().migrate();

            var store = new IdentityStore(source(url, "ggot_app", appPassword));
            var issuer = "https://idp.example.invalid";
            var expiry = Instant.now().plusSeconds(90);
            var member = store.loadOrEnroll(issuer, "april", "session-one", expiry);
            assertThat(member.profile().visibility()).isEqualTo("PRIVATE");
            assertThat(store.loadOrEnroll(issuer, "april", "session-one", expiry.plusSeconds(60)))
                .isEqualTo(member);
            assertThatThrownBy(() -> store.loadOrEnroll(issuer, "another", "session-one", expiry))
                .isInstanceOf(IdentityStore.SessionRejected.class);
            try (var connection = migrator.getConnection();
                 var sql = connection.prepareStatement("""
                    UPDATE ggot.sessions SET state = 'REVOKED', revoked_at = CURRENT_TIMESTAMP
                    WHERE provider_sid = ?
                    """)) {
                sql.setString(1, "session-one");
                assertThat(sql.executeUpdate()).isOne();
            }
            assertThatThrownBy(() -> store.loadOrEnroll(issuer, "april", "session-one", expiry))
                .isInstanceOf(IdentityStore.SessionRejected.class);
            assertThat(store.loadOrEnroll(issuer, "april", "session-two", expiry)).isEqualTo(member);
        }
    }

    private static PGSimpleDataSource source(String url, String user, String password) {
        var source = new PGSimpleDataSource();
        source.setUrl(url);
        source.setUser(user);
        source.setPassword(password);
        return source;
    }

    private static String password() {
        var random = new byte[24];
        new SecureRandom().nextBytes(random);
        return HexFormat.of().formatHex(random);
    }
}
