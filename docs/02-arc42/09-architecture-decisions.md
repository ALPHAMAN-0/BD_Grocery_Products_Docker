# 9. Architecture Decisions

Each significant decision has its own MADR record in the [ADR folder](../04-adr/README.md). All of them are accepted. ADR-0002 to ADR-0007 were written on 2026-12-05 and 2026-12-06 from the code, and their dates are the first git commit that added the code they describe.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](../04-adr/0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-05 |
| [0002](../04-adr/0002-postgres-source-of-truth-opensearch-index.md) | Postgres is the source of truth, OpenSearch is a search index | accepted | 2026-11-21 |
| [0003](../04-adr/0003-full-sync-on-every-run.md) | Full sync on every run | accepted | 2026-11-21 |
| [0004](../04-adr/0004-csv-in-image-pictures-linked.md) | CSV files in the image, pictures linked from GitHub | accepted | 2026-11-21 |
| [0005](../04-adr/0005-docker-compose-local-stack.md) | Docker Compose on the user's machine | accepted | 2026-11-21 |
| [0006](../04-adr/0006-versioned-index-behind-alias.md) | Versioned index behind an alias, with a strict mapping | accepted | 2026-11-21 |
| [0007](../04-adr/0007-identify-products-by-natural-key.md) | Identify a product by store, name, price and picture path | accepted | 2026-11-21 |

**Evidence:** `docs/04-adr/`, `git log --diff-filter=A` for `docker-compose.yml`, `db/schema.sql`, `indexer/indexer.py`
