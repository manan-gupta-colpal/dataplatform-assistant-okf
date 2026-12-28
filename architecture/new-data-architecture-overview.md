---
type: Reference
title: "New Data Architecture Overview"
description: "Updated data architecture overview."
tags: [architecture, reference]
generated: { by: "cursor/composer", at: "2026-12-28T11:38:37Z" }
sources:
  - id: src-923f14
    resource: "office://New Data Architecture Overview.docx"
    title: "New Data Architecture Overview.docx"
---
This concept covers **New Data Architecture Overview**. Knowledge is grouped by topic (not by source document).[^src-923f14]

# Content

## Snowflake Data Architecture Overview

### 1. Introduction

This document provides an overview of the CP Data Platforms' Snowflake data architecture. Its purpose is to communicate and clarify the nature and purpose of each of the databases and schemas in the Snowflake environment, as well as provide guidance for how they are to be used. For a complete understanding of implementation details, this document should be used in conjunction with the RAW Layer Standards for data ingestion and The Analytics Engineering Handbook for dbt development and data modeling.

### 2. Architectural Models: Domains vs. Divisions

The Snowflake architecture is designed to accommodate two different types of organizational structures: Domains and Divisions.

Data Architecture for Domains: Domains are entities that manage a full, end-to-end data lifecycle. Their architecture consists of three distinct databases: a Raw Database for ingestion, a Curated Database for transformation and modeling, and a Consumption Database for serving data products.

Data Architecture for Divisions: Divisions are primarily data consumers. Their architecture consists of a Consumption Database, where they can build their own specific data products, likely from curated data provided by various domains.

### 3. Schema Layers and Visibility

Within the Curated and Consumption databases, schemas are organized into layers and designated as either Private or Public. Private schemas are for internal data preparation, while Public schemas contain finished data products intended for wider use.

Curated Database Schemas:

Base Schemas: Private.

Staging Schemas: Private.

Intermediate Schemas: Private.

Marts Schemas: Public.

Consumption Database Schemas:

Intermediate Schemas: Private.

Marts Schemas: Public.

### 4. Cross-Functional Data Sharing Rules

The architecture enforces strict rules on how data can be shared between different Domains and Divisions for the purpose of building models

#### Prohibited Access

Direct access to another domain's Raw or Curated Layers is forbidden for the purpose of building new Curated models.

The new V2 architecture cannot access objects from the old V1 architecture.

#### Allowed Access

Developers are permitted to access Curated Models from other domains for the specific purpose of building new Consumption Layer models.

Consumption models can be shared across domains and divisions for the specific purpose of building new Consumption Layer models, after they have undergone a formal certification process.

The old V1 architecture is permitted to access mart objects from the new V2 architecture.

### 5. Infrastructure Components

The V2 platform architecture provides a standard set of new, pre-provisioned components for each Domain and Division.

For each Domain:

A new V2-compatible GitHub repository (e.g., analytics-fin).

A new Airflow instance.

New DBT Project

New Service account for Deployment, Ingestion and

A full suite of Snowflake databases: Sandbox (CUR_SBX, CON_SBX), Raw (RAW), Curated (CUR), and Consumption (CON).

For each Division:

A new V2-compatible GitHub repository (e.g., analytics-hills).

New Consumption (CON) and Sandbox (SBX) databases.

Centralized Platform Components:

A new data-platforms-infrastructure repo for all centrally managed infrastructure

A centralized GCP project is used for all domain data ingestion.

A centralized GCP Iceberg layer is used for all domains.

#### 5.1. Database Naming Convention

To distinguish between environments for different business units, each database provisioned as part of the V2 architecture is prefixed with a short abbreviation representing the Domain or Division it belongs to.

The standard format is:

RAW Database :<DOMAIN_ABBREVIATION>_RAW

Curated Database :<DOMAIN_ABBREVIATION>_CUR for Domain DBs

Consumption Database :<DOMAIN_ABBREVIATION>_CON for Domain DBs OR <DIVISION_ABBREVIATION>_CUR for Divisional DBs

SBX Databases : <DOMAIN_ABBREVIATION>_CUR_SBX, <DOMAIN_ABBREVIATION >_CON_SBX

Examples:

FIN_RAW

SC_CUR

CDO_CON

FIN_CUR_SBX (There are 2 SBX databases.One for curated and one for consumption databases)

Official Domain and Division Abbreviations

Official Domain Abbreviations

Official Division Abbreviations

Official subdomains and subdomain abbreviations are in the CP Data Domain - Subdomain Mapping file, reference the abbreviations for creating subdomain level schema’s for curated intermediate and mart layers.

| Domain | Abbreviation |

| --- | --- |

| Customer Development | CDO |

| Digital | DGTL |

| Finance | FIN |

| Global Information Technology | GIT |

| Global Technology & Design | GTED |

| Human Resources | HR |

| Legal & Compliance | LRC |

| Marketing | MKT |

| Supply Chain | SC |

| Master Data | MD |

| Division | Abbreviation |

| --- | --- |

| Global | GLOBAL |

| North America | NA |

| Latin America | LA |

| Europe, Middle East and Africa Division | EMEA |

| Asia Pacific | APAC |

| Hill’s Pet Nutrition | HILLS |

| Skin Health | SH |

# External links found in the source

- https://docs.google.com/document/d/1gKzPmusXLArKT8WJkKKIErXwCw0XwIVFKgT1yO4LcAg/edit?tab=t.0
- https://docs.google.com/document/d/1vpO5efqI4WbUrz4W3c5VVggfOZidbLF2a12XsaTMMTg/edit?tab=t.0#heading=h.6nv7sdtxu6ov

[^src-cf0a73]: New Data Architecture Overview.docx

[^src-923f14]: New Data Architecture Overview.docx
