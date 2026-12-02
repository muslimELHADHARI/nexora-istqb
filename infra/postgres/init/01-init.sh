#!/bin/sh
set -eu

# Create the dedicated least-privilege runtime role for nexora-api
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    DO \$\$
    BEGIN
        IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = '${NEXORA_DB_APP_USER}') THEN
            CREATE ROLE ${NEXORA_DB_APP_USER} WITH LOGIN PASSWORD '${NEXORA_DB_APP_PASSWORD}';
        END IF;
    END
    \$\$;

    REVOKE ALL ON SCHEMA public FROM PUBLIC;
    GRANT USAGE ON SCHEMA public TO ${NEXORA_DB_APP_USER};
EOSQL

# Create schema tables
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" -f /opt/nexora/schema.sql

# Grant only required DML privileges (no DDL, no superuser) to nexora_app
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO ${NEXORA_DB_APP_USER};
    GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO ${NEXORA_DB_APP_USER};
EOSQL
