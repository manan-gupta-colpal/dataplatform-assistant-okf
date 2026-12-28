---
type: Playbook
title: "dbt Version Upgrade Framework"
description: "Twice-yearly dbt Core upgrade cycle: beta, rollout, deprecation."
tags: [dbt, upgrade, analytics-engineering]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-a66ff5
    resource: "office://Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---
This concept groups **related** knowledge about dbt Version Upgrade Framework. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-a66ff5]

# Content

### From spicy-mint-6-release-deck-77101f

Build : dbt Version Upgrade Framework

What’s New

This new framework is designed to facilitate more frequent dbt version upgrades by managing and rolling out dbt-core images centrally with planned beta testing, rollout and and deprecation periods.

The version upgrades will happen twice a year establishing a formal, repeatable process that is critical for stability and smooth transitions. Version upgrades consiste of the deprecation of stale versions from the artifact registry, an upgrade of the previous beta version to stable, and the testing period for the latest beta version.

Benefits

dbt-core versions remain fresh, in-support and consistent: You catch edge cases and bugs in a controlled environment with a small radius, rather than discovering them after a global rollout that breaks everyone at once.

Operational Predictability - Domain teams can work dbt upgrades into their sprint/GRID planning more effectively now that they will know exactly when a new version is coming, how long it will be in beta, and when they are required to upgrade.

What this means for you

As of this release we consider dbt 1.12 in internal beta, dbt 1.11 to be stable, and dbt 1.10 or lower to be legacy.

dbt version =< 1.10 will be removed from Artifact Registry after approximately six (6) months. Thereafter we will maintain three versions dbt-core major versions, mapped to legacy, stable and beta,

Follow our implementation guide for enrolling your repo into the centralized dbt dockerfile framework and upgrading to a supported dbt core version.

Key Contributors:  Othniel Alexander, Tanvi Bhagwat, Dinesh Rupchandani

[^src-a66ff5]: Spicy Mint 6 Release Deck.pptx
