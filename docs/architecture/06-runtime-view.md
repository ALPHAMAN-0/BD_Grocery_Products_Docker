# 6. Runtime View

## Scenario 1: first start (full sync)

The indexer waits for both databases to be healthy (compose `depends_on`). Then it runs once.

```mermaid
sequenceDiagram
    participant U as "User"
    participant C as "docker compose"
    participant P as "postgres"
    participant O as "opensearch"
    participant I as "indexer"
    U->>C: "docker compose up -d"
    C->>P: "start and wait for healthy"
    C->>O: "start and wait for healthy"
    C->>I: "start after both are healthy"
    I->>I: "read the four CSV files"
    I->>P: "apply schema, upsert in one transaction"
    P-->>I: "all product rows with ids"
    I->>O: "create index if missing, bulk index"
    I->>O: "delete stale documents, move alias"
    I->>O: "count documents and compare with Postgres"
    I-->>C: "exit 0 (done)"
```

## Scenario 2: keyword search

```mermaid
sequenceDiagram
    participant U as "User"
    participant O as "opensearch"
    U->>O: "search alias products with a match query on name"
    O-->>U: "hits with store, name, price and image_url"
```

## Scenario 3: failure while indexing

If OpenSearch rejects documents, or the counts do not match, the indexer logs the error and exits with status 1. Postgres was already committed in an earlier step, so the two stores can differ until the next run.

```mermaid
sequenceDiagram
    participant I as "indexer"
    participant P as "postgres"
    participant O as "opensearch"
    I->>P: "sync products, commit"
    P-->>I: "committed"
    I->>O: "bulk index"
    O-->>I: "some documents failed"
    I->>I: "log up to five errors, raise"
    I-->>I: "exit 1"
```

The fix is to run `docker compose run --rm indexer` again once the cause is gone. The README gives the same steps.
