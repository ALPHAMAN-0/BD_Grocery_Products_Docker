# ADR-0002: Postgres is the source of truth, OpenSearch is a search index

**Date**: unknown
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown.

## Context
The data is a flat set of about 42,000 product rows from four CSV files. It needs constraints (price above 0, unique key) and an exact table of stores. It also needs full-text search, autocomplete and filters. One store does not do both well. The indexer already writes both stores from the same rows.

## Decision
We use Postgres 18 for the stored products, with a unique key and indexes. We use OpenSearch 3.10 as a search index that is rebuilt from Postgres rows on every run.

## Alternatives Considered
### Alternative 1: OpenSearch only
- **Pros**: One store. Search and storage in one place.
- **Cons**: Weak constraints. No relational checks on stores or prices.
- **Why not**: (inferred) The schema checks prices and links products to stores, which OpenSearch does not do.

### Alternative 2: Postgres only, with the trigram index
- **Pros**: One store. The trigram index already gives fast `ILIKE` search.
- **Cons**: The trigram index serves substring search. It has no edge n-gram autocomplete and no accent folding in the search.
- **Why not**: (inferred) The OpenSearch mapping provides edge n-gram autocomplete and accent folding, which the README uses.

## Consequences
### Positive
- Postgres stays a clean record of the data. The search index can be rebuilt at any time.
- Each store does the job it is best at.

### Negative
- Data is held twice, and the two copies must be kept in step.

### Risks
- A failure between the two writes leaves them different until the next run. See [risk R-02](../architecture/11-risks-and-technical-debt.md).
