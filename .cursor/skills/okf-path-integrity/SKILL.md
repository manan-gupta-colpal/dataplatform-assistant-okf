---
name: okf-path-integrity
description: >-
  Keeps dataplatform-assistant-okf markdown paths honest: never invent file
  paths, always resolve links from index.md files against real files, and fix
  index/filename/title mismatches. Use when editing OKF docs, indexes, Retool
  agent tools/instructions for reading this repo, or when a tool/agent gets
  File not found / wrong .md path (e.g. guessed okta-scim-and-changes.md).
---

# OKF path integrity

Repo: `dataplatform-assistant-okf` (local checkout may be `dataplatform-assistant`).

## Hard rules

1. **Never invent paths.** Do not guess filenames like `access/okta-scim-and-changes.md`. Copy paths only from an `index.md` link target or from `git ls-files` / the filesystem.
2. **Indexes are source of truth for navigation.** Root `index.md` → topic `*/index.md` → concept `.md` files.
3. **One rename = three updates.** If you rename a file, update: filename, every markdown link to it, and frontmatter `title` only if the display name should change.
4. **No temporary audit scripts left in the repo.** Prefer inline one-off commands; delete any `_audit*.py` (or similar) before finishing.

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

## Known correct example

| Wrong (do not use) | Correct |
|---|---|
| `access/okta-scim-and-changes.md` | `access/okta-scim-and-groups.md` |

## Retool agent instructions snippet

If updating agent Instructions, include:

```text
Never invent file paths. Always read index.md (or the topic index) first, then call readRepoFile only with exact paths from those indexes (e.g. access/okta-scim-and-groups.md).
```
