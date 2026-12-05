---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# Full sync on every run

## Context and Problem Statement

The source is four plain CSV files. They have no product id, no change timestamp and no change feed. A product is identified by four values together (see [ADR-0007](0007-identify-products-by-natural-key.md)). Rows can be added, removed or changed between two snapshots, and the indexer must still show only the products in the current data. How should the indexer find out what changed?

## Considered Options

* Full sync on every run: read all rows, make both stores match them (chosen)
* Incremental sync by timestamp
* Insert only, with manual deletes

## Decision Outcome

Chosen option: "Full sync on every run", because the source cannot say which rows changed. Each run reads all CSV files and makes Postgres match them in one transaction. It then makes OpenSearch match Postgres. Products that are no longer in the CSV files are removed from both.

### Consequences

* Good, because a second run changes nothing. The README shows `0 added, 0 updated, 0 removed` for it.
* Good, because no state is kept between runs.
* Bad, because every run reads and compares the whole data set.

### Confirmation

`sync_postgres` in `indexer/indexer.py` deletes every product row that is not in the incoming set. `sync_opensearch` deletes every document with an older `synced_at` value than the current run. No automated test checks the second-run claim yet (see [RTM](../05-rtm/README.md), NFR-02). The growth of the full scan is recorded as [risk R-09](../02-arc42/11-risks-and-technical-debt.md).

### Pros and Cons of the Options

#### Incremental sync by timestamp

* Good, because it is faster for big data sets.
* Bad, because it needs a change time or a change feed, and the CSV files have neither (inferred).

#### Insert only, with manual deletes

* Good, because the code is simple.
* Bad, because old products stay in the search results (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `indexer/indexer.py`, `db/schema.sql`, `README.md`. The date is the first commit that added the indexer, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed.
