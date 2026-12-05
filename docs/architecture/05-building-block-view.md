# 5. Building Block View

## Level 1: the stack

```mermaid
flowchart TB
    subgraph compose["docker-compose.yml"]
        indexer["indexer service"]
        postgres["postgres service"]
        opensearch["opensearch service"]
    end
    schema["db/schema.sql"]
    mapping["opensearch/products_v1.json"]
    csvs["Store CSV files (in image)"]
    indexer -->|"reads"| csvs
    indexer -->|"full sync"| postgres
    indexer -->|"bulk index and alias"| opensearch
    schema -->|"run at first start and by indexer"| postgres
    mapping -->|"index created from it"| opensearch
```

| Block | Responsibility | Source path |
|---|---|---|
| Compose stack | Starts the three services, healthchecks, ports, volumes | `docker-compose.yml` |
| Indexer | Reads CSVs, syncs Postgres, indexes OpenSearch, verifies counts | `indexer/indexer.py` |
| Indexer image | Python 3.14 image with the CSV files and the script | `indexer/Dockerfile` |
| Python dependencies | Two pinned libraries | `indexer/requirements.txt` |
| Relational schema | `stores` and `products` tables, unique key, indexes | `db/schema.sql` |
| Search mapping | Index settings, analysers and field mapping | `opensearch/products_v1.json` |
| Settings template | Optional password and port settings | `.env.example` |

## Level 2: the indexer

The indexer is one file. Its main steps are functions in `indexer/indexer.py`:

```mermaid
flowchart LR
    rp["read_products"] --> sp["sync_postgres"]
    sp --> so["sync_opensearch"]
    main["main"] --> rp
    main --> sp
    main --> so
```

| Block | Responsibility | Source path |
|---|---|---|
| `read_products` | Reads the four CSV files, checks each row, drops duplicates, builds picture URLs | `indexer/indexer.py` |
| `sync_postgres` | Upserts the stores and products, deletes missing products, returns all rows | `indexer/indexer.py` |
| `sync_opensearch` | Creates the index if needed, bulk indexes, deletes stale documents, moves the alias, compares counts | `indexer/indexer.py` |
| `wait_for` | Retries a check until the service answers or the time limit passes | `indexer/indexer.py` |
| `main` | Runs the three steps and returns exit status 0 or 1 | `indexer/indexer.py` |

The `stores` table holds the four fixed store names and websites, which are defined in the `STORES` table in `indexer/indexer.py`.
