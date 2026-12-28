---
type: Reference
title: "Spicy Mint (1&2) Introduction Workshop"
description: "Knowledge extracted from Spicy Mint (1&2) Introduction Workshop.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-7e41df
    resource: "file://source-documents/Spicy Mint (1&2) Introduction Workshop.pptx"
    title: "Spicy Mint (1&2) Introduction Workshop.pptx"
---

This concept was extracted from the source Office document `Spicy Mint (1&2) Introduction Workshop.pptx` in `source-documents/`.[^src-7e41df]

# Content

## Slide 1

Introducing Spicy Mint

May 2025

## Slide 2

Feedback

## Slide 3

Agenda

Introductions, Motivations, Vision

Architecture Overview and Major Changes

Migration and Assessment

Platform Lifecycle

Key Architecture Goals

New TermsMajor Changes

V2 Snowflake Architecture

V2 dbt Architecture

New Features

Assessment Procedure

Migration Approach

Platform News

Q & A

FAQs

Feedback

## Slide 4

_Notes:_ Spicy mint release lays the foundation for new data architecture and this focuses on data warehousing , transformation and building of data products.
Challenges
1)Proper data governance , access to cross functional models permitted
2)We do not have a single source of truth per data set which is necessary to build trust and drive the usage.
3)Today our platform is built based on individual projects but we want it to be in perfect sync and feeding data off each other.
4) Performance improvements for ci/cd process

## Slide 5

Platforms Lifecycle

## Slide 6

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

## Slide 7

Key Goals

## Slide 8

Key Goals

Accelerate time to value

Maximize platform interoperability and advanced analytics

Reduce Costs

_Notes:_ Maximize platform interoperability and advanced analytics

## Slide 9

Developing a Trusted Data Mesh Architecture

Empower domain ownership and data governance

Single Source of Truth, Single domain owner for Datasets

Enhance data reliability and consistency.

Simplify authorization, roles, and access management.

Enhance security and reduce administrative overhead.

Accelerate Time to Value

## Slide 10

Drive Stronger Standardization across all levels of the platform

Streamline development and maintenance; ensure data quality.

Build Stronger Observability and Monitoring Capabilities

Operational efficiency through comprehensive insight

Reduce Costs

## Slide 11

Modernize storage layer with Iceberg

Maximize platform interoperability and advanced analytics.

Maximize interoperability and advanced analytics

## Slide 12

New Terms

## Slide 13

New Terms

| Data Product | Data Model |

| --- | --- |

| Produced from curated layer models Lives in the Consumption Layer Certified Certified Cross-Domain Access Only Public Models | Produced strictly by a single domain Lives in the Curated Layer Trusted Full Cross-Domain Access Public Models |

## Slide 14

New Terms

| Domains | Divisions |

| --- | --- |

| Customer Development (CDO) Digital Finance Global Information Technology (GIT) Global Technology & Design (GTeD) Human Resources (HR) Legal & Compliance Supply Chain | North America Latin America Europe, Middle East and Africa Division (EMEA) Asia Pacific (APAC) Hill’s Pet Nutrition Skin Health |

|  |  |

## Slide 15

Major Changes

## Slide 16

Platform Architecture Standards Lifecycle

V1 and V2 Platform Architecture

Iceberg Data Format

Okta SCIM Integration

One Shared GCP Project for Data Engineering

SAP Datasets owned by Domain

New Snowflake Database and RBAC Architecture

Major Changes

## Slide 17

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

## Slide 18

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

## Slide 19

Access and Authorization

Platform Access Comparison

Access will be provisioned by Okta

Eliminates the need for raising Github PRs for access

Okta groups map into Snowflake Account Roles for all user personas, domains and divisions

*** Domo Integrations is technically not SCIM, but is CP developed automation that works essentially the same way

*

*

*

## Slide 20

Splitting SAP Data from Source

*

SAP Tables and SAP Schemas

In V1, SAP Tables were deployed to DP managed databases, SAP_RAW & PSA_PROD.

From there any domain could integrate any table in its project.

In V2, all SAP tables that are sourced to the platform, will be landed with and owned by a particular domain.

Strict Many-to-one relationship.

## Slide 21

V2 Snowflake Architecture

Data Architecture Overview

Environments: Dev, Prod

