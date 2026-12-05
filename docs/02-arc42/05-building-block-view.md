# 5. Building Block View

## Level 1: the whole stack

The whole stack is three compose services and the files they use. The container diagram is in [C4 Level 2: Container](../03-c4-model/02-container.md).

| Building block | Responsibility | Source path |
|----------------|----------------|-------------|
| Compose stack | Starts the three services, their healthchecks, ports and volumes | `docker-compose.yml` |
| Postgres service | Source of truth: the `stores` and `products` tables | `docker-compose.yml`, `db/schema.sql` |
| OpenSearch service | Search index on the `products` alias | `docker-compose.yml`, `opensearch/products_v1.json` |
| Indexer service | Reads the CSV files, syncs Postgres, indexes OpenSearch, checks the counts, then exits | `docker-compose.yml`, `indexer/indexer.py` |
| Indexer image | Python 3.14 image with the four CSV files and the script | `indexer/Dockerfile` |
| Python dependencies | Two pinned libraries: psycopg and opensearch-py | `indexer/requirements.txt` |
| Relational schema | The `stores` and `products` tables, the unique key and the indexes | `db/schema.sql` |
| Search mapping | Index settings, analysers and the strict field mapping | `opensearch/products_v1.json` |
| Settings template | The optional Postgres password and the two ports | `.env.example` |

## Level 2: the Indexer

The Indexer is one file. Its main steps are functions in `indexer/indexer.py`. The component diagram is in [C4 Level 3: Component](../03-c4-model/03-component.md).

| Component | Responsibility | Source path |
|-----------|----------------|-------------|
| `main` | Runs the three steps in order. Logs any failure and returns exit status 0 or 1 | `indexer/indexer.py` |
| `read_products` | Reads the four CSV files, checks each row, drops duplicate rows and builds each picture URL | `indexer/indexer.py` |
| `wait_for` | Calls a check every 3 seconds until it succeeds or `WAIT_SECONDS` pass | `indexer/indexer.py` |
| `sync_postgres` | Applies the schema, upserts the stores and products, deletes products that are no longer listed, and returns all rows | `indexer/indexer.py`, `db/schema.sql` |
| `sync_opensearch` | Creates the index if needed, bulk indexes the rows, deletes documents from earlier runs, moves the alias, and compares the counts | `indexer/indexer.py`, `opensearch/products_v1.json` |

The `stores` table holds the four fixed store names and websites, from the `STORES` table in `indexer/indexer.py`.

## Level 2: the Postgres schema and the search index

- The Postgres tables are `stores` (one row per store) and `products` (one row per product). Their fields are in [C4 Level 4](../03-c4-model/04-code.md).
- The OpenSearch index `products_v1` has the fields `id`, `store`, `store_name`, `name` (with `name.autocomplete` and `name.keyword` sub-fields), `price`, `currency`, `image_path`, `image_url` and `synced_at`. The mapping is strict, so unknown fields are rejected. See [ADR-0006](../04-adr/0006-versioned-index-behind-alias.md).

## Important interfaces

- **Postgres to the Indexer:** the schema file is applied by the Indexer on every run, and by Postgres itself on first start (a mounted init script). See [section 8](08-crosscutting-concepts.md).
- **OpenSearch to the Indexer:** the Indexer creates `products_v1` from the mapping file when the index does not exist, and then moves the `products` alias to it.
- **Local user to the stores:** SQL on Postgres and search requests on the `products` alias. Both are published on the loopback address only.

**Evidence:** `docker-compose.yml`, `indexer/indexer.py`, `indexer/Dockerfile`, `indexer/requirements.txt`, `db/schema.sql`, `opensearch/products_v1.json`, `.env.example`
