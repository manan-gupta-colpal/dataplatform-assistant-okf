---
type: Reference
title: "CP Data Architecture Overview"
description: "Knowledge extracted from CP Data Architecture Overview.pptx."
tags: [reference]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-195d37
    resource: "file://source-documents/CP Data Architecture Overview.pptx"
    title: "CP Data Architecture Overview.pptx"
---

This concept was extracted from the source Office document `CP Data Architecture Overview.pptx` in `source-documents/`.[^src-195d37]

# Content

## Slide 1

Colgate Data Transformation

New Data Architecture Overview

December 2024

## Slide 2

Current State Architecture

## Slide 3

Stage, Curated, and Consumption models bloat schemas stored in domain hub databases.

Inconsistent definition of what groups should be provisioned infrastructure and how it should be used:

Domain – Finance, Supply Chain

Division – Hill’s, Latin America

Subsidiary – India

Initiative – RGM, Athena

Source – SAP, Atlas

Security and access control model is not consistently implemented or utilized.

Standards for stage, curated, and consumption layers are not clearly defined.

Operating model for cross-domain and divisional analytics is not defined or supported by the architecture.

Current Challenges

## Slide 4

Define data ownership to ensure single source of truth and governed data ingestion.

Establish a set of foundation data models in the curated layer, which can be used as building blocks for consumption use cases.

Enable a proper data governance model supported by the architecture and data domain hierarchy and ownership structure.

Improve user experience with simplified data(base) management, CI/CD processes, and better performance.

Create operating model and supporting architecture that enables cross-domain and divisional analytics while governing domain-driven data models and downstream consumption use cases.

Improve security and access control based on Colgate cybersecurity, risk management, regulatory, and governance requirements.

Remove technical debt and modernize back-end architecture in order to prepare Colgate for future emerging technologies.

Reduce friction with platform onboarding and remove barriers to trusted analytics use cases.

Goals

## Slide 5

Future State Architecture

Data Architecture for Domains:

Data Architecture for Divisions:

## Slide 6

Domains and Divisions

| Domains | Divisions |

| --- | --- |

| Customer Development (CDO) Digital Finance Global Information Technology (GIT) Global Technology & Design (GTeD) Human Resources (HR) Legal & Compliance Supply Chain | Global North America Latin America Europe Africa Eurasia Division (AED) Asia Pacific (APAC) Hill’s Pet Nutrition Skin Health |

## Slide 7

Domain:

The hub database will be split into separate curated and consumption databases.

There will be no staging layer.

Intermediate dbt models will be leveraged instead of the staging layer and stored in schemas hidden from non-developers.

Each domain will develop and publish a comprehensive data model in its curated database. Data models will align to sub-domains and are automatically certified based on domain ownership model.

Single-domain and cross-functional use cases will be built in a domain’s consumption database. Trusted use cases will be stored in schemas identified as such. Other use cases will be stored in additional schemas that do not denote any level of trust or certification.

Divisional:

Divisions will be provisioned consumption databases in order to build use cases based on data modelled by domains.

Hill’s, Skin Health, North America, Latin America, Africa Eurasia Division (AED), Asia Pacific (APAC), Europe, and Global

Divisions will not be permitted to ingest data.

Key Changes

## Slide 8

Detailed Domain Data Architecture

Raw

Database

Curated Database

Consumption Database

Source System Schemas

Intermediate Model Schemas (Hidden)

Subdomain Schemas

Trusted Use Case Schemas

Additional Use Case Schemas

Intermediate Model Schemas (Hidden)

## Slide 9

Cross-Functional Analytics Model

Raw

Curated

Consumption

Raw

Curated

Consumption

Consumption

Domain A

Domain B

Division 1

Trusted Use Cases Only

## Slide 10

Curated Domain-Driven Models as a Foundation

## Slide 11

Inventory legacy and new dbt models

Determine migration plan (migrate, refactor, decommission)

Identify target schema and database

Build required intermediate models to replace stage layer(s)

Refactor the dbt models, if applicable

Re-configure dbt models to re-deploy in new databases and the appropriate schemas

Apply required row-access policies, if applicable

Test access and reconfigure Sigma/Domo connections if needed

Domain Migration: Process and Guidelines

