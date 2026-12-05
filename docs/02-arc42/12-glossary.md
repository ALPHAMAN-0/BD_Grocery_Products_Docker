# 12. Glossary

Terms are sorted alphabetically. Each one is defined as it is used in this repository.

| Term | Definition |
|------|------------|
| ADR | Architecture Decision Record: a short, dated note on one decision. See [section 9](09-architecture-decisions.md) |
| Alias | A name, `products`, that points to the current OpenSearch index. Searches use the alias |
| arc42 | The architecture documentation template used in this folder (https://arc42.org) |
| asciifolding | An OpenSearch token filter. It turns accented letters into plain ones |
| BD_Products_CSV | The separate data repository with four CSV files and the pictures |
| C4 model | The set of diagram levels (context, container, component, code) used in the [C4 folder](../03-c4-model/README.md) |
| COPY | The Postgres bulk-load command, used by the Indexer to fill a temporary table |
| Edge n-gram | Word-start pieces (2 to 20 characters) used for autocomplete |
| Full sync | A run that makes the stored data match the CSV files exactly |
| Healthcheck | A compose test that reports whether a service is ready. The Indexer starts only after Postgres and OpenSearch pass theirs |
| Index | An OpenSearch collection of documents. Here `products_v1` |
| Indexer | The one-shot Python container that loads and indexes the data |
| Loopback | The `127.0.0.1` address. Only the local machine can reach it |
| MADR | Markdown Architectural Decision Records, the format of the ADRs in [04-adr](../04-adr/README.md) |
| Natural key | The four values (store, name, price, picture path) that identify a product |
| OpenSearch | The search engine that holds the search index (version 3.10.0 here) |
| Picture path | The path of a WebP picture, relative to a store folder |
| Picture URL | The full link to a picture, built from `IMAGE_BASE_URL` |
| Postgres | The PostgreSQL database that holds the source of truth (version 18 here) |
| RTM | Requirements Traceability Matrix: each requirement with its design, code, tests and status. See [the RTM](../05-rtm/README.md) |
| scaled_float | An OpenSearch number type. Here, a price with two decimals |
| Store slug | A short store id: `chaldal`, `shwapno`, `prince-bazar`, `arogga` |
| Trigram index | A Postgres index (from the `pg_trgm` extension) that speeds up `ILIKE` searches on names |

**Evidence:** `db/schema.sql`, `opensearch/products_v1.json`, `indexer/indexer.py`, `docker-compose.yml`, `README.md`
