CREATE TABLE ggot.bootstrap_state (
    name text PRIMARY KEY,
    value text NOT NULL
);

INSERT INTO ggot.bootstrap_state (name, value) VALUES ('initialized', 'v1');

GRANT SELECT ON ggot.bootstrap_state TO ggot_app;
