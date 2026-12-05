# arc42 Architecture Documentation

The architecture follows the arc42 template (https://arc42.org). Each section is one file.

BD Grocery Products is a local search stack. It loads product names, prices and picture links from four Bangladeshi grocery and pharmacy stores into Postgres. It then indexes the same rows into OpenSearch. One `docker compose up -d` starts both databases and runs a one-shot indexer (a Python script) that does a full sync and exits.

## Sections

1. [Introduction and goals](01-introduction-and-goals.md)
2. [Architecture constraints](02-architecture-constraints.md)
3. [Context and scope](03-context-and-scope.md)
4. [Solution strategy](04-solution-strategy.md)
5. [Building block view](05-building-block-view.md)
6. [Runtime view](06-runtime-view.md)
7. [Deployment view](07-deployment-view.md)
8. [Crosscutting concepts](08-crosscutting-concepts.md)
9. [Architecture decisions](09-architecture-decisions.md)
10. [Quality requirements](10-quality-requirements.md)
11. [Risks and technical debt](11-risks-and-technical-debt.md)
12. [Glossary](12-glossary.md)

Related: [ADR index](../adr/README.md) and [traceability matrix](../requirements/traceability-matrix.md).
