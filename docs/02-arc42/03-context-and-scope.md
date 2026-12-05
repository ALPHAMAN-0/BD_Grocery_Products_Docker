# 3. Context and Scope

The stack sits between the data repository on GitHub, which it reads at build time, and the local user, who searches it. The people and systems around it are listed below. The diagram is in [C4 Level 1: System Context](../03-c4-model/01-system-context.md).

## Business context

| Actor / partner | What it sends to the system | What it gets back |
|-----------------|-----------------------------|-------------------|
| Local user | Search requests and SQL queries on the loopback address | Matching products, with store, name, price and picture link, or SQL rows |
| Maintainer | The code, the Dockerfile and the build argument `DATA_REF` | A published indexer image on Docker Hub |
| BD_Products_CSV (data repository) | Four CSV files, and picture files that the browser loads | Nothing. The stack only reads the data |
| Store websites | Nothing at runtime. They are the origin of the names and prices | Nothing |

The README says that the prices were taken from the store websites in November 2026 and are not kept up to date. The stack is a snapshot of that data.

## Technical context

| Interface | Protocol / format | Channel |
|-----------|-------------------|---------|
| Local user to Postgres | SQL over TCP | `127.0.0.1`, port set by `POSTGRES_PORT` (default 5432) |
| Local user to OpenSearch | HTTP with JSON bodies | `127.0.0.1`, port set by `OPENSEARCH_PORT` (default 9200) |
| Indexer to Postgres | SQL over TCP (psycopg), with COPY for the bulk load | Compose network, address from `DATABASE_URL` |
| Indexer to OpenSearch | HTTP with JSON bodies (opensearch-py) | Compose network, address from `OPENSEARCH_URL` |
| Indexer image build to BD_Products_CSV | HTTPS download of the CSV files | Build argument `DATA_REF` in the URL built by the Dockerfile |
| Local user to BD_Products_CSV | HTTPS, picture files | Address from `IMAGE_BASE_URL` in each product's `image_url` |
| Compose to Docker Hub | Docker registry pull | The image name in `docker-compose.yml` |

## Scope

In scope: the CSV loading, the Postgres schema, the OpenSearch mapping, the Indexer script, the Dockerfile and the compose file.

Out of scope: scraping the stores (done in BD_Products_CSV), a web front end, user accounts, and any hosted or public deployment. The stack does not serve the pictures; it links to them.

**Evidence:** `README.md`, `docker-compose.yml`, `indexer/Dockerfile`, `indexer/indexer.py` (`IMAGE_BASE_URL`, `DATABASE_URL`, `OPENSEARCH_URL`)
