# 10. Quality Requirements

The quality tree shows the ISO 25010 characteristics that the stack is built for, and the scenarios that test them. The requirement IDs point to the [RTM non-functional section](../05-rtm/README.md#non-functional-requirements).

## Quality tree

```mermaid
flowchart LR
    q["Quality"]
    q --> a["Reliability"]
    q --> b["Functional suitability"]
    q --> c["Security"]
    q --> d["Usability"]
    q --> e["Performance efficiency"]
    a --> a1["Safe re-runs (QS-01)"]
    a --> a2["Wait for services (QS-03)"]
    b --> b1["Counts match (QS-02)"]
    c --> c1["Loopback only (QS-04)"]
    d --> d1["One-command start (QS-06)"]
    e --> e1["Sync in seconds (QS-05)"]
```

## Quality scenarios

Each scenario is written as source, stimulus and response. The measure is one that the repository states (a README claim, a configuration value or a line of code). None of them is covered by an automated test.

| ID | Quality | Scenario | Measure | Related requirement |
|----|---------|----------|---------|---------------------|
| QS-01 | Reliability | The Local user runs the Indexer a second time, with no change in the CSV files | The run reports `0 added, 0 updated, 0 removed` (README). No test | NFR-02 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-02 | Functional suitability | The OpenSearch count differs from the Postgres count after a run | The run fails with exit status 1 (`sync_opensearch`) | NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-03 | Reliability | Postgres or OpenSearch starts slowly | The Indexer retries for up to `WAIT_SECONDS` (default 180), every 3 seconds (`wait_for`) | NFR-04 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-04 | Security | The stack runs on a laptop that is on a shared network | Published ports are bound to `127.0.0.1` (`docker-compose.yml`) | NFR-01 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-05 | Performance efficiency | A full sync of 42,191 products | About 6 seconds, the author's run (README). No test | NFR-03 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| QS-06 | Usability | A new user starts the stack | One command, `docker compose up -d` (`README.md`, `docker-compose.yml`) | NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)) |

**Evidence:** `README.md`, `docker-compose.yml`, `indexer/indexer.py` (`wait_for`, `sync_opensearch`), `docs/05-rtm/README.md`
