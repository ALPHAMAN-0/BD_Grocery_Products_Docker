# Docs as Code: how this documentation is maintained

This documentation is treated like code. It lives in this repository next to the code it describes, is written in Markdown with Mermaid diagrams, is versioned by git, and changes in the same commit (or pull request) as the code.

## Principles

1. **Same repository, same commit.** A code change that changes behaviour, structure, a setting or a decision updates the docs in the same commit (or pull request).
2. **Plain text only.** Markdown for text, Mermaid for diagrams. No Word files, and no images of diagrams that cannot be edited.
3. **Single source of truth.** Each fact lives in one place and is linked from elsewhere. Diagrams live in `03-c4-model/`, and arc42 links to them instead of copying them.
4. **Decisions are history.** An accepted ADR is never rewritten. A new decision supersedes it.
5. **Traceable requirements.** Every requirement has an ID in the RTM. The ID never changes and is never reused.
6. **Reviewed like code.** Docs changes get the same review as code changes.
7. **Truthful and current.** The docs describe the code as it is. Anything inferred is marked `(inferred)`. Outdated docs are a bug.
8. **No secrets.** The docs name environment variables, never their values.

## Where things live

| Folder | Pillar | Contents |
|--------|--------|----------|
| [02-arc42](../02-arc42/README.md) | arc42 | The full architecture, in 12 sections |
| [03-c4-model](../03-c4-model/README.md) | C4 model | System context, container, component, code and deployment diagrams |
| [04-adr](../04-adr/README.md) | ADR (MADR) | One file per architectural decision |
| [05-rtm](../05-rtm/README.md) | RTM | The requirements traceability matrix |

## When code changes, update the docs

| Change in the code | Update |
|--------------------|--------|
| New feature or user-visible behaviour | RTM: new row. arc42 §6 if it adds an important flow. |
| Feature removed | RTM: status `Removed` (keep the row). Remove it from arc42 and C4. |
| New or changed test | RTM: Verification column. |
| New framework, library, database or service (for example a new image in `docker-compose.yml`) | New ADR. arc42 §4. C4 Level 2. |
| New external system or API | C4 Level 1. arc42 §3. |
| New module, layer or major function in `indexer/indexer.py` | C4 Level 3. arc42 §5. |
| New entity, table or index field, or a change to the OpenSearch mapping | C4 Level 4, arc42 §8 (persistence and data model). |
| Changed key, identity or sync rule | New ADR. arc42 §8. RTM rows for FR-03 and FR-04. |
| Deployment, port, volume or environment variable change | arc42 §7. C4 deployment diagram. |
| Validation, error-handling or logging change | arc42 §8. RTM row for the requirement. |
| New risk or shortcut taken | arc42 §11. |
| New domain term | arc42 §12 glossary. |

## Workflow

1. Change the code and the affected docs (the table above) in the same commit (or pull request).
2. For an architectural decision, copy [`../04-adr/template.md`](../04-adr/template.md) to the next free number, set `status: proposed`, and include it in that commit (or pull request).
3. Before the push, check the links, the diagrams and the secrets (see [Automated checks](#automated-checks)). Set the ADR to `status: accepted` in the same commit when the decision is final.
4. Reviewers check the code and the docs with the checklist below.

## Writing an ADR

- Write one when a decision is hard to reverse, affects structure or quality, or someone will later ask "why did we do it this way?".
- File name: `NNNN-short-title-in-kebab-case.md`, next free number, never reused.
- Use the MADR template. Keep each record readable in about two minutes.
- Status flow: `proposed` → `accepted` (or `rejected`) → later `deprecated` or `superseded by ADR-NNNN`.
- Never edit the content of an accepted ADR. Write a new one and mark the old one as superseded.
- Add the new ADR to the [ADR index](../04-adr/README.md) and to [arc42 §9](../02-arc42/09-architecture-decisions.md).

## Updating the RTM

- New requirement: a new row with the next free `FR-` or `NFR-` number.
- Fill in Design (an arc42 or ADR link), Implementation (source paths) and Verification (test paths, or the plain words None (no automated test), without backticks).
- Status: `Implemented`, `Partial`, `Not implemented`, `Unverified` or `Removed`.
- Update the coverage summary and the gaps list.

## Diagrams

- Mermaid code blocks only, so diagrams render on GitHub and diff in review.
- Follow the C4 notation in [`../03-c4-model/README.md`](../03-c4-model/README.md): every box has a name, a type, a technology and a one-line responsibility, and every arrow has a label.
- Use the same names for the same things in every diagram and page. The list of names is in the C4 README.

## Style guide

- Plain English, short sentences, present tense.
- Relative links between docs files. Repository paths in backticks, for example `indexer/indexer.py`.
- Mark anything not confirmed by code or a document as `(inferred)`.
- No secrets, personal names, private emails or phone numbers. Use roles.
- If a section does not apply, write `Not applicable:` and the reason.

## Review checklist (for every commit or pull request)

- [ ] Docs affected by this change are updated (see the table above).
- [ ] A new decision has a new ADR, and no accepted ADR was rewritten.
- [ ] New or changed requirements are in the RTM, with code and test paths.
- [ ] Diagrams still match the code, and the names are consistent.
- [ ] All links work, and all paths in the RTM exist.
- [ ] No secrets or personal data.

## Automated checks

Not set up yet. The repository runs no docs checks. Optional tools that fit this setup:

| Check | Tool | Command |
|-------|------|---------|
| Markdown style | markdownlint-cli2 | `npx markdownlint-cli2 "docs/**/*.md"` |
| Broken links | lychee | `lychee docs/` |
| Diagram syntax | mermaid-cli | `npx -p @mermaid-js/mermaid-cli mmdc -i <file>.md -o <out>.md` |
| Leaked secrets | gitleaks | `gitleaks dir docs` |
