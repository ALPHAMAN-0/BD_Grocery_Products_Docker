# 8. Crosscutting Concepts

## Configuration

Every setting is an environment variable with a default in `indexer/indexer.py`. Compose sets the database and search addresses. `.env.example` lists the optional Postgres password and ports.

## Persistence

- Postgres data is kept in the `pgdata` volume. OpenSearch data is kept in the `osdata` volume.
- The schema is applied at the first start by Postgres, and again on every indexer run. Every statement is safe to repeat (`IF NOT EXISTS`).
- `docker compose down -v` deletes both volumes.

## Data model and identity

- A product is identified by the four values (store, name, price, picture path) together, as a unique constraint in `db/schema.sql`.
- Postgres gives each product an identity `id`. OpenSearch uses that `id` as the document id.

## Validation

- Rows with an empty name, an empty picture path, a price that is not a number, or a price of zero or less are skipped and logged.
- Exact duplicates in one run are skipped.
- The header of each CSV file must match the expected column names. Otherwise the run fails.
- The OpenSearch mapping is strict. Unknown fields are rejected.
- Postgres checks that `price` is greater than zero.

## Error handling and exit status

- Services that are not ready are retried every 3 seconds, up to `WAIT_SECONDS` (180 by default).
- Any failure is logged with a traceback under "Indexing failed". The script then exits with status 1. Success is status 0.
- After indexing, the document count in OpenSearch must equal the product count in Postgres. Otherwise the run fails.

## Logging

The indexer logs to standard output with the format time, level and message (`logging.basicConfig`). The OpenSearch client logs only errors. The README shows example log lines.

## Security

- Postgres and OpenSearch listen on 127.0.0.1 only (compose port mapping).
- OpenSearch runs without login, because the security plugin is disabled.
- The Postgres password is a documented default. The README says not to expose the services to a network.
- The local env file is ignored by git and by Docker builds (`.gitignore`, `.dockerignore`).

## Internationalisation

Product names are stored as UTF-8 text. The search analyser lowercases text and folds accents. The README shows a Bangla search example. The stack has no interface text to translate.

## Testing

Not applicable: the repository has no automated tests. The README examples are the only checks.
