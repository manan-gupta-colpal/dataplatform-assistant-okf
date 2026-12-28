---
name: okf-path-integrity
description: >-
  Maintains dataplatform-assistant-okf structure and paths: topic-grouped
  folders, index-driven navigation, no invented filenames, and the rules used
  when reshaping the bundle (related concepts kept together). Use when editing
  OKF docs/indexes, adding concepts, Retool agent tools/instructions for this
  repo, or fixing File not found / wrong .md paths.
---

# OKF path integrity and structure

Repo: `dataplatform-assistant-okf` (local checkout may be `dataplatform-assistant`).
OKF version: **0.3**.

## Hard rules

1. **Never invent paths.** Do not guess filenames like `access/okta-scim-and-changes.md`. Copy paths only from an `index.md` link target or from `git ls-files` / the filesystem.
2. **Indexes are source of truth for navigation.** Root `index.md` → topic `*/index.md` → concept `.md` files.
3. **One rename = three updates.** If you rename a file, update: filename, every markdown link to it, and frontmatter `title` only if the display name should change.
4. **No temporary audit scripts left in the repo.** Prefer inline one-off commands; delete any `_audit*.py` (or similar) before finishing.

## Repo structure (how this OKF was built)

### Organizing principle

Concepts are grouped by **relevance / topic**, not by source PowerPoint/Word file and not by old document-type dumps (`policies/`, `playbooks/`, `references/`).

- Related knowledge lives in the **same topic folder** (e.g. all Okta/SCIM/Freshservice access docs under `access/`).
- Slides from multi-topic decks (e.g. Spicy Mint) were **split by topic** into concept files — decks were not kept as whole documents.
- Prefer one concept file per coherent subject; merge only when it is clearly the same procedure/standard.

### Topic folders

| Folder | Keep together |
|--------|----------------|
| `access/` | Okta, SCIM, Freshservice access, roles, Sigma onboarding |
| `orchestration/` | Airflow standards, centralized Dockerfile deployments |
| `snowflake/` | Auth/key-pair, RAW standards, EDW selection, tagging/chargeback |
| `analytics-engineering/` | dbt handbook, SQL lint/format, env setup, upgrades, codeowners |
| `visualization/` | Sigma / Domo hosting, roles, support, analyst usage, workspace governance |
| `architecture/` | CP data architecture overviews, standards adoption lifecycle |
| `ingestion/` | HVR Freshservice requests and incident reporting |
| `standards/` | Naming dictionary, standards index, project evaluator rules |
| `labs/` | Lab provisioning and cloud prerequisites |
| `deprecated/` | Archived or superseded concepts only — do not use for new work |

Root [`index.md`](../../../index.md) lists these folders. Each folder has its own `index.md` listing that folder’s concept files.

### What was removed on purpose (do not bring back)

- **No** `policies/`, `playbooks/`, `references/` layout for agent-facing concepts.
- **No** `assets/` folder — image meaning is baked into concept Markdown (image descriptions in the prose), not binary media.
- **No** committed Python / conversion tooling / `okf-office-to-bundle` skills in this repo.
- **No** agent-facing listing of the private Office archive; provenance may use `office://…` filenames only.
- **No** bulky generated frontmatter like `generated` / `sources` on concepts — keep navigation fields only.

### Concept file conventions

- Filename: kebab-case, descriptive, stable (`okta-scim-and-groups.md`, not vague names).
- Frontmatter: keep lean — typically `title` (and existing OKF fields already on the file). Do not reintroduce heavy generated metadata.
- Link text in the topic `index.md` should match the concept `title`.
- New concept → put it in the **matching topic folder**, add a bullet to that folder’s `index.md`, and only add a new root topic if nothing fits (rare).
- Superseded content → move under `deprecated/`, link from `deprecated/index.md`, and remove or retarget links from the live topic index.

### When adding or moving content

1. Ask: “Which topic folder would a platform engineer look in?” — place it there with related files.
2. Do **not** recreate source-deck shaped files or dump folders.
3. Update the topic `index.md` (and root `index.md` only if adding a new topic).
4. Verify every new/changed link resolves to a real file (see below).

## When answering from this knowledge base (Retool agent or local)

1. Read `index.md` (or the relevant topic `index.md`) first.
2. Call `readRepoFile` (or open the file) only with an **exact** repo-relative path from that index (e.g. `access/okta-scim-and-groups.md`).
3. Never pass a full GitHub URL as `path`.
4. If a read returns null / not found: re-read the topic index and use a listed path — do not retry with a guessed variant.

## When editing docs or indexes

Before finishing any OKF markdown change:

1. List real `.md` files (e.g. `git ls-files '*.md'`).
2. Extract every `](...*.md)` link from all `index.md` files (and any other edited docs).
3. Confirm each link resolves to an existing file relative to the linking file.
4. Confirm each concept file is linked from its topic `index.md` (unless intentionally unlisted).
5. Prefer index **link text** matching the file’s frontmatter `title`.
6. Confirm the file still sits with **related** concepts in the correct topic folder.

## Known correct example

| Wrong (do not use) | Correct |
|---|---|
| `access/okta-scim-and-changes.md` | `access/okta-scim-and-groups.md` |

## Retool agent instructions snippet

If updating agent Instructions, include:

```text
Never invent file paths. Always read index.md (or the topic index) first, then call readRepoFile only with exact paths from those indexes (e.g. access/okta-scim-and-groups.md). Concepts are grouped by topic folders (access, snowflake, visualization, …), not by source Office decks.
```
