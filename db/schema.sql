-- Schema for the local product search database.
-- Safe to run more than once: Postgres runs it on first start, and the indexer runs it again on every start.

CREATE EXTENSION IF NOT EXISTS pg_trgm;

CREATE TABLE IF NOT EXISTS stores (
    slug     TEXT PRIMARY KEY,          -- 'chaldal', 'shwapno', 'prince-bazar', 'arogga'
    name     TEXT NOT NULL,
    website  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS products (
    id          BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    store       TEXT NOT NULL REFERENCES stores (slug),
    name        TEXT NOT NULL,
    price       NUMERIC(12, 2) NOT NULL CHECK (price > 0),
    currency    CHAR(3) NOT NULL DEFAULT 'BDT',
    image_path  TEXT NOT NULL,          -- relative to the store folder, e.g. images/foo-123.webp
    image_url   TEXT NOT NULL,          -- full URL of the picture
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    -- The CSVs have no product id, and the same name can appear with different prices or pictures,
    -- so a product is identified by all four values together.
    CONSTRAINT products_natural_key UNIQUE (store, name, price, image_path)
);

CREATE INDEX IF NOT EXISTS products_store_idx ON products (store);
CREATE INDEX IF NOT EXISTS products_price_idx ON products (price);
CREATE INDEX IF NOT EXISTS products_name_trgm_idx ON products USING gin (name gin_trgm_ops);
