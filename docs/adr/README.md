# Architecture Decision Records

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | accepted | 2026-12-05 |
| [0002](0002-postgres-source-of-truth-opensearch-index.md) | Postgres is the source of truth, OpenSearch is a search index | accepted | unknown |
| [0003](0003-full-sync-on-every-run.md) | Full sync on every run | accepted | unknown |
| [0004](0004-csv-in-image-pictures-linked.md) | CSV files in the image, pictures linked from GitHub | accepted | unknown |
| [0005](0005-docker-compose-local-stack.md) | Docker Compose for a local stack | accepted | unknown |
| [0006](0006-versioned-index-behind-alias.md) | Versioned index behind an alias, with a strict mapping | accepted | unknown |

To add a decision, copy [template.md](template.md) to the next number, fill it in, and add a row here. Never rewrite an accepted ADR. Supersede it with a new one.

The dates are `unknown` because the repo does not record them. ADRs 0002 to 0006 were reconstructed from the code on 2026-12-05.
