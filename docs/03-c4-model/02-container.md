# C4 Level 2: Container, Search Stack

This diagram opens the Search Stack box. It shows the three containers that Docker Compose runs, and the people and external systems around them. It is for technical readers.

```mermaid
flowchart TB
    user(["<b>Local user</b><br/>[Person]"])
    maint(["<b>Maintainer</b><br/>[Person]"])
    csv["<b>BD_Products_CSV</b><br/>[External System: GitHub]<br/>CSV and picture files"]
    hub["<b>Docker Hub</b><br/>[External System: registry]<br/>Indexer image"]
    subgraph boundary ["Search Stack [Software System]"]
        pg[("<b>Postgres</b><br/>[Container: PostgreSQL 18 Alpine]<br/>Source of truth: one row per product, and the stores table")]
        os[("<b>OpenSearch</b><br/>[Container: OpenSearch 3.10.0]<br/>Search index on the products alias")]
        ix["<b>Indexer</b><br/>[Container: Python 3.14]<br/>Loads the CSV files into both stores, then exits"]
    end

    hub -->|"Provides the image on pull<br/>[HTTPS]"| ix
    maint -->|"Publishes the image using<br/>[docker buildx]"| hub
    ix -->|"Full sync: schema, COPY and upsert<br/>[SQL over TCP, psycopg]"| pg
    ix -->|"Creates the index, bulk indexes, moves the alias<br/>[HTTP JSON, opensearch-py]"| os
    user -->|"Runs SQL queries<br/>[SQL on 127.0.0.1:5432]"| pg
    user -->|"Searches the products alias<br/>[HTTP JSON on 127.0.0.1:9200]"| os
    user -->|"Loads picture files<br/>[HTTPS] (inferred)"| csv

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class user,maint c4person
    class pg,os,ix c4container
    class csv,hub c4external
    style boundary fill:none,stroke:#444444,stroke-dasharray:5 5
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Postgres | Container (data store) | PostgreSQL 18, `postgres:18-alpine` | Holds the `stores` and `products` tables with the constraints and indexes |
| OpenSearch | Container (search engine) | OpenSearch 3.10.0, single node, security plugin off | Serves full-text search, autocomplete, filters and sorting through the `products` alias |
| Indexer | Container (batch job) | Python 3.14, psycopg 3.3.9, opensearch-py 3.2.0 | Reads the CSV files, syncs Postgres, indexes OpenSearch, checks the counts, then exits |
| BD_Products_CSV | External system | GitHub | Source of the data (the CSV files are baked into the Indexer image) |
| Docker Hub | External system | Container registry | Hosts the published indexer image |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Docker Hub | Indexer | Provides the image when Compose pulls it | HTTPS |
| Indexer | Postgres | Applies the schema, loads rows with COPY, upserts and deletes | SQL over TCP, psycopg |
| Indexer | OpenSearch | Creates the index if needed, bulk indexes, deletes stale documents, moves the alias | HTTP JSON, opensearch-py |
| Local user | Postgres | Runs SQL queries (published on `127.0.0.1`) | SQL |
| Local user | OpenSearch | Runs search requests on the `products` alias (published on `127.0.0.1`) | HTTP JSON |
| Local user | BD_Products_CSV | Loads picture files linked from the search results | HTTPS (inferred) |

The Indexer does not call BD_Products_CSV at runtime. Its CSV files come from the image. Compose starts the Indexer only after the healthchecks of Postgres and OpenSearch pass, and the Indexer is not restarted (`restart: "no"`).

**Evidence:** `docker-compose.yml`, `indexer/Dockerfile`, `indexer/indexer.py`, `indexer/requirements.txt`, `db/schema.sql`, `opensearch/products_v1.json`
