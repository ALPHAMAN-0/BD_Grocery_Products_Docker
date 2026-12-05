---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# Identify a product by store, name, price and picture path

## Context and Problem Statement

The CSV files have no product id. The same name can appear with different prices or pictures, and the full sync (see [ADR-0003](0003-full-sync-on-every-run.md)) must recognise the same product on every run. Postgres needs a key for the upsert and for removing products that have left the CSV files. How should a product be identified?

## Considered Options

* Store, name, price and picture path together, as a natural key (chosen)
* Store and name only
* A surrogate id only, with no natural key

## Decision Outcome

Chosen option: "Store, name, price and picture path together, as a natural key", because the CSV files give no other identity, and these four values are what tells two rows apart. Postgres enforces the key with the unique constraint `products_natural_key`. Postgres also gives each row its own generated `id`, and OpenSearch uses that `id` as the document id.

### Consequences

* Good, because a product is matched across runs without an id from the source.
* Good, because duplicate rows inside one run are skipped (see [RTM](../05-rtm/README.md), FR-02).
* Bad, because a changed price or picture path is a different product. The old row is removed and a new row with a new `id` is added. Only a changed picture URL is updated in place. The docstring of `indexer/indexer.py` says changed rows are updated, which is not what the code does ([risk R-10](../02-arc42/11-risks-and-technical-debt.md)).

### Confirmation

`db/schema.sql` declares `products_natural_key UNIQUE (store, name, price, image_path)`. In `sync_postgres`, the `DELETE` step compares rows on the same four values. A test for a price change would confirm the behaviour above; no such test exists yet.

### Pros and Cons of the Options

#### Store and name only

* Good, because the key is simple and the price can change without a new row.
* Bad, because the same name can appear with different prices or pictures, so distinct rows would collide (inferred from the comment in `db/schema.sql`).

#### A surrogate id only, with no natural key

* Good, because generated ids are stable inside one database.
* Bad, because the CSV files carry no id, so a full sync cannot match a row to the one from the previous run (inferred).

## More Information

Backfilled on 2026-12-06 from the code. Evidence: `db/schema.sql`, `indexer/indexer.py`. The date is the first commit that added the schema, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed. This decision was not recorded as an ADR before; it is the key that the data model in [arc42 section 8](../02-arc42/08-crosscutting-concepts.md) describes.