New Database Structure

RAW & HUB -> RAW, CUR, CONS

Iceberg in the Hub Zone powered by dbt

Full Architecture for Domains

Reduced Infrastructure for Divisions

_Notes:_ Iceberg → What does that mean to me?

## Slide 22

V2 Snowflake Architecture

Data Mesh Architecture Detail

Only Domains have Raw and Curated database.

Raw Databases cannot be accessed across Domains or Divisions.

Curated Models can be ingested across domain but only into Consumption Layers

Consumption Models can be shared across Domains, once they are Certified.

Uncertified consumption models are only visible to their home domain.

## Slide 23

Schema Architecture Detail

Raw DB contains Schemas organized by source system.

Curated DB contains Base, Intermediate, Staging schemas, organized by source system.

Curated DB contains curated schemas, organized by subdomain. Also known as (Curated) Marts Schemas, or Subdomain Schemas.

Consumption DB contains its own Intermediate schemas

Consumption DB contains consumption schemas,  organized by use-case or data-product. Also known as (Consumption) Marts Schemas.

V2 Snowflake Architecture

## Slide 24

dbt Schema Architecture Detail (cont.)

Base, Intermediate and Staging Layers will be private: hidden from non-developer users.

Marts models will be public, subject to higher documentation and testing standards.

Consumption Marts Schemas are labelled as trusted and untrusted.

V2 Snowflake Architecture

## Slide 25

Snowflake RBAC

Snowflake Identity-Role  Architecture

Users will retain their User account and will be assigned Analyst, Developer or Admin roles for their domain.

Viewers can read all public (i.e. marts) datasets, but cannot see private datasets.

Developers can real public and private datasets in across all domains.

Developer Write Roles can write to sandbox databases in their domain.

Admins will have elevated access.

## Slide 26

Data Security Requirements

Snowflake Data Access Strategy

All Incoming Data will be classified to a data security level based on the nature and content of the data.

Majority of data classified as Public or Confidential with exceptions being raised through Data Security Requirement Form.

Snowflake Metadata RBAC Strategy in the forthcoming

Additional Process around this forthcoming from Data Excellence and Data Governance teams.

RAP and Masking Policy Creation will be subject to Data Security Requirement Approval

## Slide 27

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

## Slide 28

V2 Infrastructure Components

New Components

New V2 Compatible GitHub repos  for each domain and division.

New RAW SAP Schema for each domain

New Sandbox (SBX), Raw, Curated (CUR) and Consumption (CON) databases for each domain.

New Consumption and Sandbox Databases for each division.

New Airflow instances for each domain.

New Centralized GCP Ingestion Project for all domains.

Centralized GCP Iceberg Layer for all domains.

_Notes:_ New sandbox curated and consumption databases connected to a new dbt Cloud Project
A new, fully templated repo integrated with new architecture components
New Airflow dev/prod namespaces
New service accounts and Okta groups aligned to RBAC profiles in Snowflake

SAP RAW, what is done differently?

## Slide 29

What’s Next?

## Slide 30

New Platform Features

New in V1 - powered by dbt-common V1.5.X

dbt v1.8

Warehouse Autosizing

Shared Warehouse Infrastructure

Empty PR Runs, Partial Parsing

dbt evaluator project scheduled scans

cp-dbt-standards-package required

Centralized  dbt macros, packages.

New in V2 - powered by dbt-common V2.X.X

dbt v1.9

V2 Architecture Compatibility

Iceberg Support for CUR and CONS

dbt evaluator project required checks

documentation

project structure

modeling best practices

testing

performance

## Slide 31

Assessment and Migration Approach

To move to the new architecture a domain team must:

Undergo an approx. one month long assessment by the data platforms solutions architecture team

Findings and presented back to domain team who will remediate any concerns found in the assessment on a timeline of their choosing.

Remediations may include, but are not limited to:

dbt misconfigurations/anti-patterns

Under-optimized dbt models or airflow containers

Redundant airflow containers

Unutilized tables/views

Security risks

Other domains’ data

Support will be provided by the data platforms team as needed

_Notes:_ list out all models
migrate , optimize and then delete old models 
target schema /db
apply rap 
test viz connections

## Slide 32

V2 Architecture Next Steps

