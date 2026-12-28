---
type: Reference
title: "Certified Metadata and Codeowners"
description: "Certified metadata tags and domain codeowners notifications for dbt/consumption assets."
tags: [dbt, atlan, governance]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-cc8943
    resource: "office://Spicy Mint 5 Release Deck.pptx"
    title: "Spicy Mint 5 Release Deck.pptx"
---
This concept groups **related** knowledge about Certified Metadata and Codeowners. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-cc8943]

# Content

### From spicy-mint-5-release-deck-51035c

What’s New

Introduces a certified metadata tag for dbt models in the consumption layer to clearly mark trusted, high‑quality cross-domain data products.

Automates Snowflake access via a stored procedure that grants SELECT on certified models to domain roles.

Adds a mandatory PR check so any model tagged certified must be approved by repo Code Owners and Enterprise Data Delivery leads before merge, establishing a formal certification gate.

Benefits

Authortizes Data Products to other domains: Certified models become the clearly endorsed, vetted datasets for cross‑domain analytics, reducing confusion and duplicate modeling effort

Stronger governance: Domain Owner approvals, automated grants/revokes, and a quarterly audit create a repeatable governance framework around the most critical data assets

What this means for you

If you’re an analytics engineer: You can certify high‑value models to other domains  by applying the certified tag and following the PR review workflow with Domain Owners; once merged, access is handled automatically

If you’re a data consumer (BI/reporting): Use certified models as your default starting point for trusted cross domain data.

If you’re a Domain Owner or governance stakeholder: You now have a clear, enforceable approval step for critical models to keep the certified tier reliable

Read the Certified Model Tagging Usage Guide to get the full details on administering the tag and model certification.

Build : Certified Models Tagging

Data Platforms

_Notes:_ Certified Data Models – Summary for DPB-1576
What’s New
Introduces a certified metadata tag for dbt models in the consumption layer to clearly mark trusted, high‑quality data assets
Automates Snowflake access via a stored procedure that grants SELECT on certified models to a CERTIFIED_READ role, reducing manual access management and ad hoc requests
Adds a mandatory PR check so any model tagged certified must be approved by designated Domain Owners before merge, establishing a formal certification gate
Delivers a Usage Guide and communication plan so analytics engineers and data consumers know how to certify models, request access, and use the new tier confidently
Benefits
Trusted source of truth: Certified models become the clearly endorsed, vetted datasets for cross‑domain analytics, reducing confusion and duplicate modeling effort
Simplified access: Analysts and BI users can rely on role‑based access (CERTIFIED_READ) to consume certified models without repeated one‑off access requests
Stronger governance: Domain Owner approvals, automated grants/revokes, and a quarterly audit create a repeatable governance framework around the most critical data assets
What this means for you
If you’re an analytics engineer: You can certify high‑value models by applying the certified tag and following the PR review workflow with Domain Owners; once merged, access is handled automatically
If you’re a data consumer (BI/reporting): Use certified models as your default starting point for trusted data—access will be easier and more standardized through the CERTIFIED_READ role
If you’re a Domain Owner or governance stakeholder: You now have a clear, enforceable approval step for critical models and a documented process (plus periodic audits) to keep the certified tier reliable over tim

---

### From spicy-mint-5-release-deck-51035c

What’s New

When a public model (i.e. in the marts layer of a Curated or Consumption databases) is modified, your Pull Request will now show the impacted downstream models in other domains.

An email is sent out to the codeowners of both downstream and upstream models.

Benefits

This helps with the impact analysis as it provides a more complete picture of your changes and how they affect downstream data objects  in other domains.

This helps you anticipate and address potential issues before they cause problems and reduces the time spent remediating integration failures.

By accurately identifying and alerting the analytics engineers about schema or transformation changes, we can proactively prevent breakages and significantly reduce unexpected downtime due to cross-domain dependencies.

What this means for you

Each domain is provisioned a codeowners github team (e.g. analytics-{dmn}-codeowners) for their repo  which will receive these email  notifications in case of upstream changes.

You can refer to the Usage Guide for more information.

Build : Lineage Impact Integration

[^src-cc8943]: Spicy Mint 5 Release Deck.pptx
