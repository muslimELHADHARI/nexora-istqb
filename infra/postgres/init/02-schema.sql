-- NEXORA Corporate Portal - Core Database Schema

CREATE TABLE IF NOT EXISTS employees (
    employee_id     INTEGER PRIMARY KEY,
    first_name      VARCHAR(80) NOT NULL,
    last_name       VARCHAR(80) NOT NULL,
    corporate_email VARCHAR(120) UNIQUE NOT NULL,
    department      VARCHAR(80) NOT NULL,
    position        VARCHAR(100) NOT NULL,
    personal_phone  VARCHAR(40) NOT NULL,
    salary          NUMERIC(10, 2) NOT NULL,
    hr_notes        TEXT NOT NULL DEFAULT '',
    bio             TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS users (
    user_id         SERIAL PRIMARY KEY,
    employee_id     INTEGER UNIQUE NOT NULL REFERENCES employees(employee_id) ON DELETE CASCADE,
    username        VARCHAR(60) UNIQUE NOT NULL,
    password_hash   VARCHAR(255) NOT NULL,
    role            VARCHAR(20) NOT NULL CHECK (role IN ('employee', 'manager', 'admin')),
    account_status  VARCHAR(20) NOT NULL DEFAULT 'active' CHECK (account_status IN ('active', 'suspended')),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS user_sessions (
    session_id      VARCHAR(128) PRIMARY KEY,
    user_id         INTEGER NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at      TIMESTAMPTZ NOT NULL,
    is_active       BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE IF NOT EXISTS audit_events (
    event_id        SERIAL PRIMARY KEY,
    user_id         INTEGER REFERENCES users(user_id) ON DELETE SET NULL,
    username        VARCHAR(60),
    event_type      VARCHAR(60) NOT NULL,
    target_resource VARCHAR(120),
    details         TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_employees_dept ON employees(department);
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_sessions_user ON user_sessions(user_id);
