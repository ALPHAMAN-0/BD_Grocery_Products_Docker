# BD Grocery Products Docker: documentation

BD Grocery Products Docker is a local search stack for about 42,000 grocery and pharmacy products from four stores in Bangladesh. Docker Compose runs Postgres, OpenSearch and a one-shot Python indexer. The main technology is Postgres 18 with OpenSearch 3.10 and Python 3.14. The project guide for users is the [README](../README.md) at the top of the repository.

## The five pillars

| # | Pillar | What it answers | Start here |
|---|--------|-----------------|------------|
| 1 | Docs as Code | How these docs are written, reviewed and kept current | [01-docs-as-code](01-docs-as-code/README.md) |
| 2 | arc42 | The whole architecture, in 12 standard sections | [02-arc42](02-arc42/README.md) |
| 3 | C4 model | Architecture diagrams: context, containers, components, code | [03-c4-model](03-c4-model/README.md) |
| 4 | ADR (MADR) | Why each significant technical decision was made | [04-adr](04-adr/README.md) |
| 5 | RTM | Requirement, design, code and test, and the gaps | [05-rtm](05-rtm/README.md) |

## Where to start

| You are | Read |
|---------|------|
| New to the project | [arc42 section 1, Introduction](02-arc42/01-introduction-and-goals.md), then [C4 Level 1](03-c4-model/01-system-context.md) and [Level 2](03-c4-model/02-container.md) |
| About to change the code | [Docs as Code guide](01-docs-as-code/README.md) and the [ADR index](04-adr/README.md) |
| Reviewing or testing | [Traceability matrix](05-rtm/README.md) |
| Running or deploying it | [arc42 section 7, Deployment view](02-arc42/07-deployment-view.md) |

## Other documentation

- [../README.md](../README.md): the project guide for users (quick start, searching, configuration and troubleshooting). It is outside this folder and was not changed by this documentation.

## Status

| Generated | Commit | Scope |
|-----------|--------|-------|
| 2026-12-06 | `60fcd21` | Whole repository. Migrated from the 2026-12-05 layout (arc42 in `architecture/`, ADRs in `adr/`, RTM in `requirements/`). ADR-0007 added; ADR-0001 rewritten; RTM rows FR-11, FR-12 and NFR-07 to NFR-09 added |
