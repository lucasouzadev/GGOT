#!/usr/bin/env python3
"""Verify the disposable OIDC provider contract. Not a product auth client."""

import base64
from contextlib import ExitStack
import hashlib
import hmac
from html.parser import HTMLParser
from http.cookiejar import CookieJar
import json
import os
from pathlib import Path
import secrets
import ssl
import struct
import subprocess
import tempfile
import time
import traceback
from urllib.error import HTTPError
from urllib.parse import parse_qs, quote, urlencode, urljoin, urlsplit
from urllib.request import HTTPCookieProcessor, HTTPRedirectHandler, HTTPSHandler, ProxyHandler, Request, build_opener

import jwt


IDP = "https://127.0.0.1:18443"
MAIL = "http://127.0.0.1:18025"
REALM = "ggot-sandbox"
ISSUER = f"{IDP}/realms/{REALM}"
ADMIN = f"{IDP}/admin/realms/{REALM}"
OIDC = f"{ISSUER}/protocol/openid-connect"
CALLBACK = "http://127.0.0.1:18081/callback"
CLIENT = "ggot-sandbox-client"
USERNAME = "sandbox-member"
EMAIL = "member@example.invalid"
TOKEN_LIFETIME = 20
KEYCLOAK_IMAGE = "docker.io/keycloak/keycloak@sha256:410dba713cf9941eb26caf66ab3e382d7a5600b478906f476345503432cfaa51"
MAILPIT_IMAGE = "docker.io/axllent/mailpit@sha256:c95e8356f55b65520e8b7fd4d74d3e2d06e4a83513f639e316b1e592fbd52646"


class CheckFailed(Exception):
    pass


def check(condition, message):
    if not condition:
        raise CheckFailed(message)


class LocalRedirects(HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, target):
        parts = urlsplit(target)
        if (parts.scheme, parts.netloc) != ("https", "127.0.0.1:18443"):
            # Capture the registered redirect without sending the code to an HTTP server.
            return None
        return super().redirect_request(request, fp, code, msg, headers, target)


def browser():
    trust = ssl.create_default_context(cafile=os.environ["OIDC_SANDBOX_CERTIFICATE"])
    return build_opener(ProxyHandler({}), HTTPSHandler(context=trust),
                        HTTPCookieProcessor(CookieJar()), LocalRedirects())


def request(url, *, opener=None, method=None, form=None, payload=None, bearer=None):
    headers = {}
    data = None
    if form is not None:
        data = urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if bearer:
        headers["Authorization"] = "Bearer " + bearer
    client = opener or browser()
    try:
        response = client.open(Request(url, data=data, headers=headers, method=method), timeout=8)
    except HTTPError as error:
        response = error
    with response:
        return response.code, response.headers, response.read()


def api(url, status=200, **kwargs):
    actual, _, data = request(url, **kwargs)
    check(actual == status, f"Unexpected HTTP response ({actual}; expected {status})")
    return json.loads(data) if data else None


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.forms = {}
        self.links = []
        self.feed(body.decode() if isinstance(body, bytes) else body)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "form" and attrs.get("id") and attrs.get("action"):
            self.forms[attrs["id"]] = attrs["action"]
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])


def post_form(session, response, form_id, values):
    status, _, body = response
    check(status == 200, f"{form_id}: expected a page, got HTTP {status}")
    action = Page(body).forms.get(form_id)
    check(action, f"Expected form {form_id} was absent")
    action = urljoin(IDP, action)
    check(action.startswith(f"{ISSUER}/login-actions/"), "Form action is outside the sandbox realm")
    return request(action, opener=session, form=values)


def docker(*arguments, env=None):
    subprocess.run(["docker", *arguments], env=env, check=True, stdout=subprocess.DEVNULL)


