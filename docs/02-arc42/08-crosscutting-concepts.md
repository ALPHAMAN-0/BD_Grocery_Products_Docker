# 8. Crosscutting Concepts

These concepts apply to more than one block. Each one says how the code does it today.

## Configuration

Every setting is an environment variable, with a default in `indexer/indexer.py`. Compose sets the database and search addresses, and `.env.example` lists the optional Postgres password and the two ports. The variable names are in [section 7](07-deployment-view.md).

## Persistence

- Postgres data is kept in the `pgdata` volume, and OpenSearch data in the `osdata` volume.
- The schema is applied twice: by Postgres on first start (the compose file mounts `db/schema.sql` as an init script), and by the Indexer on every run. Every statement uses `IF NOT EXISTS`, so repeating it is safe.
- `docker compose down -v` deletes both volumes, and with them all data.
- Old OpenSearch indexes are not deleted by the Indexer. Only the alias moves ([ADR-0006](../04-adr/0006-versioned-index-behind-alias.md)).

## Data model and identity

- A product is identified by four values together: store, name, price and picture path. Postgres enforces this with the unique constraint `products_natural_key` in `db/schema.sql` ([ADR-0007](../04-adr/0007-identify-products-by-natural-key.md)).
- Postgres gives each product an identity `id`. OpenSearch uses that `id` as the document id.
- The entities are in [C4 Level 4](../03-c4-model/04-code.md).

## Validation

- Rows with an empty name, an empty picture path, a price that is not a number, or a price of zero or less are skipped and logged as warnings.
- Exact duplicate rows in one run are skipped.
- The header of each CSV file must be exactly `name,price,image_path`. Otherwise the run fails.
- Postgres checks that `price` is greater than zero.
- The OpenSearch mapping is strict (`"dynamic": "strict"`). Unknown fields are rejected.

## Error handling and exit status

- Services that are not ready are retried every 3 seconds, up to `WAIT_SECONDS` (180 by default). After that the run fails.
- Any failure is logged with a traceback under "Indexing failed". The script then exits with status 1. Success is status 0.
- After indexing, the document count in OpenSearch must equal the product count in Postgres. Otherwise the run fails.
- Bulk indexing errors are logged, up to five of them, and then the run fails.

## Logging

The Indexer logs to standard output, with the time, the level and the message (`logging.basicConfig`). The OpenSearch client logs only errors. The README shows example log lines.

## Security

- Postgres and OpenSearch listen on `127.0.0.1` only. The compose file binds the published ports to that address.
- OpenSearch runs without a login, because its security plugin is disabled.
- The Postgres password has a documented default. The README says not to expose the services to a network.
- The local `.env` file is ignored by git and by Docker builds (`.gitignore`, `.dockerignore`).

## Internationalisation

Product names are stored as UTF-8 text in Postgres and OpenSearch. The name analyser lowercases text and folds accents. The README shows a Bangla search example, which has not been tested. The stack has no interface text to translate.

## Testing

Not applicable: the repository has no automated tests. The README examples are the only checks, and they are not run by the code.

**Evidence:** `indexer/indexer.py`, `db/schema.sql`, `opensearch/products_v1.json`, `docker-compose.yml`, `indexer/Dockerfile`, `.gitignore`, `.dockerignore`, `README.md`
