# 6. Runtime View

The three scenarios below cover the main run, the search path and the failure path. The participants have the same names as in the [C4 Level 2](../03-c4-model/02-container.md) and [Level 3](../03-c4-model/03-component.md) diagrams.

## Scenario 1: first start (full sync)

Compose starts Postgres and OpenSearch, waits until both are healthy, and then starts the Indexer. The Indexer runs once and exits.

```mermaid
sequenceDiagram
    participant U as "Local user"
    participant C as "docker compose"
    participant P as "Postgres"
    participant O as "OpenSearch"
    participant I as "Indexer"
    U->>C: "docker compose up -d"
    C->>P: "start and wait for healthy"
    C->>O: "start and wait for healthy"
    C->>I: "start after both are healthy"
    I->>I: "read_products: read the four CSV files from the image"
    I->>P: "sync_postgres: wait_for connection, apply db/schema.sql"
    I->>P: "upsert stores, COPY rows, upsert products, delete missing products (one transaction)"
    P-->>I: "all product rows with ids"
    I->>O: "sync_opensearch: wait_for cluster not red, create products_v1 if missing"
    I->>O: "bulk index in chunks of 2000, refresh"
    I->>O: "delete documents with an older synced_at, move the products alias"
    I->>O: "count documents and compare with the Postgres row count"
    I-->>C: "exit 0"
```

Notable points:

- The schema is applied on its own, before the transaction starts, so every statement in it must be safe to repeat (`indexer/indexer.py`, `sync_postgres`).
- The Postgres changes are committed before OpenSearch is written. If OpenSearch then fails, the two stores differ until the next run (see scenario 3).
- A second run with the same CSV files reports `0 added, 0 updated, 0 removed` (README). No test checks this.

## Scenario 2: keyword search

The Local user searches the `products` alias. The alias points to `products_v1`, so the request does not need to know the index version.

```mermaid
sequenceDiagram
    participant U as "Local user"
    participant O as "OpenSearch"
    U->>O: "match query on name, filter on store, range on price"
    O-->>U: "hits with store, store_name, name, price and image_url"
```

Notable points:

- The query goes to `127.0.0.1:9200` only (`docker-compose.yml`).
- The `name` field uses the `product_name` analyser: lowercasing and accent folding (`opensearch/products_v1.json`).
- Each hit carries `image_url`. The picture itself is loaded from GitHub, not from the stack.

## Scenario 3: failure while indexing

If OpenSearch rejects documents, or the counts do not match, the Indexer logs the error and exits with status 1.

```mermaid
sequenceDiagram
    participant I as "Indexer"
    participant P as "Postgres"
    participant O as "OpenSearch"
    I->>P: "sync_postgres: transaction committed"
    P-->>I: "committed"
    I->>O: "sync_opensearch: bulk index"
    O-->>I: "some documents failed"
    I->>I: "log up to five errors, then raise"
    I-->>I: "main: log 'Indexing failed' with traceback, exit 1"
```

The Postgres changes are already committed at this point, so the two stores can differ. The fix is to run `docker compose run --rm indexer` again once the cause is gone, as the README describes. The count check also fails the run when the two stores hold different numbers of products. That case is recorded in [risk R-02](11-risks-and-technical-debt.md).

**Evidence:** `indexer/indexer.py` (`sync_postgres`, `sync_opensearch`, `main`, `wait_for`), `docker-compose.yml` (`depends_on`, healthchecks), `opensearch/products_v1.json`, `README.md`