Initial Focus on Finance, followed by Masterdata with CDO, Supply Chain and others to follow by priority based on downstream dependencies

V2 Assessment, Migration and Remediation to continue:

Finance Assessment completed

MD Assessment being finalized

CDO and SC Assessments kicking off

Metadata Tag Powered Access Policies

Additional custom integrated PR checks for Standards Violations

More Documentation and Process Changes

Raw Layer Iceberg Support

## Slide 33

Spicy Mint Workshop Plan

Second Session Next Week (Tentatively set for June 4)

Spicy Mint Office Hours Sessions the following week

Session 1: Tuesday June 10, 11A EST (A1-W27)

Session 2: Wednesday June 11, 1P EST (A1-W27)

Session 3: Thursday June 12, 8A EST (Virtual)

Documentation Overview Session to follow

Spicy Mint Documentation Office Hours to follow

Platform Newsletter Relaunch

Subscribed to the Data Platform Colab Topic to Stay in the Know!

Quarterly Launch Posts

Critical and Ad Hoc Updates via CoLab

Platform Warehousing Team News

_Notes:_ Where do the documents live:

## Slide 34

Platform Warehousing Team News

What to Expect from the Platform Team

Deep Dive Sessions: Dedicated sessions to break down each architecture and standards.

Q&A in Office Hours: Direct opportunities to get your questions answered and talk about the platform changes.

Data Platforms Infrastructure and Migration Support

Continuous Iteration on Platform Architecture and Standards integrating user feedback.

What we need from you all

Read & Understand Standards

Read the documents, leave comments and feedback

Attend Office Hours

Attend any of next week sessions if you have questions or concerns.

Subscribe to Data Platforms Topic

Read newsletters and receive critical platform updates, changes and announcements.

_Notes:_ Where do the documents live:

## Slide 35

Feedback

## Slide 36

Thank you!

## Slide 37

Q & A

## Slide 38

Feedback

## Slide 39

FAQs

## Slide 40

New Components and Artifacts (detail)

_Notes:_ New sandbox curated and consumption databases connected to a new dbt Cloud Project
A new, fully templated repo integrated with new architecture components
New Airflow dev/prod namespaces
New service accounts and Okta groups aligned to RBAC profiles in Snowflake

SAP RAW, what is done differently?

## Slide 41

New Components and Artifacts (detail)

_Notes:_ New sandbox curated and consumption databases connected to a new dbt Cloud Project
A new, fully templated repo integrated with new architecture components
New Airflow dev/prod namespaces
New service accounts and Okta groups aligned to RBAC profiles in Snowflake

SAP RAW, what is done differently?

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-1-and-2-introduction-workshop__image39.png](../assets/spicy-mint-1-and-2-introduction-workshop__image39.png)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-3-release-deck__image24.png](../assets/spicy-mint-3-release-deck__image24.png)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)
- [spicy-mint-1-and-2-introduction-workshop__image38.png](../assets/spicy-mint-1-and-2-introduction-workshop__image38.png)
- [spicy-mint-1-and-2-introduction-workshop__image46.png](../assets/spicy-mint-1-and-2-introduction-workshop__image46.png)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-1-and-2-introduction-workshop__image29.png](../assets/spicy-mint-1-and-2-introduction-workshop__image29.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-1-and-2-introduction-workshop__image30.png](../assets/spicy-mint-1-and-2-introduction-workshop__image30.png)
- [spicy-mint-6-release-deck__image85.png](../assets/spicy-mint-6-release-deck__image85.png)
- [spicy-mint-1-and-2-introduction-workshop__image21.png](../assets/spicy-mint-1-and-2-introduction-workshop__image21.png)
- [spicy-mint-1-and-2-introduction-workshop__image40.png](../assets/spicy-mint-1-and-2-introduction-workshop__image40.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-1-and-2-introduction-workshop__image24.png](../assets/spicy-mint-1-and-2-introduction-workshop__image24.png)
- [spicy-mint-1-and-2-introduction-workshop__image37.png](../assets/spicy-mint-1-and-2-introduction-workshop__image37.png)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-1-and-2-introduction-workshop__image41.png](../assets/spicy-mint-1-and-2-introduction-workshop__image41.png)
- [spicy-mint-1-and-2-introduction-workshop__image26.png](../assets/spicy-mint-1-and-2-introduction-workshop__image26.png)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-1-and-2-introduction-workshop__image35.png](../assets/spicy-mint-1-and-2-introduction-workshop__image35.png)
- [spicy-mint-1-and-2-introduction-workshop__image33.png](../assets/spicy-mint-1-and-2-introduction-workshop__image33.png)
- [spicy-mint-1-and-2-introduction-workshop__image43.png](../assets/spicy-mint-1-and-2-introduction-workshop__image43.png)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-1-and-2-introduction-workshop__image34.png](../assets/spicy-mint-1-and-2-introduction-workshop__image34.png)
- [spicy-mint-1-and-2-introduction-workshop__image45.png](../assets/spicy-mint-1-and-2-introduction-workshop__image45.png)
- [spicy-mint-1-and-2-introduction-workshop__image23.jpg](../assets/spicy-mint-1-and-2-introduction-workshop__image23.jpg)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-1-and-2-introduction-workshop__image31.png](../assets/spicy-mint-1-and-2-introduction-workshop__image31.png)
- [spicy-mint-1-and-2-introduction-workshop__image27.png](../assets/spicy-mint-1-and-2-introduction-workshop__image27.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)
- [spicy-mint-1-and-2-introduction-workshop__image32.png](../assets/spicy-mint-1-and-2-introduction-workshop__image32.png)

