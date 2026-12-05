# 1. Introduction and Goals

## Purpose

The stack gives one search place for grocery and pharmacy products sold in Bangladesh. It covers Chaldal, Shwapno, Prince Bazar and Arogga. The README states 42,191 products in total. Each product has a name, a price and a link to its picture. The stack runs on the user's own machine.

## Key features

- Loads the four store CSV files into Postgres, which is the source of truth.
- Indexes every product into OpenSearch for full-text search, autocomplete, filters and sorting.
- Runs a full sync on every start, so the data matches the CSV files.
- Links to product pictures on GitHub. The pictures are not stored in the stack.

## Top quality goals

1. **Easy local start**: one command brings up the full stack.
2. **Safe re-runs**: running the indexer again changes nothing when the data has not changed.
3. **Consistent data**: Postgres and OpenSearch hold the same number of products, or the run fails.
4. **Local only**: both services listen on the loopback address only.

## Stakeholders

| Role | Interest |
|---|---|
| Repository owner | Keeps the images, the compose file and the indexer working |
| Local user or researcher | Runs the stack and searches the data |
| BD_Products_CSV maintainers | Provide the CSV files and pictures, and set the terms of use |
| Store websites | Origin of product names and prices. This repo does not contact them at runtime |
