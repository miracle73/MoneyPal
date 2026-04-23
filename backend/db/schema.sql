-- MoneyPal database schema (run via AWS RDS Query Editor against your Aurora cluster)

CREATE TABLE IF NOT EXISTS users (
    id          VARCHAR PRIMARY KEY,
    name        VARCHAR,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS financial_profiles (
    id          SERIAL PRIMARY KEY,
    user_id     VARCHAR NOT NULL,
    income      DOUBLE PRECISION DEFAULT 0,
    expenses    DOUBLE PRECISION DEFAULT 0,
    debt        DOUBLE PRECISION DEFAULT 0,
    savings     DOUBLE PRECISION DEFAULT 0,
    goals       JSONB DEFAULT '[]'::jsonb,
    metrics     JSONB DEFAULT '{}'::jsonb,
    updated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_profiles_user ON financial_profiles(user_id);

CREATE TABLE IF NOT EXISTS conversations (
    id          SERIAL PRIMARY KEY,
    user_id     VARCHAR NOT NULL,
    role        VARCHAR,
    agent       VARCHAR,
    content     TEXT,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_conv_user ON conversations(user_id);

CREATE TABLE IF NOT EXISTS action_plans (
    id          SERIAL PRIMARY KEY,
    user_id     VARCHAR NOT NULL,
    plan        JSONB,
    progress    JSONB DEFAULT '{}'::jsonb,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_plans_user ON action_plans(user_id);