# External links found in the source

- https://lucid.app/lucidspark/7344b9e2-0a7f-482a-a776-a2e8b4caa3ce/edit?beaconFlowId=7726C6962726FDFC&invitationId=inv_54a8a588-5fbe-4b26-90e4-607d38cec359&page=0_0#
- https://drive.google.com/drive/folders/1zAvZocmgQ0bZw4ZmifvGpPZJjHhmW3lv?usp=drive_link
- https://drive.google.com/drive/folders/1eThIE6Crsh6pJ_dr59yeBgllz6jnt5oY?usp=drive_link
- https://docs.google.com/document/d/1_f5ZsM47n1tuirCeNIu4Lhn_ts4zLTyIN1FHgLLTR0E/edit?tab=t.0
- https://drive.google.com/drive/folders/1BbckLM035-n5nY2fku-pvT8VBsiRoSNf
- https://calendar.google.com/calendar/event?action=TEMPLATE&tmeid=NW1yMDludnVpbmV0bHZjbTkzNmMwb28wNGogbW91cnRhbGxhaF9mYXllQGNvbHBhbC5jb20&tmsrc=mourtallah_faye%40colpal.com
- https://calendar.google.com/calendar/event?action=TEMPLATE&tmeid=N3U1Z2FvY2Q5cGQ4azZpN2tscW4xM3ZobGQgbW91cnRhbGxhaF9mYXllQGNvbHBhbC5jb20&tmsrc=mourtallah_faye%40colpal.com
- https://calendar.google.com/calendar/event?action=TEMPLATE&tmeid=NmM5cW1wNDNyY2dhOHAyOTdvcGpjdGZybDUgbW91cnRhbGxhaF9mYXllQGNvbHBhbC5jb20&tmsrc=mourtallah_faye%40colpal.com

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-1-and-2-introduction-workshop__image39.png

Side-by-side Snowflake {Environment} Account diagrams. Left "Data Architecture for Domains": three columns Raw (DB→Schemas→Tables), Curated (→Iceberg Tables), Consumption (→Iceberg Tables) with horizontal promote arrows. Right "Data Architecture for Divisions": consumption-only column (Consumption Database → Schemas → Iceberg Tables)—motion that divisions consume curated outputs without full raw/curated build.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image24.png

Marketing banner for Colgate-Palmolive "SPICY MINT DATA PLATFORM RELEASE" on a blue tech-themed background with city silhouettes. CP branding at top left; "SPICY MINT" in white and "DATA PLATFORM RELEASE" in yellow. Illustrations mirror the release theme: chili and mint leaves, coding laptop, database stack, circuit lines, upward arrow into a cloud.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

## spicy-mint-1-and-2-introduction-workshop__image38.png

