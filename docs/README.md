# Documentation: BD Grocery Products Docker Search Stack

This folder describes how the stack is built, why it is built that way, and which requirements it covers. It was reconstructed from the code on 2026-12-05. The main project guide is [../README.md](../README.md).

## What is in this folder

| Folder or file | Holds |
|---|---|
| [architecture/README.md](architecture/README.md) | Architecture overview in the arc42 format (12 sections) |
| [adr/README.md](adr/README.md) | Architecture Decision Records: why key choices were made |
| [adr/template.md](adr/template.md) | Blank template for a new ADR |
| [requirements/traceability-matrix.md](requirements/traceability-matrix.md) | Requirements mapped to design, code and tests |

## Docs as code

These rules apply to every change in this repository:

- Docs live in the repository next to the code. They are Markdown files with Mermaid diagrams, which GitHub renders.
- A change to the code and the docs that describe it go in the same pull request.
- A new architectural decision gets a new ADR. Never rewrite an accepted ADR. Supersede it with a new one and mark the old one as superseded.
- Every new requirement gets a row in the traceability matrix.
- Diagrams are Mermaid code blocks, so they can be reviewed as text.
