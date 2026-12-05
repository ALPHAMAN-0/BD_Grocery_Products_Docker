# Architecture Decision Records

This folder records the significant technical decisions of the BD Grocery Products Docker search stack in the [MADR](https://adr.github.io/madr/) format: one file per decision, numbered, never deleted.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-use-markdown-architectural-decision-records.md) | Use Markdown Architectural Decision Records | accepted | 2026-12-05 |
| [0002](0002-postgres-source-of-truth-opensearch-index.md) | Postgres is the source of truth, OpenSearch is a search index | accepted | 2026-11-21 |
| [0003](0003-full-sync-on-every-run.md) | Full sync on every run | accepted | 2026-11-21 |
| [0004](0004-csv-in-image-pictures-linked.md) | CSV files in the image, pictures linked from GitHub | accepted | 2026-11-21 |
| [0005](0005-docker-compose-local-stack.md) | Docker Compose on the user's machine | accepted | 2026-11-21 |
| [0006](0006-versioned-index-behind-alias.md) | Versioned index behind an alias, with a strict mapping | accepted | 2026-11-21 |
| [0007](0007-identify-products-by-natural-key.md) | Identify a product by store, name, price and picture path | accepted | 2026-11-21 |

The dates of ADR-0002 to ADR-0007 are the first git commit that added the code each decision is about. The decisions were written down on 2026-12-05 and 2026-12-06 from the code. ADR-0001 is dated by the commit that added the decision records.

## Adding a decision

1. Copy [template.md](template.md) to the next free number: `NNNN-short-title.md`.
2. Fill it in with `status: proposed`, in the same commit (or pull request) as the code change.
3. Set `status: accepted` in that commit, and add a row to this table and to [arc42 section 9](../02-arc42/09-architecture-decisions.md).
4. To change an accepted decision, write a new ADR and set the old one to `superseded by ADR-NNNN`. Do not edit the old ADR's content.
