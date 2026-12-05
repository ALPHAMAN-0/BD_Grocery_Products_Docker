# C4 Level 4: Code, Postgres tables

This level shows the two tables that the Indexer writes in Postgres. They are the core data model. The OpenSearch document has the same fields as the `products` row plus `synced_at`, so it is not drawn again. The Indexer has no classes of its own.

```mermaid
classDiagram
    class Store {
        +text slug
        +text name
        +text website
    }
    class Product {
        +bigint id
        +text store
        +text name
        +numeric price
        +char currency
        +text image_path
        +text image_url
        +timestamptz updated_at
    }
    Store "1" --> "*" Product : sells
```

## Notes on the model

- `Store.slug` is the primary key (`chaldal`, `shwapno`, `prince-bazar`, `arogga`). The four rows are written from the `STORES` table in `indexer/indexer.py`.
- `Product.id` is a generated identity column. It is the Postgres id, and OpenSearch uses it as the document id.
- `Product.price` must be greater than 0 (a `CHECK` constraint). `currency` defaults to `BDT`.
- A product is unique on `(store, name, price, image_path)`, the constraint named `products_natural_key` ([ADR-0007](../04-adr/0007-identify-products-by-natural-key.md)).
- `image_path` is relative to the store folder. `image_url` is the full link, built from `IMAGE_BASE_URL`.
- `updated_at` is set when the row is inserted, and again when its picture URL changes.

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Store | Table | PostgreSQL `stores` | One row per grocery or pharmacy store |
| Product | Table | PostgreSQL `products` | One row per product, with name, price and picture link |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Store | Product | A store sells many products (foreign key `products.store` to `stores.slug`) | SQL foreign key |

**Evidence:** `db/schema.sql`, `indexer/indexer.py` (`STORES`, `sync_postgres`), `opensearch/products_v1.json`
