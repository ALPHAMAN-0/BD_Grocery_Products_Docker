# 7. Deployment View

## Infrastructure

One machine runs Docker Desktop or Docker Engine with Compose v2. Nothing is hosted or deployed to the cloud.

```mermaid
flowchart LR
    subgraph host["Local machine (loopback only)"]
        pg["postgres:18-alpine<br/>port 5432"]
        os["opensearch 3.10.0<br/>port 9200"]
        ix["indexer image<br/>runs once, then exits"]
    end
    hub["Docker Hub image"] --> ix
    src["indexer/Dockerfile build"] -.->|"docker compose build"| ix
```

## Services and volumes

| Service | Image | Notes | Volume |
|---|---|---|---|
| `postgres` | `postgres:18-alpine` | Healthcheck with `pg_isready`. Runs `db/schema.sql` at first start | `pgdata` |
| `opensearch` | OpenSearch image version 3.10.0 | Single node. Healthcheck on cluster health | `osdata` |
| `indexer` | Docker Hub image, or built from `indexer/Dockerfile` | `restart: "no"`. Starts after both healthchecks pass | none |

## Build

- `indexer/Dockerfile` installs the two Python libraries, downloads the four CSV files from BD_Products_CSV, and copies the schema, mapping and script.
- The build argument `DATA_REF` picks the branch, tag or commit of the data. Its default is `main`.
- The build runs as a non-root user with UID 10001.

## Settings (environment variable names)

| Variable | Where it is set | Default |
|---|---|---|
| `POSTGRES_PASSWORD` | Local env file, copied from `.env.example` | Documented default in `.env.example` |
| `POSTGRES_PORT` | Local env file | `5432` |
| `OPENSEARCH_PORT` | Local env file | `9200` |
| `DATABASE_URL` | `indexer` service in `docker-compose.yml` | Compose service address with the Postgres user |
| `OPENSEARCH_URL` | `indexer` service in `docker-compose.yml` | Compose service address on port 9200 |
| `INDEX_NAME`, `INDEX_ALIAS`, `DATA_DIR`, `IMAGE_BASE_URL`, `WAIT_SECONDS`, `SCHEMA_FILE`, `MAPPING_FILE` | Optional, read by `indexer/indexer.py` | See [section 8](08-crosscutting-concepts.md) |

## Commands

| Task | Command |
|---|---|
| Start all | `docker compose up -d` |
| Index again | `docker compose run --rm indexer` |
| Rebuild the indexer | `docker compose build` |
| Stop, keep data | `docker compose down` |
| Stop and delete data | `docker compose down -v` |

The README lists the same commands.
