CREATE TABLE ggot.users (
    id uuid PRIMARY KEY,
    issuer text NOT NULL,
    subject text NOT NULL,
    status text NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'SUSPENDED', 'DELETING', 'DELETED')),
    created_at timestamptz NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (issuer, subject)
);

CREATE TABLE ggot.profiles (
    user_id uuid PRIMARY KEY REFERENCES ggot.users (id),
    handle_normalized text NOT NULL UNIQUE,
    display_name text NOT NULL,
    bio text NOT NULL DEFAULT '',
    visibility text NOT NULL DEFAULT 'PRIVATE' CHECK (visibility IN ('PRIVATE', 'FOLLOWERS', 'PUBLIC')),
    version bigint NOT NULL DEFAULT 1
);

CREATE TABLE ggot.sessions (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id uuid NOT NULL REFERENCES ggot.users (id),
    provider_sid text NOT NULL,
    state text NOT NULL DEFAULT 'ACTIVE' CHECK (state IN ('ACTIVE', 'REVOKED')),
    expires_at timestamptz NOT NULL,
    revoked_at timestamptz,
    UNIQUE (provider_sid)
);

GRANT SELECT, INSERT ON ggot.users, ggot.profiles TO ggot_app;
-- The account row is locked while establishing a session, including concurrent first logins.
GRANT UPDATE (status) ON ggot.users TO ggot_app;
GRANT SELECT, INSERT ON ggot.sessions TO ggot_app;
GRANT UPDATE (expires_at) ON ggot.sessions TO ggot_app;
