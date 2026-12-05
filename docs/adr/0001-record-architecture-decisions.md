# ADR-0001: Record architecture decisions

**Date**: 2026-12-05
**Status**: accepted
**Deciders**: repository maintainers
**Backfilled**: yes, reconstructed from the code on 2026-12-05. The original decision date is unknown; the date above is the date this record was written.

## Context
The stack has several choices that shape it: two databases, a one-shot indexer, a full sync and a fixed search mapping. The reasons for them are not written down in the code, apart from short comments. A new contributor cannot see why a choice was made, or what was rejected. Changes could undo a choice without anyone noticing.

## Decision
We record each architecture decision as a short Markdown ADR in `docs/adr/`, using the Nygard format from adr.github.io. We number them in order and keep accepted records unchanged.

## Alternatives Considered
### Alternative 1: Wiki or external document
- **Pros**: Easy to edit, outside the code.
- **Cons**: Drifts from the code, and is not reviewed with code changes.
- **Why not**: (inferred) The repo keeps its docs next to the code, as the README does.

### Alternative 2: No records, only README notes
- **Pros**: Nothing extra to maintain.
- **Cons**: The README describes how to use the stack, not why it is built this way.
- **Why not**: (inferred) The reasons for the design would be lost.

## Consequences
### Positive
- Decisions are visible in review, next to code changes.
- New contributors can see why choices were made.

### Negative
- Each significant change needs a short extra document.

### Risks
- ADRs can go out of date if no one adds one for a new decision. The rules in [docs/README.md](../README.md) ask for one.
