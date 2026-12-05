# 4. Solution Strategy

| Choice | Why (as visible in the code) | Decision record |
|---|---|---|
| Postgres holds the data, OpenSearch holds a copy for search | Postgres has the constraints and the trigram index. OpenSearch has the analysers and the autocomplete | [ADR-0002](../adr/0002-postgres-source-of-truth-opensearch-index.md) |
| Every run is a full sync, and the run is repeatable | The CSVs have no change feed or ids, so the indexer compares the whole set | [ADR-0003](../adr/0003-full-sync-on-every-run.md) |
| CSV files are built into the indexer image. Pictures stay on GitHub | The pictures total 2.1 GB and the CSVs about 4 MB | [ADR-0004](../adr/0004-csv-in-image-pictures-linked.md) |
| Docker Compose runs the whole stack on one machine | One command and no hosting needed | [ADR-0005](../adr/0005-docker-compose-local-stack.md) |
| Versioned index (`products_v1`) behind the alias `products`, with a strict mapping | A new mapping can be built beside the old one, and unknown fields are rejected | [ADR-0006](../adr/0006-versioned-index-behind-alias.md) |
| Decisions are recorded as ADRs | Keeps the reasons next to the code | [ADR-0001](../adr/0001-record-architecture-decisions.md) |

Technology details:

- The indexer loads rows with the Postgres COPY command into a temporary table, then merges them. (`indexer/indexer.py`)
- Search uses an edge n-gram analyser for autocomplete and a trigram index for ILIKE searches in Postgres. (`opensearch/products_v1.json`, `db/schema.sql`)
- The indexer is a single script with no web server or queue. (inferred: a simple batch job fits a one-shot container)

See also: [Building block view](05-building-block-view.md) and [Deployment view](07-deployment-view.md).
