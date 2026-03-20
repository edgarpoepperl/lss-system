-- ---------------------------------
-- LEADS
-- ---------------------------------

CREATE TABLE IF NOT EXISTS leads (
    id SERIAL PRIMARY KEY,
    name TEXT,
    email TEXT,
    phone TEXT,
    message TEXT,
    status TEXT,
    score INTEGER,
    analysis JSONB
);

-- ---------------------------------
-- CATALOG
-- ---------------------------------

CREATE TABLE IF NOT EXISTS catalog_items (
    id SERIAL PRIMARY KEY,
    key TEXT,
    name TEXT,
    description TEXT
);

CREATE TABLE IF NOT EXISTS catalog_prices (
    id SERIAL PRIMARY KEY,
    catalog_item_id INTEGER,
    price_net NUMERIC,
    is_active BOOLEAN DEFAULT true
);

CREATE TABLE IF NOT EXISTS catalog_keywords (
    id SERIAL PRIMARY KEY,
    catalog_item_id INTEGER,
    keyword TEXT
);

-- ---------------------------------
-- INTENT TRAINING
-- ---------------------------------

CREATE TABLE IF NOT EXISTS intent_training (
    id SERIAL PRIMARY KEY,
    example_text TEXT,
    intent_key TEXT
);

-- ---------------------------------
-- PROJECT QUESTIONS
-- ---------------------------------

CREATE TABLE IF NOT EXISTS project_questions (
    id SERIAL PRIMARY KEY,
    project_key TEXT,
    question TEXT,
    type TEXT,
    options TEXT[],
    position INTEGER DEFAULT 0
);