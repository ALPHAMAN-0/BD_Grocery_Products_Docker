---
status: accepted
date: 2026-12-05
decision-makers: project maintainers
---

# Use Markdown Architectural Decision Records

## Context and Problem Statement

The stack has several choices that shape it: two databases, a one-shot indexer, a full sync and a fixed search mapping. The reasons for them are only partly written down, in short code comments. A new contributor cannot see why a choice was made or what was rejected, and a change could undo a choice without anyone noticing. How should decisions be recorded so they stay next to the code and are easy to review?

## Considered Options

* MADR (Markdown Architectural Decision Records) in `docs/04-adr/`
* Nygard-style ADRs
* A wiki page outside the repository
* No records, only README notes

## Decision Outcome

Chosen option: "MADR in `docs/04-adr/`", because it is plain Markdown that lives in the repository, is reviewed together with the code, and has a known structure that records the options and trade-offs, not only the result.

### Consequences

* Good, because every significant decision has a dated, reviewable record.
* Good, because new contributors can read why the design is the way it is.
* Bad, because each significant change needs a short extra document.

### Confirmation

A change to the architecture comes with a new ADR in the same commit (or pull request) as the code change. The [ADR index](README.md) lists every record.

### Pros and Cons of the Options

#### MADR in `docs/04-adr/`

* Good, because it is plain Markdown and renders on GitHub.
* Good, because the MADR sections force the options and the trade-offs to be written down.
* Bad, because it needs a little discipline: a record is only useful if it is written with the code change.

#### Nygard-style ADRs

* Good, because it is short: context, decision and consequences.
* Bad, because it has no place for the options that were considered (inferred).

#### A wiki page outside the repository

* Good, because it is easy to edit.
* Bad, because it drifts from the code and is not reviewed with code changes (inferred).

#### No records, only README notes

* Good, because nothing extra to maintain.
* Bad, because the README describes how to use the stack, not why it is built this way (inferred).

## More Information

This record replaces the 2026-12-05 Nygard-format record `0001-record-architecture-decisions.md`. It was rewritten in MADR format on 2026-12-06. The date is the earliest git evidence for the decision: the commit that added the decision records, `60fcd21`, dated 2026-12-05.

Decisions made before this record were backfilled from the code on 2026-12-05 (see [ADR-0002](0002-postgres-source-of-truth-opensearch-index.md) to [ADR-0007](0007-identify-products-by-natural-key.md)). See the [ADR index](README.md). MADR: https://adr.github.io/madr/
