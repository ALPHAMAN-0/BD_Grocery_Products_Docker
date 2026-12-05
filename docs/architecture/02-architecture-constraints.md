# 2. Architecture Constraints

## Technical constraints

| Constraint | Source |
|---|---|
| Indexer runs on Python 3.14 (slim image) | `indexer/Dockerfile` |
| Python libraries: psycopg 3.3.9 (binary) and opensearch-py 3.2.0 | `indexer/requirements.txt` |
| Postgres 18 (Alpine image) | `docker-compose.yml` |
| OpenSearch 3.10.0, single node, security plugin disabled | `docker-compose.yml` |
| One shard and no replicas in the index | `opensearch/products_v1.json` |
| Products have no id in the CSV files. Identity is the key (store, name, price, picture path) | `db/schema.sql`, `indexer/indexer.py` |
| OpenSearch heap is fixed at 512 MB | `docker-compose.yml` |
| Docker needs about 2 GB of memory | `README.md` |

## Organisational constraints

- The product data lives in a separate repository, BD_Products_CSV. This repo reads it at image build time and at view time (picture links). (inferred from the build file and the README)
- Images are published on Docker Hub under the maintainer's account. (from `README.md`)

## Conventions

- Settings are environment variables, with defaults in `indexer/indexer.py` and `docker-compose.yml`.
- Every file that is part of the image is listed in `indexer/Dockerfile`. Files listed in `.dockerignore` are left out.
- Documentation is in `README.md`. The repository has no test folder.
- Data is for personal and research use only, as the README terms state.
