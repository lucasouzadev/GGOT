package app.ggot.backend.identity;

import java.sql.Connection;
import java.sql.SQLException;
import java.time.Instant;
import java.time.OffsetDateTime;
import java.time.ZoneOffset;
import java.util.UUID;
import javax.sql.DataSource;

final class IdentityStore {
    private final DataSource dataSource;

    IdentityStore(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    AccountView loadOrEnroll(String issuer, String subject, String sid, Instant expiresAt) throws SQLException {
        try (var connection = dataSource.getConnection()) {
            connection.setAutoCommit(false);
            try {
                UUID newId = UUID.randomUUID();
                insertAccount(connection, newId, issuer, subject);
                UUID id = requireActiveAccount(connection, issuer, subject);
                ensureProfile(connection, id);
                bindSession(connection, id, sid, expiresAt);
                var view = profile(connection, id);
                connection.commit();
                return view;
            } catch (SQLException | RuntimeException error) {
                try {
                    connection.rollback();
                } catch (SQLException rollbackError) {
                    error.addSuppressed(rollbackError);
                }
                throw error;
            }
        }
    }

    private static void insertAccount(Connection connection, UUID id, String issuer, String subject)
            throws SQLException {
        try (var statement = connection.prepareStatement("""
            INSERT INTO ggot.users (id, issuer, subject) VALUES (?, ?, ?)
            ON CONFLICT (issuer, subject) DO NOTHING
            """)) {
            statement.setObject(1, id);
            statement.setString(2, issuer);
            statement.setString(3, subject);
            statement.executeUpdate();
        }
    }

    private static UUID requireActiveAccount(Connection connection, String issuer, String subject)
            throws SQLException {
        try (var statement = connection.prepareStatement("""
            SELECT id, status FROM ggot.users WHERE issuer = ? AND subject = ? FOR UPDATE
            """)) {
            statement.setString(1, issuer);
            statement.setString(2, subject);
            try (var rows = statement.executeQuery()) {
                if (!rows.next() || !"ACTIVE".equals(rows.getString("status"))) {
                    throw new SessionRejected();
                }
                return rows.getObject("id", UUID.class);
            }
        }
    }

    private static void ensureProfile(Connection connection, UUID id) throws SQLException {
        try (var statement = connection.prepareStatement("""
            INSERT INTO ggot.profiles (user_id, handle_normalized, display_name) VALUES (?, ?, ?)
            ON CONFLICT (user_id) DO NOTHING
            """)) {
            statement.setObject(1, id);
            statement.setString(2, "membro-" + id.toString().replace("-", ""));
            statement.setString(3, "Novo jogador");
            statement.executeUpdate();
        }
    }

    private static void bindSession(Connection connection, UUID id, String sid, Instant expiresAt)
            throws SQLException {
        if (!expiresAt.isAfter(Instant.now())) {
            throw new SessionRejected();
        }
        try (var statement = connection.prepareStatement("""
            INSERT INTO ggot.sessions (user_id, provider_sid, expires_at) VALUES (?, ?, ?)
            ON CONFLICT (provider_sid) DO UPDATE
                SET expires_at = GREATEST(ggot.sessions.expires_at, EXCLUDED.expires_at)
                WHERE ggot.sessions.user_id = EXCLUDED.user_id
                  AND ggot.sessions.state = 'ACTIVE'
                  AND ggot.sessions.revoked_at IS NULL
            """)) {
            statement.setObject(1, id);
            statement.setString(2, sid);
            statement.setObject(3, OffsetDateTime.ofInstant(expiresAt, ZoneOffset.UTC));
            if (statement.executeUpdate() != 1) {
                throw new SessionRejected();
            }
        }
    }

    private static AccountView profile(Connection connection, UUID id) throws SQLException {
        try (var statement = connection.prepareStatement("""
            SELECT handle_normalized, display_name, bio, visibility, version
            FROM ggot.profiles WHERE user_id = ?
            """)) {
            statement.setObject(1, id);
            try (var rows = statement.executeQuery()) {
                if (!rows.next()) {
                    throw new SQLException("Profile row unavailable");
                }
                return new AccountView(new ProfileView(id, rows.getString(1), rows.getString(2),
                    rows.getString(3), rows.getString(4)), rows.getLong(5));
            }
        }
    }

    record AccountView(ProfileView profile, long version) {}
    record ProfileView(UUID id, String handle, String displayName, String bio, String visibility) {}
    static final class SessionRejected extends RuntimeException {}
}
