---
type: Reference
title: "Okta SCIM and Group Mapping"
description: "Okta SCIM provisioning and Okta groups mapped to Snowflake account roles."
tags: [okta, scim, rbac, access]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-60416c
    resource: "office://Spicy Mint (1&2) Introduction Workshop.pptx"
    title: "Spicy Mint (1&2) Introduction Workshop.pptx"
---
This concept groups **related** knowledge about Okta SCIM and Group Mapping. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-60416c]

# Related concepts

- [Data Platform Access and Roles](platform-access-and-roles.md)
- [Freshservice–Okta Snowflake Access](freshservice-okta-snowflake-access.md)

# Content

### From spicy-mint-1-and-2-introduction-workshop-7e41df

Platform Architecture Standards Lifecycle

V1 and V2 Platform Architecture

Iceberg Data Format

Okta SCIM Integration

One Shared GCP Project for Data Engineering

SAP Datasets owned by Domain

New Snowflake Database and RBAC Architecture

Major Changes

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

Access and Authorization

Platform Access Comparison

Access will be provisioned by Okta

Eliminates the need for raising Github PRs for access

Okta groups map into Snowflake Account Roles for all user personas, domains and divisions

*** Domo Integrations is technically not SCIM, but is CP developed automation that works essentially the same way

*

*

*

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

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

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

New Components and Artifacts (detail)

_Notes:_ New sandbox curated and consumption databases connected to a new dbt Cloud Project
A new, fully templated repo integrated with new architecture components
New Airflow dev/prod namespaces
New service accounts and Okta groups aligned to RBAC profiles in Snowflake

SAP RAW, what is done differently?

---

### From spicy-mint-1-and-2-introduction-workshop-7e41df

New Components and Artifacts (detail)

_Notes:_ New sandbox curated and consumption databases connected to a new dbt Cloud Project
A new, fully templated repo integrated with new architecture components
New Airflow dev/prod namespaces
New service accounts and Okta groups aligned to RBAC profiles in Snowflake

SAP RAW, what is done differently?

[^src-60416c]: Spicy Mint (1&2) Introduction Workshop.pptx
