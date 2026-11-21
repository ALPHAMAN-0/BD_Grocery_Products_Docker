# BD Grocery Products: Docker Search Stack

[![Docker image](https://img.shields.io/docker/v/siam001/bd-products-indexer?sort=semver&label=docker%20image)](https://hub.docker.com/r/siam001/bd-products-indexer)
[![Image size](https://img.shields.io/docker/image-size/siam001/bd-products-indexer/latest?label=image%20size)](https://hub.docker.com/r/siam001/bd-products-indexer)
[![Docker pulls](https://img.shields.io/docker/pulls/siam001/bd-products-indexer)](https://hub.docker.com/r/siam001/bd-products-indexer)
[![Data](https://img.shields.io/badge/data-BD__Products__CSV-blue)](https://github.com/ALPHAMAN-0/BD_Products_CSV)
![Postgres 18](https://img.shields.io/badge/Postgres-18-336791?logo=postgresql&logoColor=white)
![OpenSearch 3.10](https://img.shields.io/badge/OpenSearch-3.10-005EB8?logo=opensearch&logoColor=white)
![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)

A ready-to-run search engine for **42,191 products** from four online grocery stores and pharmacies in Bangladesh: Chaldal, Shwapno, Prince Bazar and Arogga. One command starts Postgres and OpenSearch and fills both with every product's name, price and picture link.

```bash
git clone https://github.com/ALPHAMAN-0/BD_Grocery_Products_Docker.git
cd BD_Grocery_Products_Docker
docker compose up -d
```

## Contents

- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [Services](#services)
- [Searching](#searching)
- [Data model](#data-model)
- [The indexer](#the-indexer)
- [Configuration](#configuration)
- [Building the image yourself](#building-the-image-yourself)
- [Project structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Data source and terms](#data-source-and-terms)

## How it works

```mermaid
flowchart LR
    A["BD_Products_CSV<br/>4 store CSVs on GitHub"] -->|baked into the image| B["indexer<br/>(Python)"]
    B -->|full sync| C[("Postgres 18<br/>products table")]
    C -->|rows with ids| B
    B -->|bulk index| D[("OpenSearch 3.10<br/>products index")]
    D -.->|image_url| E["Product pictures<br/>on GitHub"]
```

1. **The data** comes from [BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV): one CSV per store with `name`, `price` and `image_path`. The four CSVs (about 4 MB) are built into the indexer image, so the stack works offline once it's pulled.
2. **The indexer** loads every product into Postgres, then indexes the same rows into OpenSearch, and exits.
3. **The pictures** (2.1 GB of WebP files) are not in the image. Each product has an `image_url` that points to its picture in the BD_Products_CSV repository.

| Store | Website | Products |
|---|---|---|
| Arogga | [arogga.com](https://www.arogga.com) | 21,660 |
| Shwapno | [shwapno.com](https://www.shwapno.com) | 9,366 |
| Prince Bazar | [princebazarbd.com](https://princebazarbd.com) | 7,791 |
| Chaldal | [chaldal.com](https://chaldal.com) | 3,374 |
| **Total** | | **42,191** |

## Quick start

**You need:** [Docker Desktop](https://www.docker.com/products/docker-desktop/) (or Docker Engine with Compose v2) and about 2 GB of free memory for Docker.

```bash
git clone https://github.com/ALPHAMAN-0/BD_Grocery_Products_Docker.git
cd BD_Grocery_Products_Docker
docker compose up -d
```

The first start pulls the Docker images (about 1.8 GB once unpacked, mostly OpenSearch) and takes a few minutes. Postgres and OpenSearch start first. Once both are healthy, the indexer runs once and exits. Check that it finished:

```bash
docker compose logs indexer
```

```text
INFO Read /data/chaldal-all/products.csv: 3374 products, 0 skipped
INFO Read /data/shwapno-all/products.csv: 9366 products, 0 skipped
INFO Read /data/prince-bazar-all/products.csv: 7791 products, 0 skipped
INFO Read /data/arogga-all/products.csv: 21660 products, 0 skipped
INFO Postgres: 42191 added, 0 updated, 0 removed
INFO OpenSearch: 42191 documents in products_v1 (alias products)
INFO Done in 6s
```

Then search:

```bash
curl 'localhost:9200/products/_search?q=name:horlicks&pretty'
```

| Task | Command |
|---|---|
| Start everything | `docker compose up -d` |
| Run the indexer again | `docker compose run --rm indexer` |
| See what's running | `docker compose ps` |
| Stop, keep the data | `docker compose down` |
| Stop and delete all data | `docker compose down -v` |

## Services

| Service | Image | Address on your machine | What it does |
|---|---|---|---|
| `postgres` | `postgres:18-alpine` | `localhost:5432`, database `products`, user `search`, password `search` | Source of truth: one row per product |
| `opensearch` | `opensearchproject/opensearch:3.10.0` | `http://localhost:9200` | Full-text search, autocomplete, filters |
| `indexer` | [`siam001/bd-products-indexer`](https://hub.docker.com/r/siam001/bd-products-indexer) | none | Loads the CSVs into both, then exits |

Both ports listen on `127.0.0.1` only. You can change them in `.env` (see [Configuration](#configuration)).

## Searching

### OpenSearch

Search the `products` alias. It always points to the current index (`products_v1`).

**Full-text search** on the product name:

```bash
curl -s localhost:9200/products/_search -H 'Content-Type: application/json' -d '{
  "query": { "match": { "name": "horlicks" } }
}'
```

```json
{
  "hits": {
    "total": { "value": 62, "relation": "eq" },
    "hits": [
      {
        "_id": "1928",
        "_source": {
          "store": "chaldal",
          "name": "Kishwan Horlicks Biscuit",
          "price": 70.0,
          "image_url": "https://raw.githubusercontent.com/ALPHAMAN-0/BD_Products_CSV/main/chaldal-all/images/kishwan-horlicks-biscuit-250-gm-132361.webp"
        }
      }
    ]
  }
}
```

**Autocomplete** (search-as-you-type) with the `name.autocomplete` field. `nesc` finds Nescafé products:

```bash
curl -s localhost:9200/products/_search -H 'Content-Type: application/json' -d '{
  "query": { "match": { "name.autocomplete": "nesc" } }
}'
```

**Bangla text** works too. `কালোজিরা` (black seed) finds 16 products:

```bash
curl -s localhost:9200/products/_search -H 'Content-Type: application/json' -d '{
  "query": { "match": { "name": "কালোজিরা" } }
}'
```

**Filter and sort**: rice products at Shwapno for 100 BDT or less, cheapest first:

```bash
curl -s localhost:9200/products/_search -H 'Content-Type: application/json' -d '{
  "query": {
    "bool": {
      "must":   { "match": { "name": "rice" } },
      "filter": [
        { "term":  { "store": "shwapno" } },
        { "range": { "price": { "lte": 100 } } }
      ]
    }
  },
  "sort": [ { "price": "asc" } ]
}'
```

**Count products per store**:

```bash
curl -s 'localhost:9200/products/_search?size=0' -H 'Content-Type: application/json' -d '{
  "aggs": { "stores": { "terms": { "field": "store" } } }
}'
```

### Postgres

Open a SQL shell:

```bash
docker compose exec postgres psql -U search -d products
```

```sql
SELECT s.name AS store, count(*) AS products, min(p.price) AS cheapest, round(avg(p.price), 2) AS average
FROM products p JOIN stores s ON s.slug = p.store
GROUP BY s.name ORDER BY products DESC;
```

```text
    store     | products | cheapest | average
--------------+----------+----------+---------
 Arogga       |    21660 |     0.19 |  851.31
 Shwapno      |     9366 |     5.00 |  448.54
 Prince Bazar |     7791 |     7.00 |  430.99
 Chaldal      |     3374 |     5.00 |  362.78
```

Name searches with `ILIKE` are fast thanks to a trigram index:

```sql
SELECT store, name, price FROM products WHERE name ILIKE '%nescafe classic%' ORDER BY price LIMIT 5;
```

Or connect any SQL client to `postgresql://search:search@localhost:5432/products`.

## Data model

### Postgres ([`db/schema.sql`](db/schema.sql))

**`stores`**

| Column | Type | Example |
|---|---|---|
| `slug` | `text`, primary key | `chaldal` |
| `name` | `text` | `Chaldal` |
| `website` | `text` | `https://chaldal.com` |

**`products`**

| Column | Type | Example |
|---|---|---|
| `id` | `bigint`, primary key | `1928` |
| `store` | `text`, references `stores.slug` | `chaldal` |
| `name` | `text` | `Kishwan Horlicks Biscuit` |
| `price` | `numeric(12,2)`, always > 0 | `70.00` |
| `currency` | `char(3)` | `BDT` |
| `image_path` | `text`, relative to the store folder | `images/kishwan-horlicks-biscuit-250-gm-132361.webp` |
| `image_url` | `text`, full link to the picture | `https://raw.githubusercontent.com/...webp` |
| `updated_at` | `timestamptz` | `2026-11-21 16:05:34+00` |

The CSVs have no product id, and the same name can appear with different prices or pictures. So a product is identified by `(store, name, price, image_path)` together, which is a unique constraint.

### OpenSearch ([`opensearch/products_v1.json`](opensearch/products_v1.json))

Index `products_v1`, alias `products`. The mapping is strict, so unknown fields are rejected.

| Field | Type | Use it for |
|---|---|---|
| `id` | `long` | Same as the Postgres `id`, and the document `_id` |
| `store` | `keyword` | Filters and counts: `chaldal`, `shwapno`, `prince-bazar`, `arogga` |
| `store_name` | `keyword` | Display: `Chaldal`, `Prince Bazar`, … |
| `name` | `text` | Full-text search (lowercased, accents folded) |
| `name.autocomplete` | `text` (edge n-grams, 2–20 characters) | Search-as-you-type |
| `name.keyword` | `keyword` | Exact match and sorting by name |
| `price` | `scaled_float` (2 decimals) | Range filters and sorting |
| `currency` | `keyword` | Always `BDT` |
| `image_path`, `image_url` | `keyword`, not searchable | Showing the picture |
| `synced_at` | `date` | When the indexer last wrote the document |

## The indexer

[`indexer/indexer.py`](indexer/indexer.py) does a **full sync** on every run, so you can run it as often as you like:

1. Reads the four CSVs and checks each row has a name, a picture and a price above 0.
2. Applies `schema.sql` (safe to repeat) and makes the `products` table match the CSVs in one transaction: new rows are added, and rows that are no longer in the CSVs are removed.
3. Creates the OpenSearch index from `products_v1.json` if it doesn't exist, then bulk-indexes every row using the Postgres `id` as the document id.
4. Deletes documents left over from earlier runs and points the `products` alias at `products_v1`.
5. Checks that OpenSearch and Postgres hold the same number of products, and exits with status `1` if anything went wrong.

A run takes about 6 seconds. Running it twice in a row changes nothing: `0 added, 0 updated, 0 removed`.

## Configuration

### Compose settings

Copy [`.env.example`](.env.example) to `.env` and change what you need:

| Variable | Default | Meaning |
|---|---|---|
| `POSTGRES_PASSWORD` | `search` | Password for the Postgres user `search` |
| `POSTGRES_PORT` | `5432` | Postgres port on your machine |
| `OPENSEARCH_PORT` | `9200` | OpenSearch port on your machine |

### Indexer settings

Set these as environment variables on the `indexer` service if you run it somewhere else:

| Variable | Default | Meaning |
|---|---|---|
| `DATABASE_URL` | `postgresql://search:search@postgres:5432/products` | Postgres connection |
| `OPENSEARCH_URL` | `http://opensearch:9200` | OpenSearch address |
| `INDEX_NAME` | `products_v1` | Index to write to |
| `INDEX_ALIAS` | `products` | Alias pointed at `INDEX_NAME` |
| `DATA_DIR` | `/data` | Folder with `<store>-all/products.csv` files |
| `IMAGE_BASE_URL` | `https://raw.githubusercontent.com/ALPHAMAN-0/BD_Products_CSV/main` | Start of every `image_url` |
| `WAIT_SECONDS` | `180` | How long to wait for Postgres and OpenSearch to start |

## Building the image yourself

`docker compose up` uses the published image from Docker Hub. To build your own, which downloads the latest CSVs from BD_Products_CSV:

```bash
docker compose build
docker compose run --rm indexer
```

Pin the data to a specific version of BD_Products_CSV (a branch, tag or commit):

```bash
docker compose build --build-arg DATA_REF=<commit-sha>
```

Index your own copy of the CSVs without rebuilding, by mounting a local clone of BD_Products_CSV:

```bash
docker compose run --rm -v /path/to/BD_Products_CSV:/data:ro indexer
```

Publish a multi-platform image (Intel/AMD and Apple Silicon) to Docker Hub. This needs a builder that supports several platforms, which `docker buildx create --use` sets up once:

```bash
docker buildx build --platform linux/amd64,linux/arm64 \
  -f indexer/Dockerfile -t <your-user>/bd-products-indexer:latest --push .
```

## Project structure

```text
BD_Grocery_Products_Docker/
├── docker-compose.yml        # Postgres + OpenSearch + indexer
├── .env.example              # optional settings: password and ports
├── db/
│   └── schema.sql            # stores and products tables, indexes
├── opensearch/
│   └── products_v1.json      # index settings, analyzers and mapping
└── indexer/
    ├── Dockerfile            # Python 3.14 image with the four CSVs built in
    ├── requirements.txt      # psycopg, opensearch-py
    └── indexer.py            # CSV → Postgres → OpenSearch sync
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `port is already allocated` | Another program uses 5432 or 9200. Set `POSTGRES_PORT` or `OPENSEARCH_PORT` in `.env`. |
| OpenSearch keeps restarting or the indexer waits forever | Give Docker more memory (Docker Desktop → Settings → Resources, at least 4 GB). On Linux, also run `sudo sysctl -w vm.max_map_count=262144`. |
| `Indexing failed` in the indexer log | The lines above it say why. Run `docker compose ps` to check both services are `healthy`, then `docker compose run --rm indexer`. |
| Start over with empty databases | `docker compose down -v && docker compose up -d` |

**Security:** this setup is for your own machine. OpenSearch runs without a login, and the Postgres password is a default. Both only listen on `127.0.0.1`. Don't expose them to a network as they are.

## Data source and terms

The product data comes from [ALPHAMAN-0/BD_Products_CSV](https://github.com/ALPHAMAN-0/BD_Products_CSV). Prices are what each store's website showed when it was collected in November 2026, and they aren't kept up to date.

The product names, prices and pictures belong to each store, and the pictures may also be copyrighted by the brands. See [Terms of use](https://github.com/ALPHAMAN-0/BD_Products_CSV#terms-of-use) in the data repository. Use the data for personal and research purposes only, and don't resell it.
