# C4 Level 3: Component, Indexer

This diagram opens the Indexer container. The Indexer is one Python file, so its components are its functions. The Postgres, OpenSearch and CSV files are shown for context. Only the Indexer has meaningful internal structure, so the other containers have no component diagram: Postgres and OpenSearch are off-the-shelf images configured in `docker-compose.yml`.

```mermaid
flowchart TB
    csvs[("<b>Store CSV files</b><br/>[Data store: files in the image]<br/>One products.csv per store")]
    pg[("<b>Postgres</b><br/>[Container: PostgreSQL 18]")]
    os[("<b>OpenSearch</b><br/>[Container: OpenSearch 3.10.0]")]
    subgraph indexerBoundary ["Indexer [Container: Python 3.14]"]
        main["<b>main</b><br/>[Component: function]<br/>Runs the three steps and returns status 0 or 1"]
        rp["<b>read_products</b><br/>[Component: function]<br/>Reads the four CSV files, checks each row, drops duplicates, builds picture URLs"]
        wf["<b>wait_for</b><br/>[Component: function]<br/>Retries a check until the service answers or WAIT_SECONDS pass"]
        sp["<b>sync_postgres</b><br/>[Component: function]<br/>Applies the schema, upserts and deletes products in one transaction"]
        so["<b>sync_opensearch</b><br/>[Component: function]<br/>Creates the index, bulk indexes, deletes stale documents, moves the alias, compares counts"]
    end

    main -->|"Reads and validates the rows"| rp
    main -->|"Syncs Postgres"| sp
    main -->|"Indexes and checks the counts"| so
    rp -->|"Reads products.csv per store<br/>[file I/O]"| csvs
    sp -->|"Waits for the database first"| wf
    so -->|"Waits for the cluster first"| wf
    sp -->|"Applies schema, COPY, upserts and deletes<br/>[SQL over TCP]"| pg
    so -->|"Bulk indexes, deletes, moves the alias<br/>[HTTP JSON]"| os

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    class pg,os c4container
    class csvs c4container
    class main,rp,wf,sp,so c4component
    style indexerBoundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

## Elements

| Element | Type | Technology | Responsibility | Source path |
|---------|------|------------|----------------|-------------|
| main | Component (function) | Python | Runs `read_products`, `sync_postgres` and `sync_opensearch`. Logs failures and returns 0 or 1 | `indexer/indexer.py` |
| read_products | Component (function) | Python `csv` | Reads the four CSV files, skips rows with no name, no picture or a price of 0 or less, skips duplicates, and builds each `image_url` | `indexer/indexer.py` |
| wait_for | Component (function) | Python | Calls a check every 3 seconds until it succeeds or `WAIT_SECONDS` pass | `indexer/indexer.py` |
| sync_postgres | Component (function) | psycopg 3 | Applies `db/schema.sql`, upserts the stores and products through a temporary table, deletes missing products, returns all rows | `indexer/indexer.py`, `db/schema.sql` |
| sync_opensearch | Component (function) | opensearch-py | Creates `products_v1` from `opensearch/products_v1.json` if missing, bulk indexes, deletes documents from earlier runs, moves the `products` alias, compares counts | `indexer/indexer.py`, `opensearch/products_v1.json` |
| Store CSV files | Data store | Files | Four `products.csv` files, one per store, in `/data` in the image | `indexer/Dockerfile` |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| main | read_products | Reads and validates the rows | Function call |
| main | sync_postgres | Writes Postgres and returns all rows | Function call |
| main | sync_opensearch | Indexes the returned rows | Function call |
| read_products | Store CSV files | Reads `products.csv` for each store | File I/O |
| sync_postgres | wait_for | Waits until Postgres accepts a connection | Function call |
| sync_opensearch | wait_for | Waits until the cluster status is not red | Function call |
| sync_postgres | Postgres | Applies the schema, loads rows with COPY, upserts and deletes | SQL over TCP |
| sync_opensearch | OpenSearch | Creates the index, bulk indexes, deletes stale documents, moves the alias | HTTP JSON |

**Evidence:** `indexer/indexer.py` (functions `read_products`, `wait_for`, `sync_postgres`, `sync_opensearch`, `main`), `indexer/Dockerfile`, `db/schema.sql`, `opensearch/products_v1.json`
