# 1. Introduction and Goals

The stack gives one local place to search grocery and pharmacy products sold in Bangladesh. It covers Chaldal, Shwapno, Prince Bazar and Arogga, with 42,191 products in total (README). Each product has a name, a price and a link to its picture. The stack runs on the user's own machine, and it serves a snapshot of the data, not a live feed.

## Requirements overview

The full list of requirements, with their IDs, is in the [RTM](../05-rtm/README.md). The key features are:

- Loads the four store CSV files into Postgres, which is the source of truth.
- Indexes every product into OpenSearch for full-text search, autocomplete, filters and sorting.
- Searches product names in English and in Bangla script.
- Runs a full sync on every start, so the stored data matches the CSV files.
- Links to product pictures on GitHub. The pictures are not stored in the stack.
- Counts products per store.

## Quality goals

| Priority | Quality goal (ISO 25010) | Motivation | Requirement |
|----------|--------------------------|------------|-------------|
| 1 | Usability | One command brings up the full stack. The README is written for a user who only has Docker | NFR-07 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 2 | Reliability | Running the indexer again changes nothing when the data has not changed (README). Services that start slowly are waited for | NFR-02, NFR-04 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 3 | Functional suitability | Postgres and OpenSearch must hold the same number of products, or the run fails (inferred from the code) | NFR-08 ([RTM](../05-rtm/README.md#non-functional-requirements)) |
| 4 | Security | Both services listen on the loopback address only. The stack is not meant for a network (inferred from the compose file) | NFR-01 ([RTM](../05-rtm/README.md#non-functional-requirements)) |

## Stakeholders

| Role | Expectation |
|------|-------------|
| Maintainer | Keeps the compose file, the indexer and the published image working, and keeps the docs current |
| Local user | Starts the stack on their own machine and searches the products, or runs SQL on them for research |
| Data repository maintainers (external) | Provide the CSV files and picture files, and set the terms of use. This repository reads them |
| Store websites (external) | Origin of the product names and prices. The stack does not contact them at runtime |

**Evidence:** `README.md`, `docker-compose.yml`, `indexer/indexer.py`, `opensearch/products_v1.json`, `docs/05-rtm/README.md`
