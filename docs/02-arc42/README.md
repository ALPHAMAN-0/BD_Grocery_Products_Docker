# arc42 Architecture Documentation

This folder describes the architecture of the BD Grocery Products Docker search stack in the [arc42](https://arc42.org) template, one file per section. The stack loads product names, prices and picture links for four Bangladeshi grocery and pharmacy stores into Postgres. It then indexes the same rows into OpenSearch. One `docker compose up -d` starts both databases and a one-shot Indexer (a Python script) that runs a full sync and exits. The C4 diagrams are in [03-c4-model](../03-c4-model/README.md), and the decisions are in [04-adr](../04-adr/README.md).

| § | Section | Summary for this project |
|---|---------|--------------------------|
| 1 | [Introduction and goals](01-introduction-and-goals.md) | The local product search, its key features, four quality goals and its stakeholders |
| 2 | [Architecture constraints](02-architecture-constraints.md) | Fixed versions of Python, Postgres and OpenSearch, the product identity rule, and the conventions |
| 3 | [Context and scope](03-context-and-scope.md) | The people and external systems around the stack, and what is out of scope |
| 4 | [Solution strategy](04-solution-strategy.md) | Why Postgres holds the data, why every run is a full sync, and why pictures stay on GitHub |
| 5 | [Building block view](05-building-block-view.md) | The compose services, the Indexer functions and the files they use |
| 6 | [Runtime view](06-runtime-view.md) | First start, keyword search and the failure path |
| 7 | [Deployment view](07-deployment-view.md) | One developer machine with Docker Compose, and the configuration names |
| 8 | [Crosscutting concepts](08-crosscutting-concepts.md) | Configuration, persistence, validation, error handling, security and testing |
| 9 | [Architecture decisions](09-architecture-decisions.md) | The index of the seven ADRs |
| 10 | [Quality requirements](10-quality-requirements.md) | Quality scenarios with their NFR IDs |
| 11 | [Risks and technical debt](11-risks-and-technical-debt.md) | Known risks, with evidence and a suggested mitigation |
| 12 | [Glossary](12-glossary.md) | Terms used in the code and in these pages |

## Quick tour

For a ten-minute overview, read section 1 (what the stack is for), section 3 (the context diagram), section 4 (the main choices) and section 5 (the blocks). The [C4 Level 2 container diagram](../03-c4-model/02-container.md) shows the same blocks as boxes.

**Evidence:** `README.md`, `docker-compose.yml`, `indexer/indexer.py`, `db/schema.sql`, `opensearch/products_v1.json`
