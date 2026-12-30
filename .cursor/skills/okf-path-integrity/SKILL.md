---
name: okf-path-integrity
description: >-
  Maintains dataplatform-assistant-okf structure and paths: topic-grouped
  folders, a single references/ folder for all Office extracts, index-driven
  navigation, citations on answers, and no invented filenames. Use when editing
  OKF docs/indexes, adding concepts, Retool agent tools/instructions, or fixing
  wrong .md paths.
---

# OKF path integrity and structure

Repo: `dataplatform-assistant-okf` (local checkout may be `dataplatform-assistant`).
OKF version: **0.3**.

## Hard rules

1. **Never invent paths.** Do not guess filenames like `access/okta-scim-and-changes.md`. Copy paths only from an `index.md` link target or from `git ls-files` / the filesystem.
2. **Indexes are source of truth for navigation.** Root `index.md` → topic / `references` `index.md` → concept `.md` files.
3. **One rename = three updates.** If you rename a file, update: filename, every markdown link to it, and frontmatter `title` only if the display name should change.
4. **Cite sources on every answer.** End replies with the file(s) used (see Answer format).
5. **No temporary audit scripts left in the repo.** Prefer inline one-off commands; delete any `_audit*.py` (or similar) before finishing.

## Repo structure (how this OKF was built)

### Organizing principle

Day-to-day concepts are grouped by **relevance / topic**.

- Related knowledge lives in the **same topic folder** (e.g. all Okta/SCIM/Freshservice access docs under `access/`).
- Spicy Mint slides were **split by topic** into concept files for how-to answers.
- **All** source Office extracts (28 files) live in **one** folder: `references/` — do not recreate `policies/` or `playbooks/`.
- Prefer one concept file per coherent subject; merge only when it is clearly the same procedure/standard.

### Topic folders (preferred for how-to)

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

### Source extracts (single folder)

| Folder | Keep together |
|--------|----------------|
| `references/` | Active Office extracts (standards, playbooks, refs, Spicy Mint decks) — listed in `references/index.md` |
| `source-documents/` | Original Office binaries — not for agent Q&A reads |

Root [`index.md`](../../../index.md) lists these folders. Each knowledge folder has its own `index.md`.

### What was removed on purpose (do not bring back)

- **No** separate `policies/` or `playbooks/` folders — everything source-shaped is under `references/` only.
- **No** `deprecated/` folder and **no** archived / draft-copy / do-not-use extracts (e.g. `(Archived) CP Data Domain Hierarchy`, draft handbook copy, `*_old_don_t_use`, release template draft).
- **No** `assets/` folder — image meaning is baked into concept Markdown.
- **No** committed Python / conversion tooling / `okf-office-to-bundle` skills in this repo.
- **No** agent Q&A against `source-documents/` binaries.
- **No** bulky generated frontmatter like `generated` / `sources` on concepts — keep navigation fields only.

### Concept file conventions

- Filename: kebab-case, descriptive, stable (`okta-scim-and-groups.md`, not vague names).
- Frontmatter: keep lean — typically `title` (and existing OKF fields already on the file).
- Link text in each folder `index.md` should match the concept `title`.
- New how-to concept → matching **topic** folder + that folder’s `index.md`.
- New/updated **source extract** → `references/` + `references/index.md` only if it is active (not archived / draft-copy / do-not-use).
- Do not re-add tagged obsolete sources; prefer the live topic or current extract instead.

### When adding or moving content

1. Ask: “Which topic folder would a platform engineer look in?” — place how-to there.
2. Original Office extract or Spicy Mint deck → `references/` only if active. Do not invent paths.
3. Update the relevant `index.md`.
4. Verify every new/changed link resolves to a real file.

## When answering from this knowledge base (Retool agent or local)

1. Read `index.md` (or the relevant topic / `references` index) first.
2. Spicy Mint release by number → `references/index.md` → matching `references/spicy-mint-N-…md`.
3. How-to / standards → prefer topic folders; use `references/` for original extracts or release overviews.
4. Call `readRepoFile` only with an **exact** repo-relative path from an index.
5. Never pass a full GitHub URL as `path`. Do not read binaries from `source-documents/`.
6. If a read returns null / not found: re-read the index — do not guess paths.
7. **Always cite** the file(s) used at the bottom of the answer.

## Answer format (citations required)

Every user-facing answer that used OKF files must end with:

```text
<answer body>

---
Sources:
- Referred from `<repo-relative-path>` (`<document title>`)
```

Rules:
- List **every** file you actually read and relied on (one bullet each).
- Use the exact path (e.g. `snowflake/key-pair-authentication-migration.md` or `references/spicy-mint-4-release-deck-839954.md`).
- Include the doc `title` from frontmatter when known.
- If nothing in the repo answered the question, say so and omit fake sources.

## When editing docs or indexes

Before finishing any OKF markdown change:

1. List real `.md` files (e.g. `git ls-files '*.md'`).
2. Extract every `](...*.md)` link from all `index.md` files (and any other edited docs).
3. Confirm each link resolves to an existing file relative to the linking file.
4. Confirm each concept file is linked from its folder `index.md` (unless intentionally unlisted).
5. Prefer index **link text** matching the file’s frontmatter `title`.
6. Confirm how-to files still sit with **related** concepts in the correct topic folder.

## Known correct example

| Wrong (do not use) | Correct |
|---|---|
| `access/okta-scim-and-changes.md` | `access/okta-scim-and-groups.md` |

## Retool agent instructions snippet

```text
Never invent file paths. Always read index.md (or the matching folder index) first, then call readRepoFile only with exact paths from those indexes.
- How-to / standards: prefer topic folders (access, snowflake, visualization, …).
- Original extracts or Spicy Mint release by number: references/index.md then the listed file (all 28 source extracts are under references/ only).

Always end every answer with citations of files you used:

---
Sources:
- Referred from `<path>` (`<title>`)
```