Title "Domain Boundary: RBAC Model." Five layers with arrows: Persona (Service Agent, Analyst, Developer, Admin) → Snowflake users (Ingestion, Deployment, ELT Curated/Consumption, Snowflake User Account) → Account roles (FUNCTIONAL, VIEWER, DEVELOPER, ADMIN and deployment/ELT variants) → Database roles (INGEST, WRITE, ELT, VIEWER_READ, DEVELOPER_READ, DELETE*) → Privileges on Domain RAW/CUR/CON, All DBs public/private schemas, Domain SBX sandbox.

## spicy-mint-1-and-2-introduction-workshop__image46.png

Repository responsibility map with legend: DP Managed (pink), Domain Managed (blue), Division Managed (green). Pink: GCS Ingestion, DP Infrastructure (Snowflake, Terraform, GitHub), SAP mapping automation, GCS Iceberg buckets. Blue Domain repo analytics_fin: Airflow, Terraform deployment, dbt project (tool icons Airflow, Terraform, dbt, GitHub). Green Division repo analytics_na: dbt project only.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-1-and-2-introduction-workshop__image29.png

Left-to-right zones: External Data Zone → External Data Source (System of Record) cylinder; arrow to Snowflake Raw Zone Raw Database with Source System Schemas (gear icons); arrow to Snowflake Hub Zone with Curated Database (Base, Staging, Intermediate schemas with white gears; Marts with red gears) and Consumption Database (Intermediate white gears, Marts red gears). Linear ingest-to-consumption path.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-1-and-2-introduction-workshop__image30.png

Two pipeline comparisons V1 (top) vs V2 (bottom) from Source SAP through Raw Zone to Hub Zone. V1: SAP → SAP_RAW and PSA_PROD → branching into PROD_SC_RAW, ENV_FIN_RAW, ENV_CDO_RAW → PROD_SC_HUB, PROD_FIN_HUB, PROD_CDO_HUB. V2: SAP → SAP_RAW → SC_RAW.SAP, FIN_RAW.SAP, CDO_RAW.SAP → staggered hub layer SC_CON, FIN_CUR, CDO_CUR feeding SC_CUR, FIN_CON, CDO_CON with cross-links. Shows simplification and domain naming (SC/FIN/CDO).

## spicy-mint-6-release-deck__image85.png

Architecture comparison V1 vs V2 across analytical, warehousing, and storage layers. Both show cp dbt hub zone over cp snowflake; V1 storage is snowflake blackbox with simple dbt config materialized table; V2 storage is cp gcp iceberg with config adding table_format iceberg and external_volume domain_ext_vol. Same select from ref my_dbt_model in both code blocks. Illustrates move from proprietary storage to Iceberg on GCP with dbt config changes.

## spicy-mint-1-and-2-introduction-workshop__image21.png

Video placeholder graphic: black vintage film camera icon with play triangle. Centered gray caption "Spicy Mint Intro Session 1 Recording."

## spicy-mint-1-and-2-introduction-workshop__image40.png

Newsletter-style page sections: dbt Project Evaluator (terminal screenshot showing documentation/contract warnings) with text on CI/CD governance checks; CP Snowflake accounts guide link; red sidebar with getdbt/snowflake webinar links and announcements to upgrade Python ≥3.10 and snowflake-python-connector 3.15; bottom "Did you know? dbt Fusion" beta signup with abstract network logo.

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-1-and-2-introduction-workshop__image24.png

Standard black-and-white QR code on white background with three corner finder patterns and dense module grid; encoded URL or data is not human-readable in the image.

## spicy-mint-1-and-2-introduction-workshop__image37.png

Cross-domain data sharing rules across Domain A, Domain B, Division 1. Each has Raw, Curated, Consumption Snowflake DB icons. Red X on cross-domain Raw→Curated and Curated↔Curated between domains. Green checks allow Curated→Consumption across domains/division. Within Domain A, Consumption→Consumption labeled "Trusted Use Cases Only" with check—governed consumption sharing only.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-1-and-2-introduction-workshop__image41.png

June Data Warehousing Newsletter for CP. Hero "SPICY MINT DATA PLATFORM RELEASE" graphic (laptop, database, chili/mint). Article "Introducing CP's V2 Data Platform" covers dynamic warehousing, dbt Project Evaluator, Iceberg at curated/consumption layers; READ MORE and workshop recording links. Red sidebar Topics list; Quick Links for Snowflake Access and Analytics Engineering Glossary; Colgate data platforms footer logo.

