---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# Postgres is the source of truth, OpenSearch is a search index

## Context and Problem Statement

The data is a flat set of about 42,000 product rows from four CSV files. It needs constraints (a price above 0, a unique key) and an exact table of stores. It also needs full-text search, autocomplete and filters, and one store does not do both well. The indexer already writes both stores from the same rows. Which store holds the data, and which one serves search?

## Considered Options

* Postgres holds the products, OpenSearch holds a search index (chosen)
* OpenSearch only
* Postgres only, with a trigram index

## Decision Outcome

Chosen option: "Postgres holds the products, OpenSearch holds a search index", because each store does the job it is best at. Postgres enforces the constraints and keeps the store table. OpenSearch gives the analysers for autocomplete and accent folding. The search index is rebuilt from the Postgres rows on every run.

### Consequences

* Good, because Postgres stays a clean record of the data, and the search index can be rebuilt at any time.
* Good, because each store does the job it is best at.
* Bad, because the data is held twice, and the two copies must be kept in step.

### Confirmation

`indexer/indexer.py` writes Postgres in `sync_postgres`, then indexes the returned rows in `sync_opensearch`. The count check at the end of `sync_opensearch` fails the run when OpenSearch and Postgres hold different numbers of products. The risk that the two stores differ between the two writes is recorded as [risk R-02](../02-arc42/11-risks-and-technical-debt.md).

### Pros and Cons of the Options

#### OpenSearch only

* Good, because there is one store for search and storage.
* Bad, because it has weak constraints: no relational checks on stores or prices (inferred).

#### Postgres only, with a trigram index

* Good, because there is one store, and the trigram index already gives fast `ILIKE` search.
* Bad, because the trigram index serves substring search. It has no edge n-gram autocomplete and no accent folding in search (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `db/schema.sql`, `opensearch/products_v1.json`, `indexer/indexer.py`, `docker-compose.yml`. The date is the first commit that added these files, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed.

See also [ADR-0003](0003-full-sync-on-every-run.md) for how the two stores are kept in step.