## Slide 12

What is Iceberg? How will it impact me?

What is it?

Colgate is moving towards a lakehouse style architecture in which file-based storage back-ends can be read and processed by relational databases/data warehouses like Snowflake.

Iceberg is an open table format for large scale analytics and represents how data will be stored.

Instead of Colgate’s data being stored in the Snowflake back-end, it will be stored in the Iceberg format in Colgate’s GCP environment.

This transition will ultimately help improve interoperability with different analytics platforms.

How will it impact me?

If and when your domain moves to Iceberg, you will need to update the configuration of your dbt models.

All you will need to do is update your domain’s dbt project dependencies, change the materialization type of your model to “iceberg_table”, and provide the catalog type (currently Snowflake), and external volume/GCS location.

Optionally, you can specify a unique key for incremental models and a clustering key to help improve performance.

A user guide is available to help with the transition.

## Slide 13

Domain Owner:

Define data governance policy and standard specifications across their domain, ensuring data is managed in a compliant, secure, and efficient manner.

Oversee efforts to maintain high data quality, including accuracy, completeness, consistency, and timeliness of the data within their domain.

Work with Legal and Privacy teams to ensure that the data within the domain adheres to relevant laws, regulations, and Colgate policies regarding data security and privacy.

Align the domain's data management practices with Colgate's strategic objectives, facilitating data-driven decision-making and value creation.

Serve as the primary point of contact for stakeholders regarding the data domain, communicating needs, changes, and updates effectively.

Sub-Domain Owner:

Manage the day-to-day operations related to the sub-domain's data, analytics engineering models, and data products/use cases.

Implement quality control measures and rectify data quality issues within the sub-domain to ensure adherence to the domain's overall data quality standards.

Maintain comprehensive documentation and metadata for the sub-domain's data in Atlan, facilitating ease of access, understanding, and use of the data.

Apply the domain's data governance, security, and compliance policies at the sub-domain level, adapting them as necessary to meet specific needs.

Work closely with the domain owner and other sub-domain owners to ensure cohesive data management practices across the broader domain.

What are Domain and Sub-Domain Owners?

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [cp-data-architecture-overview__image4.png](../assets/cp-data-architecture-overview__image4.png)
- [cp-data-architecture-overview__image6.png](../assets/cp-data-architecture-overview__image6.png)
- [cp-data-architecture-overview__image11.png](../assets/cp-data-architecture-overview__image11.png)
- [cp-data-architecture-overview__image5.png](../assets/cp-data-architecture-overview__image5.png)
- [cp-data-architecture-overview__image14.png](../assets/cp-data-architecture-overview__image14.png)
# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## cp-data-architecture-overview__image4.png

Diagram box labeled "Snowflake {Dev/Prod} Account" with downward arrows: Consumption Database (cylinder) → Consumption Schemas (flow icon) → Consumption Iceberg Tables (grid with iceberg symbol). Single consumption-layer stack only.

## cp-data-architecture-overview__image6.png

Snowflake {Dev/Prod} Account data-domain layout. Left: {Data Domain} Raw Database → Raw Schema(s) → Raw Tables. Center-right: {Data Domain} Hub Database branches to Stage, Curated, and Consumption schema groups. Horizontal pipeline arrows: Raw Tables → Stage Tables → Curated Tables → Consumption Tables, with schemas aligned above each table tier.

## cp-data-architecture-overview__image11.png

Decorative logo/icon; no substantive diagram text. Blue outline icon of a document with folded corner showing pie chart, text lines, bullets, and bar chart—generic analytics/report symbol.

## cp-data-architecture-overview__image5.png

Inside "Snowflake {Dev/Prod} Account," three parallel columns Raw, Curated, Consumption. Each column stacks Database → Schemas → Iceberg Tables with down arrows. Horizontal arrows at bottom: Raw Iceberg Tables → Curated Iceberg Tables → Consumption Iceberg Tables, showing medallion progression.

## cp-data-architecture-overview__image14.png

Decorative logo/icon; no substantive diagram text. Blue line-art browser window with tiles, pie chart, line graph, and bar chart suggesting a BI dashboard UI.

[^src-195d37]: CP Data Architecture Overview.pptx
