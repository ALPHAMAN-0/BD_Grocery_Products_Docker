# ADR-0006: Versioned index behind an alias, with a strict mapping

**Date**: unknown
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown.

## Context
The search mapping defines analysers and field types. Changing a mapping in OpenSearch needs a new index. Clients should not need to know the index name. The mapping must also stop unknown fields from getting in by accident.

## Decision
The index is named `products_v1`, and the alias `products` always points to the current index. The mapping sets `dynamic` to `strict`, so unknown fields are rejected. The indexer creates the index from `opensearch/products_v1.json` if it does not exist.

## Alternatives Considered
### Alternative 1: One index updated in place
- **Pros**: No alias to manage.
- **Cons**: A mapping change needs a full reindex under the same name, with downtime.
- **Why not**: (inferred) A new version can be built before the alias moves.

### Alternative 2: Dynamic mapping
- **Pros**: Less to maintain.
- **Cons**: Field types can be guessed wrongly. Typos create new fields.
- **Why not**: (inferred) The strict mapping keeps the field set known. The README documents each field.

## Consequences
### Positive
- Clients search `products` and need no change when the version changes.
- Typos in field names fail fast.

### Negative
- A new mapping version means a new index name and an update of the mapping file.

### Risks
- Only the alias is moved. An old index stays on disk until it is deleted. The current indexer does not delete old indexes (inferred from `indexer/indexer.py`).
