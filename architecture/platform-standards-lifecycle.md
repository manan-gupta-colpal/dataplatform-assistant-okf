---
type: Reference
title: "Data Standards Adoption Lifecycle"
description: "How data standards are introduced, adopted, and maintained over time."
tags: [standards, lifecycle, architecture]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-60416c
    resource: "office://Spicy Mint (1&2) Introduction Workshop.pptx"
    title: "Spicy Mint (1&2) Introduction Workshop.pptx"
  - id: src-7c07cc
    resource: "office://Spicy Mint 3 Release Deck.pptx"
    title: "Spicy Mint 3 Release Deck.pptx"
  - id: src-c8e5c4
    resource: "office://Spicy Mint 4 Release Deck.pptx"
    title: "Spicy Mint 4 Release Deck.pptx"
  - id: src-cc8943
    resource: "office://Spicy Mint 5 Release Deck.pptx"
    title: "Spicy Mint 5 Release Deck.pptx"
  - id: src-709ea6
    resource: "office://Spicy Mint Release Template.pptx"
    title: "Spicy Mint Release Template.pptx"
---
This concept groups **related** knowledge about Data Standards Adoption Lifecycle. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-60416c]

# Content

### From spicy-mint-1-and-2-introduction-workshop-7e41df

Platform Standards Lifecycle

Standard Version is Published

Standard goes into effect for new dev/changes

Standard must be applied retroactively to all objects

1 month

Approx 6 months

Quarterly

Security and other critical standard updates

2-4 weeks

Solution Architecture audits selected areas

_Notes:_ This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

New Platform Architecture Standards

New with Spicy Mint*

Note : Both Video Sessions cover the same information

Click me!

_Notes:_ https://docs.google.com/spreadsheets/d/1wu98XiBFOSkiZAJwnDCom7-HdcQmvlEsshs1v6PK0fE/edit?gid=0#gid=0 This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

Updating Code for Iceberg

Iceberg on dbt-Snowflake

Iceberg files will be managed by Data Platforms teams in a secured dp-managed gcp project.

Powered by dbt.

Powered by Snowflake Managed Iceberg Catalog.

Seamless, simple code changes for developers.

Launch format for V2 Architecture repos.

Internal tests demonstrate that performance is virtually identical to Snowflake native.

_Notes:_ https://docs.google.com/spreadsheets/d/1wu98XiBFOSkiZAJwnDCom7-HdcQmvlEsshs1v6PK0fE/edit?gid=0#gid=0 This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

V1 and V2 Platform Architecture

Platform Architecture Comparison

V1 and V2 Architecture Components will be collocated in our existing Snowflake Dev and Prod Instances.

V1 and V2 Architecture will be governed differently and have its own set of required checks and PR workflows.

V1 Infrastructure will be phased out as dbt projects and data pipelines are rebuilt/moved from V1 to V2 with V1 architecture eventually being fully decommissioned.

_Notes:_ https://docs.google.com/spreadsheets/d/1wu98XiBFOSkiZAJwnDCom7-HdcQmvlEsshs1v6PK0fE/edit?gid=0#gid=0 This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-3-release-deck-3879e9

Platform Standards Lifecycle

Standard Version is Published

Standard goes into effect for new dev/changes

Standard must be applied retroactively to all objects

1 month

Approx 6 months

Quarterly

Security and other critical standard updates

2-4 weeks

Solution Architecture audits selected areas

_Notes:_ This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-3-release-deck-3879e9

Standards and Documentation

Click to go!

Summary

We are publishing new documents and as well newer version of several Q2 Releases that have been revised for brevity, readability and clarity.

Details

Q2’s Analytics Engineering Standards and Best Practices has been replaced by the Analytics Engineering  Handbook (Revised)

Q2’s Raw Layer Standards has been replaced by a revised version: Raw layer Standard (Revised)

Q2’s Snowflake Architecture Overview has been replaced with a revised version : Snowflake Architecture Overview (Revised)

Consumption Layer standards and best practices have been outlined in the Revise AE Handbook.

dbt Setup Guide

Guidelines of Platform Access and Roles have been spun out to its own document : Data Platform Access and Roles

Two Guidance Memos have been published: one on the use of the no_cicd tag, and another on older versions of Snowflake Drivers reaching end of support.

Forward Action

Read to the guidance memos, apply necessary changes.

Review revised standards documents, provide feedback as comments.

New with Spicy Mint*

Snowflake Architecture Overview (Revised)

Data Platform Access and Roles

Memo: Snowflake drivers end of support

Analytics Engineering  Handbook (Revised)

Raw layer Standard (Revised)

Memo : No_cicd

Data Platform Document Index

_Notes:_ Snowflake drivers doc to be made  This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-4-release-deck-839954

Platform Standards Lifecycle

Standard Version is Published

Standard goes into effect for new dev/changes

Standard must be applied retroactively to all objects

1 month

Approx 6 months

Quarterly

Security and other critical standard updates

2-4 weeks

Solution Architecture audits selected areas

_Notes:_ This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-5-release-deck-51035c

Platform Standards Lifecycle

Standard Version is Published

Standard goes into effect for new dev/changes

Standard must be applied retroactively to all objects

1 month

Approx 6 months

Quarterly

Security and other critical standard updates

2-4 weeks

Solution Architecture audits selected areas

_Notes:_ This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

---

### From spicy-mint-release-template-60ef8e

Platform Standards Lifecycle

Standard Version is Published

Standard goes into effect for new dev/changes

Standard must be applied retroactively to all objects

1 month

Approx 6 months

Quarterly

Security and other critical standard updates

2-4 weeks

Solution Architecture audits selected areas

_Notes:_ This slide outlines how our data standards will be introduced, adopted, and maintained over time. Understanding this lifecycle is key to ensuring consistent quality and governance across all data assets.

The lifecycle begins when a Standard Version is Published. This signifies that a new or updated data standard has been formally approved and released by the platform team.Following publication, the standard immediately goes into effect for all new development and changes. 

We allow approximately one month for teams to incorporate these new standards their development environments.

This ensures that all new work aligns with our latest best practices from the outset. This applies to all Spicy Mint+ deployments going forward."After that initial grace period, the standard must be applied retroactively to all existing objects. We are providing approximately six months for this retrofitting and refactoring. This period is critical for bringing our entire data estate into compliance with the new standards, ensuring consistency and quality across all existing data products and models.We understand that retrofitting can be a significant effort, and the data platforms team will provide support and guidance during this period, which we'll discuss further in the migration section.

In addition to major standard releases, we will also have quarterly updates for security and other critical standards. 
These are typically smaller, more urgent updates that will need to be applied within a shorter time-frame, usually 2 to 4 weeks, due to their critical nature.
Finally, to ensure adherence and identify areas for continuous improvement, 
our Solution Architecture team will conduct regular audits of selected areas across the platform. 
This proactive auditing helps us maintain high standards and catch any deviations early.
This structured lifecycle ensures that our data platform evolves with robust, consistent standards, leading to a more reliable, secure, and valuable data ecosystem for everyone at Colgate-Palmolive. It's a continuous process of improvement and governance."

[^src-60416c]: Spicy Mint (1&2) Introduction Workshop.pptx
[^src-7c07cc]: Spicy Mint 3 Release Deck.pptx
[^src-c8e5c4]: Spicy Mint 4 Release Deck.pptx
[^src-cc8943]: Spicy Mint 5 Release Deck.pptx
[^src-709ea6]: Spicy Mint Release Template.pptx
