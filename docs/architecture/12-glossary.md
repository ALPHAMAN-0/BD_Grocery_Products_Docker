# 12. Glossary

| Term | Meaning in this repo |
|------|----------------------|
| Alias | A name, `products`, that points to the current OpenSearch index. Searches use the alias |
| arc42 | The architecture documentation template used in this folder (https://arc42.org) |
| ADR | Architecture Decision Record. A short note on one decision |
| asciifolding | An OpenSearch token filter. It turns accented letters into plain ones |
| BD_Products_CSV | The separate data repository with four CSV files and the pictures |
| COPY | The Postgres bulk-load command, used by the indexer |
| Edge n-gram | Word-start pieces (2 to 20 characters) used for autocomplete |
| Full sync | A run that makes the stored data match the CSV files exactly |
| Index | An OpenSearch collection of documents. Here `products_v1` |
| Indexer | The one-shot Python container that loads and indexes the data |
| Natural key | The four values (store, name, price, picture path) that identify a product |
| Picture path | The path of a WebP picture, relative to a store folder |
| Picture URL | The full link to a picture, built from `IMAGE_BASE_URL` |
| scaled_float | An OpenSearch number type. Here, a price with two decimals |
| Store slug | A short store id: `chaldal`, `shwapno`, `prince-bazar`, `arogga` |
| Trigram index | A Postgres index that speeds up `ILIKE` searches on names (`pg_trgm`) |
| Loopback | The 127.0.0.1 address. Only the local machine can reach it |
