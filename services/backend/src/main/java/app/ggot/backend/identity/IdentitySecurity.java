package app.ggot.backend.identity;

import java.net.URI;
import java.time.Duration;
import java.time.Instant;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Profile;
import org.springframework.core.annotation.Order;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.oauth2.core.DelegatingOAuth2TokenValidator;
import org.springframework.security.oauth2.core.OAuth2Error;
import org.springframework.security.oauth2.core.OAuth2TokenValidatorResult;
import org.springframework.security.oauth2.jose.jws.SignatureAlgorithm;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.security.oauth2.jwt.JwtIssuerValidator;
import org.springframework.security.oauth2.jwt.JwtTimestampValidator;
import org.springframework.security.oauth2.jwt.NimbusJwtDecoder;
import org.springframework.security.web.SecurityFilterChain;

@Configuration(proxyBeanMethods = false)
class IdentitySecurity {
    @Bean
    @Profile("db")
    @Order(1)
    @ConditionalOnProperty("ggot.identity.issuer")
    SecurityFilterChain identityFilterChain(
            HttpSecurity http,
            @Value("${ggot.identity.issuer}") String issuer,
            @Value("${ggot.identity.jwks-uri}") String jwksUri,
            @Value("${ggot.identity.audience}") String audience,
            @Value("${ggot.identity.client-id}") String clientId) throws Exception {
        if (audience.isBlank() || clientId.isBlank() || audience.equals(clientId)) {
            throw new IllegalArgumentException("The resource audience must differ from the OIDC client");
        }
        requireHttps(issuer);
        requireHttps(jwksUri);
        var decoder = NimbusJwtDecoder.withJwkSetUri(jwksUri)
            .jwsAlgorithm(SignatureAlgorithm.RS256)
            .validateType(false)
            .build();
        decoder.setJwtValidator(new DelegatingOAuth2TokenValidator<>(
            new JwtIssuerValidator(issuer),
            new JwtTimestampValidator(Duration.ZERO),
            token -> validation(token, audience, clientId)
        ));
        return http.securityMatcher("/api/v1/me")
            .sessionManagement(session -> session.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(routes -> routes.anyRequest().authenticated())
            .exceptionHandling(errors -> errors.authenticationEntryPoint(IdentityProblem::unauthorized))
            .oauth2ResourceServer(server -> server.jwt(jwt -> jwt.decoder(decoder))
                .authenticationEntryPoint(IdentityProblem::unauthorized))
            .build();
    }

    @Bean
    @Order(2)
    SecurityFilterChain bootstrapFilterChain(HttpSecurity http) throws Exception {
        // Preserve the existing public bootstrap endpoints while Identity is disabled.
        return http.authorizeHttpRequests(routes -> routes.anyRequest().permitAll()).build();
    }

    private static void requireHttps(String location) {
        var uri = URI.create(location);
        if (!"https".equals(uri.getScheme()) || uri.getHost() == null ||
                uri.getUserInfo() != null || uri.getFragment() != null) {
            throw new IllegalArgumentException("OIDC endpoints must be configured as HTTPS URLs");
        }
    }

    static OAuth2TokenValidatorResult validation(Jwt token, String audience, String clientId) {
        boolean accessToken = "at+jwt".equalsIgnoreCase(String.valueOf(token.getHeaders().get("typ"))) ||
            "Bearer".equals(token.getClaims().get("typ"));
        Object authorizedClient = token.getClaims().get("client_id");
        if (authorizedClient == null) {
            authorizedClient = token.getClaims().get("azp");
        }
        if (accessToken && clientId.equals(authorizedClient) && token.getAudience() != null && token.getAudience().contains(audience)
                && token.getExpiresAt() != null && token.getExpiresAt().isAfter(Instant.now())
                && bounded(token.getSubject()) && bounded(token.getClaims().get("sid"))) {
            return OAuth2TokenValidatorResult.success();
        }
        return OAuth2TokenValidatorResult.failure(new OAuth2Error("invalid_token"));
    }

    private static boolean bounded(Object value) {
        return value instanceof String string && !string.isBlank() && string.length() <= 255;
    }
}
