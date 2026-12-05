# C4 Level 1: System Context, Search Stack

This diagram shows the Search Stack as one box, the two people who use it and the external systems it depends on. It is for everyone.

```mermaid
flowchart TB
    maint(["<b>Maintainer</b><br/>[Person]<br/>Builds and publishes the indexer image"])
    user(["<b>Local user</b><br/>[Person]<br/>Runs the stack and searches the products"])
    stack["<b>Search Stack</b><br/>[Software System]<br/>Searchable index of 42,191 grocery and pharmacy products on one machine"]
    csv["<b>BD_Products_CSV</b><br/>[External System: GitHub repository]<br/>Four store CSV files and the picture files"]
    hub["<b>Docker Hub</b><br/>[External System: container registry]<br/>Hosts the published indexer image"]

    maint -->|"Publishes the indexer image using<br/>[docker buildx, HTTPS]"| hub
    hub -->|"Provides the indexer image on pull<br/>[Docker registry API, HTTPS]"| stack
    stack -->|"Downloads the four CSV files at image build time<br/>[HTTPS]"| csv
    user -->|"Searches products and runs SQL queries<br/>[HTTP and SQL on 127.0.0.1]"| stack
    user -->|"Loads the picture linked by image_url<br/>[HTTPS] (inferred)"| csv

    classDef c4person fill:#08427b,stroke:#052e56,color:#ffffff
    classDef c4system fill:#1168bd,stroke:#0b4884,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    class maint,user c4person
    class stack c4system
    class csv,hub c4external
```

## Elements

| Element | Type | Technology | Responsibility |
|---------|------|------------|----------------|
| Maintainer | Person (role) | Git, Docker | Keeps the code, the compose file and the published image up to date |
| Local user | Person (role) | Browser, curl or a SQL client | Starts the stack on their own machine and searches the products |
| Search Stack | Software system | Docker Compose, Postgres 18, OpenSearch 3.10.0, Python 3.14 | Loads the store CSV files and makes them searchable on the loopback address |
| BD_Products_CSV | External system | GitHub repository | Source of the CSV files and the picture files |
| Docker Hub | External system | Container registry | Stores the indexer image that Compose pulls |

## Relationships

| From | To | Description | Protocol / technology |
|------|----|-------------|-----------------------|
| Maintainer | Docker Hub | Publishes the indexer image | docker buildx, HTTPS |
| Docker Hub | Search Stack | Provides the indexer image when Compose pulls it | Docker registry API, HTTPS |
| Search Stack | BD_Products_CSV | Downloads the four CSV files when the image is built | HTTPS (`ADD` in the Dockerfile) |
| Local user | Search Stack | Searches the products and runs SQL queries | HTTP on `127.0.0.1:9200`, SQL on `127.0.0.1:5432` |
| Local user | BD_Products_CSV | Loads the picture linked by each product's `image_url` | HTTPS (inferred: the browser fetches the link) |

The store websites are the origin of the names and prices. The stack does not contact them at runtime, so they have no arrow.

**Evidence:** `indexer/Dockerfile`, `docker-compose.yml`, `indexer/indexer.py` (`IMAGE_BASE_URL`), `README.md` (build and search sections)
