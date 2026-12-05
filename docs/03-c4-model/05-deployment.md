# C4 Deployment: developer machine, Docker Hub and the build

This supplementary diagram shows where the containers run. The stack has no hosted or cloud deployment. It runs on one developer machine with Docker Compose. The indexer image is built from the Dockerfile and published to Docker Hub, and Compose pulls it.

```mermaid
flowchart TB
    subgraph build ["Build machine [Deployment node: docker build]"]
        dockerfile["<b>Indexer image build</b><br/>[Artifact: indexer/Dockerfile]<br/>Installs the two Python libraries and adds the four CSV files"]
    end
    subgraph hub ["Docker Hub [Deployment node: container registry]"]
        imageHub["<b>bd-products-indexer image</b><br/>[Artifact: indexer image]<br/>Published with a multi-platform build"]
    end
    subgraph laptop ["Developer machine [Deployment node: Docker Compose, loopback only]"]
        pgI[("<b>Postgres</b><br/>[Container: postgres:18-alpine]<br/>Port 5432 on 127.0.0.1")]
        osI[("<b>OpenSearch</b><br/>[Container: opensearch 3.10.0]<br/>Port 9200 on 127.0.0.1")]
        ixI["<b>Indexer</b><br/>[Container: indexer image]<br/>Runs once, then exits"]
    end
    csvSrc["<b>BD_Products_CSV</b><br/>[External System: GitHub]<br/>Source of the CSV files"]

    csvSrc -.->|"Downloaded at build time<br/>[HTTPS]"| dockerfile
    dockerfile -->|"Pushed with docker buildx<br/>[HTTPS]"| imageHub
    imageHub -->|"Pulled by compose<br/>(pull_policy: missing)"| ixI
    ixI -->|"Full sync<br/>[SQL over TCP on the Compose network]"| pgI
    ixI -->|"Bulk index and alias<br/>[HTTP JSON on the Compose network]"| osI

    classDef c4container fill:#438dd5,stroke:#2e6295,color:#ffffff
    classDef c4external fill:#999999,stroke:#6b6b6b,color:#ffffff
    classDef c4artifact fill:#ffffff,stroke:#438dd5,color:#000000,stroke-dasharray:3 3
    class pgI,osI,ixI c4container
    class dockerfile,imageHub c4artifact
    class csvSrc c4external
    style build fill:none,stroke:#444444
    style hub fill:none,stroke:#444444
    style laptop fill:none,stroke:#444444
```

Legend: the dashed-outline boxes are artifacts (the Dockerfile build and the published image). Blue boxes are containers that run on the developer machine.

## Elements

| Element | Type | Technology | Notes |
|---------|------|------------|-------|
| Build machine | Deployment node | `docker compose build` or `docker build` | Runs `indexer/Dockerfile`. The build sets `DATA_REF` (default `main`) to choose the data version |
| Docker Hub | Deployment node | Container registry | Holds the published image, which Compose names in `docker-compose.yml` |
| Developer machine | Deployment node | Docker Desktop or Docker Engine with Compose v2 | About 2 GB of memory for Docker (README); at least 4 GB if OpenSearch restarts (README troubleshooting) |
| Postgres, OpenSearch, Indexer | Containers | Compose services | Postgres and OpenSearch have healthchecks. The Indexer waits for both |

## Volumes and ports

| Volume | Container path | Holds |
|--------|----------------|-------|
| `pgdata` | `/var/lib/postgresql` in Postgres | Database files |
| `osdata` | `/usr/share/opensearch/data` in OpenSearch | Index files |

Published ports are bound to `127.0.0.1`, so only the developer machine can reach them. The port numbers can be changed with the `POSTGRES_PORT` and `OPENSEARCH_PORT` settings.

## Production hosting

Not applicable: the repository shows no hosted deployment, and the README says the stack is for one user on their own machine.

**Evidence:** `docker-compose.yml`, `indexer/Dockerfile`, `.env.example`, `README.md` (quick start, building the image, troubleshooting)
