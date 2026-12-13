package app.ggot.backend.identity;

import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.sql.SQLException;
import javax.sql.DataSource;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Profile;
import org.springframework.http.CacheControl;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@Profile("db")
@ConditionalOnProperty("ggot.identity.issuer")
class IdentityController {
    private final IdentityStore store;

    IdentityController(DataSource dataSource) {
        this.store = new IdentityStore(dataSource);
    }

    @GetMapping("/api/v1/me")
    ResponseEntity<IdentityStore.ProfileView> me(@AuthenticationPrincipal Jwt jwt) throws SQLException {
        var result = store.loadOrEnroll(jwt.getIssuer().toString(), jwt.getSubject(),
            jwt.getClaimAsString("sid"), jwt.getExpiresAt());
        return ResponseEntity.ok()
            .cacheControl(CacheControl.noStore())
            .eTag("\"" + result.version() + "\"")
            .body(result.profile());
    }

    @ExceptionHandler(IdentityStore.SessionRejected.class)
    void sessionRejected(HttpServletResponse response) throws IOException {
        IdentityProblem.write(response, 401, "Unauthorized", "authentication_required");
    }

    @ExceptionHandler(SQLException.class)
    void databaseUnavailable(HttpServletResponse response) throws IOException {
        IdentityProblem.write(response, 503, "Service Unavailable", "identity_unavailable");
    }
}
