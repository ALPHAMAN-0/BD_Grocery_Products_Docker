# 10. Quality Requirements

## Quality tree

```mermaid
flowchart LR
    q["Quality"]
    q --> a["Reliability"]
    q --> b["Consistency"]
    q --> c["Security"]
    q --> d["Usability"]
    q --> e["Performance"]
    a --> a1["Safe re-runs"]
    a --> a2["Wait for services"]
    b --> b1["Counts match"]
    c --> c1["Loopback only"]
    d --> d1["One-command start"]
    e --> e1["Sync in seconds"]
```

## Quality scenarios

| ID | Attribute | Scenario | Measure | Status |
|----|-----------|----------|---------|--------|
| QS-01 | Reliability | The indexer runs a second time with no data change | Reports `0 added, 0 updated, 0 removed` (README) | Unverified: no test |
| QS-02 | Consistency | OpenSearch has fewer documents than Postgres | The run fails with exit status 1 | Implemented in `indexer/indexer.py` |
| QS-03 | Reliability | Postgres or OpenSearch starts slowly | The indexer retries for up to `WAIT_SECONDS` (default 180) | Implemented in `indexer/indexer.py` |
| QS-04 | Security | The stack runs on a laptop | Ports are bound to 127.0.0.1 | Implemented in `docker-compose.yml` |
| QS-05 | Performance | A full sync of 42,191 products | About 6 seconds (README, author's run) | Unverified: no test |
| QS-06 | Usability | A new user starts the stack | One command, `docker compose up -d` | Implemented in `docker-compose.yml` |

The traceability matrix lists these as requirements: [NFR rows](../requirements/traceability-matrix.md).