def start_sandbox(stack, admin_password):
    tls_dir = Path(stack.enter_context(tempfile.TemporaryDirectory(prefix="ggot-oidc-tls-")))
    cert = tls_dir / "cert.pem"
    key = tls_dir / "key.pem"
    subprocess.run(
        ["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
         "-subj", "/CN=ggot-oidc-sandbox", "-addext", "subjectAltName=IP:127.0.0.1",
         "-keyout", str(key), "-out", str(cert)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    key.chmod(0o644)  # The container reads this key through a read-only mount.
    os.environ["OIDC_SANDBOX_CERTIFICATE"] = str(cert)
    network = "ggot-oidc-proof"
    for image in (KEYCLOAK_IMAGE, MAILPIT_IMAGE):
        docker("pull", image)
    docker("network", "create", network)
    stack.callback(docker, "network", "rm", network)

    docker("run", "--detach", "--name", "ggot-oidc-mail", "--network", network,
           "--publish", "127.0.0.1:18025:8025", MAILPIT_IMAGE)
    stack.callback(docker, "rm", "--force", "ggot-oidc-mail")

    env = dict(os.environ, KC_BOOTSTRAP_ADMIN_USERNAME="sandbox-admin",
               KC_BOOTSTRAP_ADMIN_PASSWORD=admin_password)
    docker("run", "--detach", "--name", "ggot-oidc-idp", "--network", network,
           "--publish", "127.0.0.1:18443:8443", "--env", "KC_BOOTSTRAP_ADMIN_USERNAME",
           "--env", "KC_BOOTSTRAP_ADMIN_PASSWORD",
           "--volume", f"{cert}:/opt/keycloak/conf/sandbox-cert.pem:ro",
           "--volume", f"{key}:/opt/keycloak/conf/sandbox-key.pem:ro", KEYCLOAK_IMAGE,
           "start-dev", f"--hostname={IDP}", "--http-enabled=false",
           "--https-certificate-file=/opt/keycloak/conf/sandbox-cert.pem",
           "--https-certificate-key-file=/opt/keycloak/conf/sandbox-key.pem", env=env)
    stack.callback(docker, "rm", "--force", "ggot-oidc-idp")

    deadline = time.monotonic() + 90
    last_probe = "not run"
    while time.monotonic() < deadline:
        try:
            status, _, _ = request(f"{IDP}/realms/master/.well-known/openid-configuration")
            if status == 200:
                return
            last_probe = f"HTTP {status}"
        except OSError as error:
            last_probe = type(error).__name__
        time.sleep(2)
    docker_state = subprocess.check_output(
        ["docker", "inspect", "--format", "{{.State.Status}} (exit {{.State.ExitCode}})", "ggot-oidc-idp"],
        text=True,
    ).strip()
    raise CheckFailed(f"Keycloak did not become ready ({docker_state}, {last_probe})")


def get_admin_token(admin_password):
    return api(f"{IDP}/realms/master/protocol/openid-connect/token", form={
        "grant_type": "password", "client_id": "admin-cli",
        "username": "sandbox-admin", "password": admin_password,
    })["access_token"]


def configure_realm(admin_password, password, otp_seed):
    admin = get_admin_token(admin_password)
    api(f"{IDP}/admin/realms", 201, bearer=admin, payload={
        "realm": REALM, "enabled": True, "sslRequired": "none",
        "resetPasswordAllowed": True, "accessTokenLifespan": TOKEN_LIFETIME,
        "revokeRefreshToken": True, "refreshTokenMaxReuse": 0,
        "smtpServer": {"host": "ggot-oidc-mail", "port": "1025",
                       "from": "sandbox@example.invalid", "auth": "false"},
        "clients": [{
            "clientId": CLIENT, "publicClient": True, "protocol": "openid-connect",
            "standardFlowEnabled": True, "directAccessGrantsEnabled": False,
            "redirectUris": [CALLBACK],
            "attributes": {"pkce.code.challenge.method": "S256"},
        }],
        "users": [{
            "username": USERNAME, "enabled": True, "email": EMAIL, "emailVerified": True,
            "firstName": "Synthetic", "lastName": "Member",
            "credentials": [
                {"type": "password", "value": password, "temporary": False},
                {"type": "otp", "userLabel": "Sandbox authenticator",
                 "credentialData": json.dumps({"subType": "totp", "digits": 6, "counter": 0,
                                               "period": 30, "algorithm": "HmacSHA1"}),
                 "secretData": json.dumps({"value": otp_seed})},
            ],
        }],
    })

    flows = f"{ADMIN}/authentication/flows"
    api(f"{flows}/reset%20credentials/copy", 201, bearer=admin, payload={"newName": "sandbox-reset"})
    executions = f"{flows}/sandbox-reset/executions"
    steps = api(executions, bearer=admin)
    otp = next(step for step in steps if step.get("displayName", "").endswith("Reset - Conditional OTP"))
    api(executions, 204, method="PUT", bearer=admin, payload={**otp, "requirement": "DISABLED"})
    sender = next(step for step in steps if step.get("providerId") == "reset-credential-email")
    api(f"{ADMIN}/authentication/executions/{sender['id']}/config", 201, bearer=admin,
        payload={"alias": "sandbox-force-login", "config": {"force-login": "true"}})
    api(ADMIN, 204, method="PUT", bearer=admin, payload={"resetCredentialsFlow": "sandbox-reset"})


class Authorize:
    def __init__(self):
        self.state = secrets.token_urlsafe(24)
        self.nonce = secrets.token_urlsafe(24)
        self.verifier = secrets.token_urlsafe(48)
        digest = hashlib.sha256(self.verifier.encode()).digest()
        self.query = {
            "client_id": CLIENT, "scope": "openid", "response_type": "code",
            "state": self.state, "nonce": self.nonce, "redirect_uri": CALLBACK,
            "code_challenge": base64.urlsafe_b64encode(digest).decode().rstrip("="),
            "code_challenge_method": "S256",
        }

    def start(self, session, **changes):
        return request(f"{OIDC}/auth?" + urlencode({**self.query, **changes}), opener=session)

    def exchange(self, response, verifier, expected=200):
        status, headers, _ = response
        check(status in (302, 303), "Authorization response did not reach the callback")
        callback = headers.get("Location", "")
        check(callback.startswith(CALLBACK + "?"), "Unexpected authorization callback")
        fields = parse_qs(urlsplit(callback).query)
        check(fields.get("state") == [self.state] and len(fields.get("code", [])) == 1,
              "Invalid callback state or missing authorization code")
        return api(f"{OIDC}/token", expected, form={
            "grant_type": "authorization_code", "client_id": CLIENT,
            "code": fields["code"][0], "redirect_uri": CALLBACK, "code_verifier": verifier,
        })


class Authenticator:
    def __init__(self, seed):
        self.seed = seed
        self.last_counter = -1

    def code(self):
        counter = int(time.time()) // 30
        if counter == self.last_counter:
            time.sleep((counter + 1) * 30 - time.time() + 0.2)
            counter = int(time.time()) // 30
        self.last_counter = counter
        mac = hmac.digest(self.seed.encode(), struct.pack(">Q", counter), "sha1")
        offset = mac[-1] & 15
        value = int.from_bytes(mac[offset:offset + 4], "big") & 0x7fffffff
        return f"{value % 1_000_000:06d}"


def login(password, authenticator, *, valid_verifier=True):
    session = browser()
    auth = Authorize()
    response = post_form(session, auth.start(session), "kc-form-login",
                         {"username": USERNAME, "password": password})
    response = post_form(session, response, "kc-otp-login-form", {"otp": authenticator.code()})
    verifier = auth.verifier if valid_verifier else secrets.token_urlsafe(48)
    tokens = auth.exchange(response, verifier, 200 if valid_verifier else 400)
    return auth, tokens


def refresh(token, expected=200):
    return api(f"{OIDC}/token", expected, form={
        "grant_type": "refresh_token", "client_id": CLIENT, "refresh_token": token,
    })


def validate_token(auth, token):
    header = jwt.get_unverified_header(token)
    keys = api(f"{OIDC}/certs")["keys"]
    key = jwt.PyJWK(next(key for key in keys if key["kid"] == header["kid"])).key
    policy = {"algorithms": ["RS256"], "issuer": ISSUER, "audience": CLIENT,
              "options": {"require": ["iss", "aud", "exp", "nonce", "sub", "sid"]}}
    claims = jwt.decode(token, key, **policy)
    check(claims["nonce"] == auth.nonce, "Wrong OIDC nonce")
    for name, changed, expected in (
        ("issuer", {"issuer": f"{IDP}/realms/other"}, jwt.InvalidIssuerError),
        ("audience", {"audience": "unrelated-synthetic-client"}, jwt.InvalidAudienceError),
        ("algorithm", {"algorithms": ["RS512"]}, jwt.InvalidAlgorithmError),
    ):
        try:
            jwt.decode(token, key, **{**policy, **changed})
        except expected:
            print(f"PASS token_{name} policy rejection", flush=True)
        else:
            raise CheckFailed(f"Token unexpectedly passed {name} policy")
    return claims, key, policy


def delay_for_expiry(token, claims, key, policy):
    wait = max(0, claims["exp"] - time.time() + 1)
    check(wait <= TOKEN_LIFETIME + 2, "Unexpected token lifetime")
    time.sleep(wait)
    try:
        jwt.decode(token, key, **policy)
    except jwt.ExpiredSignatureError:
        print("PASS token expiry rejection", flush=True)
    else:
        raise CheckFailed("An expired ID token was accepted")


def recover(password, authenticator):
    session = browser()
    auth = Authorize()
    _, _, page = auth.start(session)
    reset = next(urljoin(IDP, link) for link in Page(page).links
                 if urljoin(IDP, link).startswith(f"{ISSUER}/login-actions/reset-credentials?"))
    response = post_form(session, request(reset, opener=session), "kc-reset-password-form",
                         {"username": USERNAME})
    check(response[0] == 200, "Password reset initiation did not return a page")
    deadline = time.monotonic() + 20
    messages = []
    while time.monotonic() < deadline and not messages:
        messages = api(f"{MAIL}/api/v1/messages").get("messages") or []
        if not messages:
            time.sleep(1)
    check(len(messages) == 1, "Expected one sandbox recovery email")
    message = api(f"{MAIL}/api/v1/message/{quote(messages[0]['ID'], safe='')}")
    link = next(url for url in Page(message["HTML"]).links
                if url.startswith(f"{ISSUER}/login-actions/action-token?"))
    result = post_form(session, request(link, opener=session), "kc-passwd-update-form",
                       {"password-new": password, "password-confirm": password})
    check(not result[1].get("Location", "").startswith(CALLBACK + "?"),
          "Recovery returned a callback without fresh authentication")
    check(result[0] == 200, "Password update did not return a confirmation page")
    login(password, authenticator)
    print("PASS recovery through sandbox email and fresh password plus MFA", flush=True)


def prove(admin_password, password, authenticator):
    status, headers, _ = Authorize().start(browser(), redirect_uri="http://127.0.0.1:18081/unregistered")
    check(status == 400 and not headers.get("Location"), "Unregistered redirect was not rejected")
    _, rejected = login(password, authenticator, valid_verifier=False)
    check(rejected.get("error") == "invalid_grant", "Wrong PKCE verifier was not rejected")
    auth, tokens = login(password, authenticator)
    print("PASS registered redirect, PKCE S256, callback state and MFA", flush=True)

    claims, key, policy = validate_token(auth, tokens["id_token"])
    original = tokens["refresh_token"]
    rotated = refresh(original)["refresh_token"]
    check(rotated != original, "Refresh did not rotate")
    check(refresh(original, 400).get("error") == "invalid_grant", "Previous refresh was not rejected")
    status, _, _ = request(f"{OIDC}/token", form={
        "grant_type": "refresh_token", "client_id": CLIENT, "refresh_token": rotated,
    })
    check(status in (200, 400), "Could not determine the effect on the refresh family")
    print(f"PASS refresh rotation and previous-token rejection; newer token HTTP {status}", flush=True)

    _, recent = login(password, authenticator)
    recent_claims = jwt.decode(recent["id_token"], key, **policy)
    sid = recent_claims["sid"]
    subject = recent_claims["sub"]
    check(isinstance(sid, str) and sid and subject == claims["sub"], "Invalid sandbox session identity")
    admin = get_admin_token(admin_password)
    sessions_url = f"{ADMIN}/users/{quote(subject, safe='')}/sessions"
    sessions = api(sessions_url, bearer=admin)
    check(any(session["id"] == sid for session in sessions), "ID token sid did not identify a provider session")
    api(f"{ADMIN}/sessions/{quote(sid, safe='')}", 204, method="DELETE", bearer=admin)
    sessions = api(sessions_url, bearer=admin)
    check(all(session["id"] != sid for session in sessions), "Provider session was not removed")
    check(refresh(recent["refresh_token"], 400).get("error") == "invalid_grant",
          "The revoked session could still use its refresh token")
    print("PASS sid association and provider session revocation", flush=True)
    delay_for_expiry(tokens["id_token"], claims, key, policy)
    recover(secrets.token_urlsafe(24), authenticator)


def main():
    stage = "container setup"
    try:
        with ExitStack() as stack:
            admin_password = secrets.token_urlsafe(24)
            password = secrets.token_urlsafe(24)
            otp_seed = secrets.token_urlsafe(20)
            start_sandbox(stack, admin_password)
            stage = "realm fixture"
            configure_realm(admin_password, password, otp_seed)
            print("PASS sandbox fixture with MFA and recovery configured", flush=True)
            stage = "provider verification"
            prove(admin_password, password, Authenticator(otp_seed))
    except CheckFailed as error:
        raise SystemExit(f"FAIL {stage}: {error}") from None
    except Exception as error:
        # Do not print tracebacks, response bodies, URLs with query strings, or test credentials.
        frames = traceback.extract_tb(error.__traceback__)
        failed = frames[-1]
        raise SystemExit(f"FAIL {stage}: {type(error).__name__} in {failed.name}:{failed.lineno}") from None


if __name__ == "__main__":
    main()
