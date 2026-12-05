---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# Versioned index behind an alias, with a strict mapping

## Context and Problem Statement

The search mapping defines the analysers and the field types. Changing a mapping in OpenSearch needs a new index. Clients should not need to know the index name, and the mapping must stop unknown fields from getting in by accident. How should the index be named and how should the mapping be controlled?

## Considered Options

* Versioned index `products_v1` behind the alias `products`, with a strict mapping (chosen)
* One index, updated in place
* Dynamic mapping

## Decision Outcome

Chosen option: "Versioned index `products_v1` behind the alias `products`, with a strict mapping", because a new mapping version can be built beside the old one before the alias moves, and clients keep using the alias. The index is named `products_v1`, and the alias `products` always points to the current index. The mapping sets `dynamic` to `strict`, so unknown fields are rejected. The indexer creates the index from `opensearch/products_v1.json` if it does not exist.

### Consequences

* Good, because clients search `products` and need no change when the version changes.
* Good, because typos in field names fail fast.
* Bad, because a new mapping version means a new index name and an update of the mapping file.

### Confirmation

`opensearch/products_v1.json` sets `"dynamic": "strict"`. `sync_opensearch` in `indexer/indexer.py` creates the index from that file and moves the alias with `update_aliases`. The indexer does not delete old indexes. An old index stays until someone deletes it by hand.

### Pros and Cons of the Options

#### One index, updated in place

* Good, because there is no alias to manage.
* Bad, because a mapping change needs a full reindex under the same name, with downtime (inferred).

#### Dynamic mapping

* Good, because there is less to maintain.
* Bad, because field types can be guessed wrongly, and typos create new fields (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `opensearch/products_v1.json`, `indexer/indexer.py`, `README.md`. The date is the first commit that added the mapping, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed.
