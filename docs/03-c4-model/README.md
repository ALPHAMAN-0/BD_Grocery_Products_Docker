# C4 Model

The C4 model shows the architecture as maps at different zoom levels, from the whole system down to its parts. Each page here is one level. The diagrams are the single source for the containers and components; the [arc42 pages](../02-arc42/README.md) link here instead of copying them.

| Level | Page | Shows | Audience |
|-------|------|-------|----------|
| 1 | [01-system-context.md](01-system-context.md) | The Search Stack as one box, its users and the external systems | Everyone |
| 2 | [02-container.md](02-container.md) | The containers (Postgres, OpenSearch, Indexer) and how they talk | Technical people |
| 3 | [03-component.md](03-component.md) | The functions inside the Indexer | Developers |
| 4 | [04-code.md](04-code.md) | The database tables the Indexer writes | Developers |
| + | [05-deployment.md](05-deployment.md) | Where the containers run on a developer machine, and how the image is built and pulled | Developers, operators |

## Legend

```mermaid
flowchart LR
    p(["<b>Person</b>"])
    s["<b>Software system</b><br/>this one"]
    c["<b>Container</b>"]
    k["<b>Component</b>"]
    x["<b>External system</b>"]
    d[("<b>Data store</b>")]
    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4component fill:#85bbf0,stroke:#5d82a8,color:#000000
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class p c4person
    class s c4system
    class c,d c4container
    class k c4component
    class x c4external
```

## Notation rules

1. Every element shows its name, its type in brackets, its technology and a one-line responsibility.
2. Every arrow points one way and has a label: a verb phrase and the protocol or technology.
3. Every diagram has a heading that gives its level and scope.
4. Each diagram stays small (about 15 elements at most).
5. Names are the same on every level and in every other pillar. The list is below.
6. Only what the code or the configuration shows. An arrow that depends on platform behaviour is marked `(inferred)`.

## Names used in every pillar

| Name | Kind | Where it runs |
|------|------|---------------|
| Maintainer | Person (role) | Builds and publishes the indexer image |
| Local user | Person (role) | Runs the stack and searches it |
| Search Stack | Software system | The whole repository |
| Postgres | Container (PostgreSQL 18) | `postgres` service in `docker-compose.yml` |
| OpenSearch | Container (OpenSearch 3.10.0) | `opensearch` service in `docker-compose.yml` |
| Indexer | Container (Python 3.14 script, runs once) | `indexer` service, built from `indexer/Dockerfile` |
| read_products, wait_for, sync_postgres, sync_opensearch, main | Components | Functions in `indexer/indexer.py` |
| Store CSV files | Data store (files in the image) | `/data/<store>-all/products.csv` in the image |
| BD_Products_CSV | External system (GitHub repository) | CSV files and picture files |
| Docker Hub | External system (container registry) | Hosts the published indexer image |

The store websites (Chaldal, Shwapno, Prince Bazar, Arogga) are the origin of the data. The stack does not contact them at runtime, so they are not drawn.

**Evidence:** `docker-compose.yml`, `indexer/Dockerfile`, `indexer/indexer.py`, `README.md`
