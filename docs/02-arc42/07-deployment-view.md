# 7. Deployment View

## Infrastructure

The stack runs on one developer machine with Docker Desktop, or Docker Engine with Compose v2. Nothing is hosted or deployed to the cloud. The diagram is in [C4 Deployment](../03-c4-model/05-deployment.md).

- The Postgres and OpenSearch containers run as long as the stack is up.
- The Indexer container runs once per `docker compose up`, or per `docker compose run --rm indexer`, and then exits.
- The Indexer image comes from Docker Hub, or it is built locally from `indexer/Dockerfile`.

## Environments

| Environment | Where it runs | How it is reached |
|-------------|---------------|-------------------|
| Local (the only one) | The user's machine, with Docker Compose | `127.0.0.1` on the ports set in `.env` (defaults 5432 and 9200) |
| Preview and production | Not present in the repository | Not applicable: no hosting configuration exists |

## Build and run

These are the commands the README documents. None of them was run for these docs.

| Task | Command |
|------|---------|
| Start everything | `docker compose up -d` |
| Check the Indexer log | `docker compose logs indexer` |
| Index again | `docker compose run --rm indexer` |
| See what is running | `docker compose ps` |
| Rebuild the Indexer image with the latest CSV files | `docker compose build` |
| Pin the data to a branch, tag or commit | `docker compose build --build-arg DATA_REF=<commit-sha>` |
| Stop and keep the data | `docker compose down` |
| Stop and delete all data | `docker compose down -v` |

The image can be published for Intel/AMD and Apple Silicon with `docker buildx build --platform linux/amd64,linux/arm64`, as the README shows.

## Configuration

The names come from `.env.example`, `docker-compose.yml`, the Dockerfile and `indexer/indexer.py`. Values are not listed here. The variables are set in the local `.env` file (copied from `.env.example`) or in the `indexer` service.

| Environment variable | Purpose | Required |
|----------------------|---------|----------|
| `POSTGRES_PASSWORD` | Password of the Postgres user, used by the compose file and the Indexer URL | No: the compose file has a documented default |
| `POSTGRES_PORT` | Postgres port on the developer machine | No: defaults to 5432 |
| `OPENSEARCH_PORT` | OpenSearch port on the developer machine | No: defaults to 9200 |
| `DATABASE_URL` | Postgres connection used by the Indexer | No: the compose file sets it |
| `OPENSEARCH_URL` | OpenSearch address used by the Indexer | No: the compose file sets it |
| `INDEX_NAME` | Index the Indexer writes to | No: defaults to `products_v1` |
| `INDEX_ALIAS` | Alias that points to `INDEX_NAME` | No: defaults to `products` |
| `DATA_DIR` | Folder with the `<store>-all/products.csv` files | No: defaults to `/data` |
| `IMAGE_BASE_URL` | Start of every `image_url`. The Dockerfile sets it to the data URL | No: defaults to the GitHub `main` branch of BD_Products_CSV |
| `WAIT_SECONDS` | How long to wait for Postgres and OpenSearch | No: defaults to 180 |
| `SCHEMA_FILE` | Path of the schema file that the Indexer applies | No: defaults to `/app/schema.sql` in the image |
| `MAPPING_FILE` | Path of the OpenSearch mapping file | No: defaults to `/app/products_v1.json` in the image |

The build argument `DATA_REF` (default `main`) is not an environment variable. It chooses the version of the data that is downloaded into the image.

**Evidence:** `docker-compose.yml`, `.env.example`, `indexer/Dockerfile`, `indexer/indexer.py`, `README.md` (quick start, building the image, configuration)
