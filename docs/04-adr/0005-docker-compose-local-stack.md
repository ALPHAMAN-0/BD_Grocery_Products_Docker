---
status: accepted
date: 2026-11-21
decision-makers: project maintainers
---

# Docker Compose for a local stack

## Context and Problem Statement

The stack has two databases and one data loader. Each one needs a specific version, a port and a health check. The README asks the user for only Docker, and one command should start everything. The compose file says the stack is for local use only. How should the three services be run and started?

## Considered Options

* Docker Compose on the user's machine, ports bound to 127.0.0.1 (chosen)
* Hosted search and database services
* Install the services by hand
* Kubernetes or another orchestrator

## Decision Outcome

Chosen option: "Docker Compose on the user's machine", because one compose file starts Postgres, OpenSearch and the indexer with pinned images, health checks and fixed ports. The ports are bound to 127.0.0.1. The OpenSearch security plugin is switched off for local use.

### Consequences

* Good, because one command starts the stack, one stops it, and one reruns the indexer.
* Good, because health checks let the indexer wait until both services are ready.
* Bad, because Docker needs memory. The README quick start says about 2 GB, and its troubleshooting section says at least 4 GB.

### Confirmation

`docker-compose.yml` sets `DISABLE_SECURITY_PLUGIN` for OpenSearch, binds every published port to `127.0.0.1`, and starts the indexer only after both healthchecks pass (`depends_on` with `service_healthy`). OpenSearch has no login, so the loopback binding is the only protection. That is [risk R-07](../02-arc42/11-risks-and-technical-debt.md).

### Pros and Cons of the Options

#### Hosted search and database services

* Good, because they use no local memory and can be shared.
* Bad, because they cost money, need accounts and need secrets to be managed (inferred).

#### Install the services by hand

* Good, because Docker is not needed.
* Bad, because it takes many steps, and versions drift between machines (inferred).

#### Kubernetes or another orchestrator

* Good, because it scales and is built for production.
* Bad, because it needs far more setup for three services (inferred).

## More Information

Backfilled on 2026-12-05 from the code and converted to MADR on 2026-12-06. Evidence: `docker-compose.yml`, `README.md`, `.env.example`. The date is the first commit that added the compose file, 2026-11-21. The original reasoning was not recorded; points marked (inferred) are reconstructed.