## spicy-mint-1-and-2-introduction-workshop__image26.png

Collaborative retrospective board with five colored columns and sticky-note stacks. Headers: "I feel good about..." and "I can't wait to hear more..." (Keep these—processes that work), "I don't quite grasp..." and "I have concerns around..." (Problems—inefficiencies/issues last month), "I just want to say..." (Try these—solutions and changes). Lightbulb hint to drag stickies; Share/Add Bottom on blue column.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-1-and-2-introduction-workshop__image35.png

Data classification matrix with columns Highly-Restricted, Restricted, Confidential, Public. Rows include Sensitivity definitions (need-to-know, limited authorization, proprietary moderate, public info) and Risk to Company Operations/Reputation: Very High, High, Medium, None respectively.

## spicy-mint-1-and-2-introduction-workshop__image33.png

Title "Detailed Domain Data Architecture" (red). Top row arrows: Raw Database → Curated Database → Consumption Database. Below, schema lineage: Source System Schemas from Raw; horizontal chain Intermediate Model Schemas (Hidden) → Subdomain Schemas → Intermediate Model Schemas (Hidden); Curated connects to hidden/subdomain stages; Consumption connects to hidden layer and outputs Trusted Use Case Schemas and Additional Use Case Schemas.

## spicy-mint-1-and-2-introduction-workshop__image43.png

High-level repo map without detailed arrows. Pink DP areas: GCS Ingestion circle (GCS buckets SC, MD, FIN), Data Platform Infrastructure block (Snowflake DBs/Schemas/Stages/Roles, dbt Cloud, Starburst), SAP Secure View Mapping Automation, GCS Iceberg circle (buckets MD, SC, FIN). Blue Domain repo analytics_fin: Airflow, SF RAW, dbt project. Green Division repo analytics_na: dbt project only.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-1-and-2-introduction-workshop__image34.png

Document header "Data Security Requirement - Blinded Clinical Data Product," Template version 0.2. Fields: Requirement Name — Clinical Data Schema Security Requirements; Owners Latonya Kilpatrick and Harshad Joshi; GIT Owner Matt Rodman; Requirement Data Scope section begins below crop.

## spicy-mint-1-and-2-introduction-workshop__image45.png

Detailed data-platform data-flow diagram. DP repo deploys Snowflake/dbt Cloud/Starburst. SAP automation supplies per-domain mappings to analytics_fin; GCS Ingestion extracts to Airflow (raw_dag.py) loading RAW; Terraform (raw_table.tf) deploys RAW. Domain dbt reads RAW and deploys CUR/CONS; Division analytics_na dbt on SBX/CONS. Arrows show iceberg backends from Snowflake schemas to GCS Iceberg buckets (FIN, NA, SC, MD) and into VIZ LAYER.

## spicy-mint-1-and-2-introduction-workshop__image23.jpg

Decorative stock photograph only; no diagram or readable technical text. Snowy mountain range under bright sky with a winding road in the foreground.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-1-and-2-introduction-workshop__image31.png

Snowflake Prod (red) and Dev (pink) instances compared V1 vs V2. V1 tan DB icons: Prod lists PROD_SC_SBX, PROD_SC_RAW, PROD_SC_HUB; Dev lists DEV_SC_SBX, DEV_SC_RAW, DEV_SC_HUB. V2 blue icons use same names in both envs: SC_SBX, SC_RAW, SC_CUR, SC_CON. Horizontal rule labels V1 vs V2 Branch Protection Rules between tiers.

## spicy-mint-1-and-2-introduction-workshop__image27.png

Documentation taxonomy in a bordered group (arrow from left). Top row (red doc+gear icons): CP Data Architecture Overview, dbt Architecture Overview. Middle (blue stacked docs): Analytics Engineering Standard, Raw Layer Standard, Curated Layer Standard. Bottom (green spiral notebooks): Data Dictionary, Data Domain Hierarchy.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

## spicy-mint-1-and-2-introduction-workshop__image32.png

Partial flow diagram: source labeled "...gle Drive" (Google Drive) arrow into icon of stacked documents labeled "Data Platforms Standards Index," then arrow toward off-frame system at right—standards docs feeding an index pipeline.

[^src-7e41df]: Spicy Mint (1&2) Introduction Workshop.pptx
