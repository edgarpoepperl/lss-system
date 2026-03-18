CREATE TABLE project_types (
id SERIAL PRIMARY KEY,
key VARCHAR(120) UNIQUE NOT NULL,
name VARCHAR(255) NOT NULL,
description TEXT
);

CREATE TABLE categories (
id SERIAL PRIMARY KEY,
parent_id INTEGER REFERENCES categories(id),
name VARCHAR(120) NOT NULL,
slug VARCHAR(120) UNIQUE NOT NULL
);

CREATE TABLE catalog_items (
id SERIAL PRIMARY KEY,
category_id INTEGER REFERENCES categories(id),
key VARCHAR(120) UNIQUE NOT NULL,
sku VARCHAR(120),
name VARCHAR(255) NOT NULL,
description TEXT,
item_type VARCHAR(50),
unit VARCHAR(50) DEFAULT 'Projekt',
is_active BOOLEAN DEFAULT TRUE,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE catalog_prices (
id SERIAL PRIMARY KEY,
catalog_item_id INTEGER REFERENCES catalog_items(id),
price_list VARCHAR(100) DEFAULT 'standard',
price_net NUMERIC(12,2) NOT NULL,
valid_from DATE,
valid_to DATE,
is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE catalog_keywords (
id SERIAL PRIMARY KEY,
catalog_item_id INTEGER REFERENCES catalog_items(id),
keyword VARCHAR(120)
);

CREATE TABLE offers (
id SERIAL PRIMARY KEY,
lead_id INTEGER,
offer_number VARCHAR(50),
title VARCHAR(255),
intro TEXT,
total_net NUMERIC(12,2) DEFAULT 0,
status VARCHAR(50) DEFAULT 'draft',
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE offer_items (
id SERIAL PRIMARY KEY,
offer_id INTEGER REFERENCES offers(id),
catalog_item_id INTEGER,
position_no INTEGER,
title VARCHAR(255),
description TEXT,
quantity NUMERIC(12,2) DEFAULT 1,
unit VARCHAR(50),
unit_price_net NUMERIC(12,2),
line_total_net NUMERIC(12,2)
);
