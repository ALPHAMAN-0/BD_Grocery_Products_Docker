# ADR-0005: Docker Compose for a local stack

**Date**: unknown
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown.

## Context
The stack has two databases and one data loader. Each one needs a specific version, a port and a health check. The README asks the user for only Docker, and one command should start everything. The compose file says the stack is for local use only.

## Decision
We run Postgres, OpenSearch and the indexer with Docker Compose, in `docker-compose.yml`. The ports are bound to 127.0.0.1. OpenSearch security is switched off for local use.

## Alternatives Considered
### Alternative 1: Hosted search and database services
- **Pros**: No local memory use. Can be shared.
- **Cons**: Costs money and needs accounts. Needs more setup and secrets.
- **Why not**: (inferred) The README targets a single user on their own machine.

### Alternative 2: Install the services by hand
- **Pros**: No Docker needed.
- **Cons**: Many steps and version drift.
- **Why not**: (inferred) The README's quick start is one command.

### Alternative 3: Kubernetes or another orchestrator
- **Pros**: Scales and is production-ready.
- **Cons**: Far more setup for three services.
- **Why not**: (inferred) Overkill for one machine.

## Consequences
### Positive
- One command to start, one to stop, and one to rerun the indexer.
- Health checks let the indexer wait for both services.

### Negative
- Docker needs memory. The README quick start says about 2 GB, and its troubleshooting section says at least 4 GB.

### Risks
- Security is off on OpenSearch. The loopback binding is the only protection (see [risk R-07](../architecture/11-risks-and-technical-debt.md)).
