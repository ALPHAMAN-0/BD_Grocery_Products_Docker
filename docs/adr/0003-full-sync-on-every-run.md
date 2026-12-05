# ADR-0003: Full sync on every run

**Date**: unknown
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown.

## Context
The source is four plain CSV files. They have no product id, no change timestamp and no change feed. A product is identified by four values together. Rows can be added, removed or changed between two snapshots. The README says the run is safe to repeat.

## Decision
Each run reads all CSV files and makes Postgres match them in one transaction. It then makes OpenSearch match Postgres. Products that are no longer in the CSV files are removed from both.

## Alternatives Considered
### Alternative 1: Incremental sync by timestamp
- **Pros**: Faster for big data sets.
- **Cons**: Needs a change time or a change feed. The CSV files have neither.
- **Why not**: (inferred) The source cannot tell which rows changed.

### Alternative 2: Insert only, with manual deletes
- **Pros**: Simple code.
- **Cons**: Old products stay in the search results.
- **Why not**: (inferred) The stack must show only products in the current data.

## Consequences
### Positive
- A second run changes nothing, which the README shows as `0 added, 0 updated, 0 removed`.
- No state is kept between runs.

### Negative
- Every run reads and compares the whole data set.

### Risks
- The full scan grows with the data (see [risk R-09](../architecture/11-risks-and-technical-debt.md)).
