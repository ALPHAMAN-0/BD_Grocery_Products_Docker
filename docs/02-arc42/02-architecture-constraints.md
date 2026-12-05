# 2. Architecture Constraints

The stack is bound by the versions and rules below. They are fixed in the repository, so a change to any of them is a change to the code.

## Technical constraints

| Constraint | Background / evidence |
|------------|-----------------------|
| Indexer runs on Python 3.14 (slim image) | `indexer/Dockerfile` (`FROM python:3.14-slim`) |
| Python libraries: psycopg 3.3.9 (binary) and opensearch-py 3.2.0 | `indexer/requirements.txt` |
| Postgres 18 (Alpine image) | `docker-compose.yml` (`postgres:18-alpine`) |
| OpenSearch 3.10.0, single node, security plugin disabled | `docker-compose.yml` |
| One shard and no replicas in the index | `opensearch/products_v1.json` |
| The CSV files have no product id. Identity is the natural key (store, name, price, picture path) | `db/schema.sql`, `indexer/indexer.py`, [ADR-0007](../04-adr/0007-identify-products-by-natural-key.md) |
| OpenSearch heap is fixed at 512 MB | `docker-compose.yml` (`OPENSEARCH_JAVA_OPTS`) |
| Docker needs about 2 GB of free memory (4 GB if OpenSearch restarts) | `README.md` (quick start and troubleshooting) |

## Organisational constraints

| Constraint | Background / evidence |
|------------|-----------------------|
| The product data lives in a separate repository, BD_Products_CSV. This repository reads it at image build time, and links to its pictures at view time | `indexer/Dockerfile`, `indexer/indexer.py` (`IMAGE_BASE_URL`) (inferred from the build file and the README) |
| The indexer image is published on Docker Hub under the maintainer's account | `docker-compose.yml` (`image:`), `README.md` |
| Data is for personal and research use only, as the terms in the README state | `README.md` (Data source and terms) |

## Conventions

- Settings are environment variables. Their defaults are in `indexer/indexer.py` and `docker-compose.yml`.
- Every file that goes into the image is listed in `indexer/Dockerfile`. Files listed in `.dockerignore` are left out, and so is the local `.env` file.
- Documentation is in Markdown, next to the code. The README is the user guide, and these docs are the architecture record.
- The repository has no test folder and no linter configuration.

**Evidence:** `indexer/Dockerfile`, `indexer/requirements.txt`, `docker-compose.yml`, `db/schema.sql`, `indexer/indexer.py`, `opensearch/products_v1.json`, `.dockerignore`, `README.md`
