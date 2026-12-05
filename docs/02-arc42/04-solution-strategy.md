# 4. Solution Strategy

The strategy is one Python batch job between two stores, all started by Docker Compose on one machine. The table gives the main problems, the approach and the decision record for each.

| Goal or problem | Approach | Decision |
|-----------------|----------|----------|
| Constraints and search both need to work | Postgres holds the products with a unique key and indexes. OpenSearch holds a copy for search, rebuilt on every run | [ADR-0002](../04-adr/0002-postgres-source-of-truth-opensearch-index.md) |
| The CSV files have no id and no change feed | Every run reads all CSV files and makes both stores match them. Products that left the files are removed | [ADR-0003](../04-adr/0003-full-sync-on-every-run.md) |
| A product needs an identity across runs | The natural key (store, name, price, picture path) is unique in Postgres. Postgres gives each row an `id`, which OpenSearch uses as document id | [ADR-0007](../04-adr/0007-identify-products-by-natural-key.md) |
| The pictures are too large for the image | The CSV files (about 4 MB) are built into the Indexer image. The pictures (about 2.1 GB) stay on GitHub and are linked | [ADR-0004](../04-adr/0004-csv-in-image-pictures-linked.md) |
| One command must start everything | Docker Compose runs Postgres, OpenSearch and the Indexer, with healthchecks and loopback ports | [ADR-0005](../04-adr/0005-docker-compose-local-stack.md) |
| The mapping must change without breaking clients | The index is `products_v1`, behind the alias `products`, with a strict mapping | [ADR-0006](../04-adr/0006-versioned-index-behind-alias.md) |
| The reasons for choices must be kept | Each decision is a MADR record next to the code | [ADR-0001](../04-adr/0001-use-markdown-architectural-decision-records.md) |

## How the quality goals are met

- **Usability (one-command start):** one compose file, one command. The Indexer waits for both healthchecks.
- **Reliability (safe re-runs and waiting):** a full sync is repeatable, and `wait_for` retries until the services answer.
- **Functional suitability (consistent data):** the run compares the OpenSearch count with the Postgres count, and fails if they differ.
- **Security (local only):** every published port is bound to `127.0.0.1`, and the OpenSearch security plugin is off.

## Technology details

- The Indexer loads rows with the Postgres COPY command into a temporary table, then merges them into `products` in one transaction. (`indexer/indexer.py`, `sync_postgres`)
- OpenSearch uses an edge n-gram analyser for autocomplete, and lowercasing and accent folding on the name fields. Postgres uses a trigram index for `ILIKE` searches, which does not fold accents. (`opensearch/products_v1.json`, `db/schema.sql`)
- The Indexer is a single script, with no web server and no queue. (inferred: a simple batch job fits a container that runs once.)

See also the [building block view](05-building-block-view.md) and the [deployment view](07-deployment-view.md).

**Evidence:** `indexer/indexer.py`, `db/schema.sql`, `opensearch/products_v1.json`, `docker-compose.yml`, `indexer/Dockerfile`, `docs/04-adr/`
