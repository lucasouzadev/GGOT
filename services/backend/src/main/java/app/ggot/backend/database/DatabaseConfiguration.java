package app.ggot.backend.database;

import java.sql.SQLException;
import javax.sql.DataSource;
import org.flywaydb.core.Flyway;
import org.postgresql.ds.PGSimpleDataSource;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.health.contributor.Health;
import org.springframework.boot.health.contributor.HealthIndicator;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;

@Configuration(proxyBeanMethods = false)
@Profile("db")
class DatabaseConfiguration {
    @Bean(initMethod = "migrate")
    Flyway migration(@Value("${ggot.database.url}") String url,
                     @Value("${ggot.database.migrator-user}") String user,
                     @Value("${ggot.database.migrator-password}") String password) {
        return Flyway.configure().dataSource(dataSource(url, user, password))
            .defaultSchema("ggot").schemas("ggot").createSchemas(false).load();
    }

    @Bean
    DataSource applicationDataSource(
            @Value("${ggot.database.url}") String url,
            @Value("${ggot.database.app-user}") String user,
            @Value("${ggot.database.app-password}") String password) {
        return dataSource(url, user, password);
    }

    @Bean
    HealthIndicator databaseHealthIndicator(Flyway migration, DataSource source) {
        return () -> {
            try (var connection = source.getConnection();
                 var statement = connection.prepareStatement(
                     "SELECT 1 FROM ggot.bootstrap_state WHERE name = 'initialized'")) {
                statement.setQueryTimeout(2);
                try (var rows = statement.executeQuery()) {
                    return rows.next() ? Health.up().build() : Health.down().build();
                }
            } catch (SQLException error) {
                return Health.down().build();
            }
        };
    }

    private static PGSimpleDataSource dataSource(String url, String user, String password) {
        var source = new PGSimpleDataSource();
        source.setUrl(url);
        source.setUser(user);
        source.setPassword(password);
        source.setConnectTimeout(2);
        source.setSocketTimeout(2);
        return source;
    }
}
