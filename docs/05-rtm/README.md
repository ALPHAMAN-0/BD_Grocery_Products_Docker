# Requirements Traceability Matrix

The requirements come from the README (feature lists, quick start, data model and terms) and from behaviour the code clearly implements. A row marked `Inferred from code` is not stated in a document; it was found in the code. The matrix was traced on 2026-12-06 against commit `60fcd21`. The repository has no automated tests, so every row reads "None (no automated test)" in the Verification column.

**Status legend:** `Implemented` (code exists and does what the requirement says) · `Partial` (some of it exists) · `Not implemented` (stated but missing in code) · `Unverified` (code exists, but reading it cannot tell whether it works) · `Removed` (dropped, kept for history).

## Functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| FR-01 | Load each store's products (name, price, picture path) from its `products.csv` file, and stop if the header is not `name,price,image_path` | `README.md` | [§5](../02-arc42/05-building-block-view.md), [C4 Level 3](../03-c4-model/03-component.md), [ADR-0004](../04-adr/0004-csv-in-image-pictures-linked.md) | `indexer/indexer.py`, `indexer/Dockerfile` | None (no automated test) | Implemented |
| FR-02 | Skip rows with no name, no picture path or a price of 0 or less, and skip exact duplicate rows in one run | `README.md` | [§8](../02-arc42/08-crosscutting-concepts.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-03 | Store products in Postgres with a unique key of store, name, price and picture path | `README.md` | [§5](../02-arc42/05-building-block-view.md), [ADR-0007](../04-adr/0007-identify-products-by-natural-key.md) | `db/schema.sql`, `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-04 | Make the stored products match the CSV files on every run: add new products, update picture URLs, and remove products that are no longer listed | `README.md` | [§6](../02-arc42/06-runtime-view.md), [ADR-0003](../04-adr/0003-full-sync-on-every-run.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-05 | Index every product in OpenSearch with the Postgres id as document id, and point the `products` alias at the current index | `README.md` | [§4](../02-arc42/04-solution-strategy.md), [ADR-0006](../04-adr/0006-versioned-index-behind-alias.md) | `indexer/indexer.py`, `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-06 | Full-text search on the product name, lowercased and with accents folded | `README.md` | [§5](../02-arc42/05-building-block-view.md), [ADR-0006](../04-adr/0006-versioned-index-behind-alias.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-07 | Search-as-you-type autocomplete on the product name | `README.md` | [§4](../02-arc42/04-solution-strategy.md), [ADR-0002](../04-adr/0002-postgres-source-of-truth-opensearch-index.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-08 | Filter products by store and by price range, and sort them by price | `README.md` | [§6](../02-arc42/06-runtime-view.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-09 | Count products per store | `README.md` | [§6](../02-arc42/06-runtime-view.md) | `opensearch/products_v1.json` | None (no automated test) | Implemented |
| FR-10 | Give each product a picture link that points to the BD_Products_CSV repository | `README.md` | [§3](../02-arc42/03-context-and-scope.md), [ADR-0004](../04-adr/0004-csv-in-image-pictures-linked.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| FR-11 | Search product names written in Bangla script | `README.md` | [§8](../02-arc42/08-crosscutting-concepts.md#internationalisation) | `opensearch/products_v1.json`, `indexer/indexer.py` | None (no automated test) | Unverified |
| FR-12 | Substring search on the product name in Postgres, with a trigram index | `README.md` | [§4](../02-arc42/04-solution-strategy.md), [ADR-0002](../04-adr/0002-postgres-source-of-truth-opensearch-index.md) | `db/schema.sql` | None (no automated test) | Implemented |

## Non-functional requirements

| ID | Requirement | Source | Design | Implementation | Verification | Status |
|----|-------------|--------|--------|----------------|--------------|--------|
| NFR-01 | Run only on the local machine: Postgres and OpenSearch listen on 127.0.0.1 only | `README.md` | [§7](../02-arc42/07-deployment-view.md), [ADR-0005](../04-adr/0005-docker-compose-local-stack.md) | `docker-compose.yml` | None (no automated test) | Implemented |
| NFR-02 | A repeated run changes nothing when the data has not changed | `README.md` | [§10](../02-arc42/10-quality-requirements.md), [ADR-0003](../04-adr/0003-full-sync-on-every-run.md) | `indexer/indexer.py` | None (no automated test) | Unverified |
| NFR-03 | A full sync of all products takes about 6 seconds (the author's run) | `README.md` | [§10](../02-arc42/10-quality-requirements.md) | `indexer/indexer.py` | None (no automated test) | Unverified |
| NFR-04 | The indexer waits for Postgres and OpenSearch to start, for up to `WAIT_SECONDS` (180 by default) | Inferred from code | [§8](../02-arc42/08-crosscutting-concepts.md) | `indexer/indexer.py`, `docker-compose.yml` | None (no automated test) | Implemented |
| NFR-05 | Pin versions: the Python libraries, the Postgres 18 and OpenSearch 3.10.0 images, and a fixed data version | Inferred from code | [§2](../02-arc42/02-architecture-constraints.md), [§11](../02-arc42/11-risks-and-technical-debt.md) | `indexer/requirements.txt`, `docker-compose.yml`, `indexer/Dockerfile` | None (no automated test) | Partial |
| NFR-06 | Keep the local env file out of git and out of the image | Inferred from code | [§8](../02-arc42/08-crosscutting-concepts.md) | `.gitignore`, `.dockerignore` | None (no automated test) | Implemented |
| NFR-07 | Start the whole stack with one command (`docker compose up -d`) | `README.md` | [§7](../02-arc42/07-deployment-view.md), [ADR-0005](../04-adr/0005-docker-compose-local-stack.md) | `docker-compose.yml` | None (no automated test) | Implemented |
| NFR-08 | On any failure, log the error with a traceback and exit with status 1 | Inferred from code | [§8](../02-arc42/08-crosscutting-concepts.md) | `indexer/indexer.py` | None (no automated test) | Implemented |
| NFR-09 | State the data-use terms (personal and research use only, no resale) in the README | `README.md` | [§3](../02-arc42/03-context-and-scope.md), [§11](../02-arc42/11-risks-and-technical-debt.md) | `README.md` | None (no automated test) | Implemented |

## Coverage summary

| Measure | Count |
|---------|-------|
| Requirements | 21 (12 FR, 9 NFR) |
| With an automated test | 0 |
| Implemented / Partial / Not implemented / Unverified / Removed | 17 / 1 / 0 / 3 / 0 |

Rows added on 2026-12-06 because the earlier matrix did not list them: FR-11, FR-12, NFR-07, NFR-08 and NFR-09. Their IDs are new; no earlier ID was changed.

## Gaps

- **No automated test:** all 21 requirements. There is no test folder and no test runner.
- **Partly met:** NFR-05. The data version defaults to `main`, the Python base image uses a tag and not a digest, and the compose file uses the `latest` tag for the indexer image ([risks R-01 and R-03](../02-arc42/11-risks-and-technical-debt.md)).
- **Unverified:** FR-11 (only the README example shows Bangla search), NFR-02 and NFR-03 (the README gives the results, but no test checks them).
- **Stated but not implemented:** none found. The README examples match the mapping and the schema.
