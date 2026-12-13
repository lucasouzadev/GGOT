package app.ggot.backend.identity;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.util.UUID;
import org.springframework.security.core.AuthenticationException;

final class IdentityProblem {
    private IdentityProblem() {}

    static void unauthorized(HttpServletRequest request, HttpServletResponse response,
                             AuthenticationException exception) throws IOException {
        write(response, 401, "Unauthorized", "authentication_required");
    }

    static void write(HttpServletResponse response, int status, String title, String code) throws IOException {
        response.setStatus(status);
        response.setHeader("Cache-Control", "no-store");
        if (status == 401) {
            response.setHeader("WWW-Authenticate", "Bearer");
        }
        response.setContentType("application/problem+json");
        response.getWriter().write("""
            {"type":"about:blank","title":"%s","status":%d,"detail":"%s","instance":"/api/v1/me","code":"%s","traceId":"%s"}
            """.formatted(title, status, title, code, UUID.randomUUID()));
    }
}
