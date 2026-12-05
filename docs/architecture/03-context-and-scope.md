# 3. Context and Scope

## Business context

A person who wants to compare grocery and pharmacy prices in Bangladesh, or who does research on the data, uses this stack. The data is a snapshot. The README says prices were taken from the store websites in November 2026 and are not kept up to date.

## Technical context

| Partner | Channel | What flows |
|---|---|---|
| BD_Products_CSV (GitHub) | HTTPS download at image build time | Four CSV files with name, price and picture path |
| BD_Products_CSV (GitHub) | HTTPS when a picture is viewed | Picture files (WebP), linked by `image_url`. Not stored here |
| Docker Hub | Image pull | The indexer image |
| Local user | Browser, curl or SQL client on the loopback address | Search queries and SQL queries |
| Store websites | None at runtime | Only the origin of the data |

## Context diagram

```mermaid
flowchart LR
    user["Local user"]
    subgraph local["Your machine (Docker Compose)"]
        indexer["Indexer container"]
        pg[("Postgres 18")]
        os[("OpenSearch 3.10")]
    end
    gh["BD_Products_CSV on GitHub"]
    hub["Docker Hub"]
    user -->|"SQL on 127.0.0.1:5432"| pg
    user -->|"HTTP search on 127.0.0.1:9200"| os
    hub -->|"image pull"| indexer
    gh -->|"CSV files at build time"| indexer
    indexer -->|"full sync"| pg
    indexer -->|"bulk index"| os
    user -->|"picture requests"| gh
```

## Scope

In scope: loading the CSV data, the two databases, the schema and mapping, the indexer and the compose file.

Out of scope: the scraping of the stores (done in BD_Products_CSV), a web front end, user accounts, and any hosted or public deployment.
