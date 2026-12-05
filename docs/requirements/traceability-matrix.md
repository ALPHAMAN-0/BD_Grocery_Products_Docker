# Requirements Traceability Matrix

**Last reviewed:** 2026-12-05 (reconstructed from the code)

## 1. Sources and status legend

Requirements come from the README (`README.md`) and from the code. A requirement marked "Inferred from code" is not stated in a document. It was found in the code.

| Status | Meaning |
|--------|---------|
| Implemented | The code or config does what the requirement says |
| Partial | Part of the requirement is in the code |
| Not implemented | Described in a document, but missing in the code |
| Unverified | Cannot be checked by reading the code alone |

Verification: no automated tests exist in this repository. Every verification entry is "None (no automated test)".

## 2. Requirements

| ID | Requirement | Source | Design (arc42 / ADR) | Implementation | Verification | Status |
|----|-------------|--------|----------------------|----------------|--------------|--------|
| FR-01 | Load product name, price and picture path from the four store CSV files | `README.md` | [§5](../architecture/05-building-block-view.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-02 | Skip rows with no name, no picture path, or a price of zero or less, and skip duplicate rows | `README.md` | [§8](../architecture/08-crosscutting-concepts.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-03 | Store products in Postgres with a unique key of store, name, price and picture path | `README.md` | [§5](../architecture/05-building-block-view.md), [ADR-0002](../adr/0002-postgres-source-of-truth-opensearch-index.md) | `db/schema.sql`, `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-04 | Make the stored products match the CSV files on every run: add, update picture URL, remove missing | `README.md` | [§6](../architecture/06-runtime-view.md), [ADR-0003](../adr/0003-full-sync-on-every-run.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-05 | Index every product in OpenSearch using the Postgres id as document id, and point the `products` alias at the current index | `README.md` | [§4](../architecture/04-solution-strategy.md), [ADR-0006](../adr/0006-versioned-index-behind-alias.md) | `indexer/indexer.py`, `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-06 | Full-text search on product name, lowercased and with accents folded | `README.md` | [§5](../architecture/05-building-block-view.md), [ADR-0006](../adr/0006-versioned-index-behind-alias.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-07 | Search-as-you-type autocomplete on product name | `README.md` | [§4](../architecture/04-solution-strategy.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-08 | Filter by store and by price range, and sort by price | `README.md` | [§6](../architecture/06-runtime-view.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-09 | Count products per store | `README.md` | [§6](../architecture/06-runtime-view.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-10 | Give each product a picture link that points to the BD_Products_CSV repository | `README.md` | [§3](../architecture/03-context-and-scope.md), [ADR-0004](../adr/0004-csv-in-image-pictures-linked.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| NFR-01 | Run only on the local machine: Postgres and OpenSearch listen on 127.0.0.1 only | `README.md` | [§7](../architecture/07-deployment-view.md), [ADR-0005](../adr/0005-docker-compose-local-stack.md) | `docker-compose.yml` | None (no automated test) | Implemented |
| NFR-02 | A repeated run changes nothing when the data has not changed | `README.md` | [§10](../architecture/10-quality-requirements.md), [ADR-0003](../adr/0003-full-sync-on-every-run.md) | `indexer/indexer.py` | None (no automated test) | Unverified |
| NFR-03 | A full sync of all products takes about 6 seconds (author's run) | `README.md` | [§10](../architecture/10-quality-requirements.md) | `indexer/indexer.py` | None (no automated test) | Unverified |
| NFR-04 | The indexer waits for Postgres and OpenSearch to start, for up to `WAIT_SECONDS` (180 by default) | Inferred from code | [§8](../architecture/08-crosscutting-concepts.md) | `indexer/indexer.py`, `docker-compose.yml` | None (no automated test) | Implemented |
| NFR-05 | Pin versions: Python libraries, Postgres 18 and OpenSearch 3.10.0 images, and a fixed data version | Inferred from code | [§2](../architecture/02-architecture-constraints.md), [§11](../architecture/11-risks-and-technical-debt.md) | `indexer/requirements.txt`, `docker-compose.yml`, `indexer/Dockerfile` | None (no automated test) | Partial |
| NFR-06 | Keep the local env file out of git and out of the image | Inferred from code | [§8](../architecture/08-crosscutting-concepts.md) | `.gitignore`, `.dockerignore` | None (no automated test) | Implemented |

## 3. Coverage summary

- Requirements: 16 (10 functional, 6 non-functional).
- With automated tests: 0.
- Implemented: 13. Partial: 1 (NFR-05). Unverified: 2 (NFR-02, NFR-03). Not implemented: 0.

## 4. Gaps

**Requirements without tests:** all 16. There is no test folder, and no test runner is configured.

**Partly met or unverified:**
- NFR-05: the data version defaults to `main`, the Python base image uses a tag and not a digest, and the compose file uses the `latest` tag of the indexer image.
- NFR-02 and NFR-03: the README gives these results, but the repo has no test that shows them.

**Documented features missing from the code:** none found. The README examples match the mapping and the schema.
