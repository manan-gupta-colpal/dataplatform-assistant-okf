---
type: Playbook
title: "Data Platform Access and Roles"
description: "How platform access and Snowflake roles are provisioned (Okta SCIM)."
tags: [okta, scim, access, playbook]
generated: { by: "cursor/composer", at: "2026-12-28T11:38:37Z" }
sources:
  - id: src-d1f584
    resource: "office://Data Platform Access and Roles.docx"
    title: "Data Platform Access and Roles.docx"
---
This concept covers **Data Platform Access and Roles**. Knowledge is grouped by topic (not by source document).[^src-d1f584]

# Content

## Data Platform Access and Roles

### 1. Introduction and Purpose

This document defines the user roles, data access levels, and request processes for the V2 data platform. It is based on the new Role-Based Access Control (RBAC) model, which is designed to empower users while ensuring robust security and governance.

All access is provisioned through Okta via SCIM (System for Cross-domain Identity Management), which maps users into their appropriate Snowflake roles. This automates access and eliminates the need for manual GitHub PRs for permissioning.

### 2. Data Visibility: Public vs. Private Datasets

The V2 architecture makes a clear distinction between datasets that are public and private. This distinction is the primary driver of a user's access level.

Public Datasets: These are finished data products designed for broad consumption and analytics. They consist of models in the Marts schemas within both the Curated and Consumption databases.

Private Datasets: These are development-focused models used for transformation and are not intended for direct querying by end-users. They consist of models in the Base, Staging, and Intermediate schemas.

### 3. Core User Roles and Access Levels

The platform uses three core personas to define access.

#### 3.1. Analyst / Viewer Role (Business Users)

This is the primary role for business users who consume data and reports.

Data Access Level:

Can read all public datasets (i.e., marts models) across all domains and divisions.

Cannot see or query private datasets (staging, intermediate, etc.).

Data Access Process:

Users are typically assigned to this role automatically via an Okta Group based on their Function or Department in HR attributes.

Requests for access for users not automatically assigned can be made via a Fresh Service ticket.

#### 3.2. Developer Role

This role is for analytics engineers and data engineers who build and maintain data pipelines and models.

Data Access Level:

Can read both public and private datasets across all domains to facilitate development and debugging.

Write access is strictly limited to the sandbox (SBX) databases within their own assigned domain.

Data Access Process:

Access for this role must be requested through a Fresh Service ticket.

Once approved, the user will be added to the developer Okta group by an admin.

#### 3.3. Admin Role

This is a highly privileged role for platform maintenance and support.

Data Access Level:

Admins have elevated privileges, including the ability to perform DML actions (INSERT, UPDATE, DELETE) on data within domain databases to handle data issues.

Data Access Process:

This role is assigned sparingly and on a temporary basis.

It requires explicit approval from Platform Leads.

### 4. Data Security Classification

To ensure proper governance, all incoming data will be classified into one of four security levels. Access to more sensitive data is governed by additional security controls and requires specific roles.

The four levels of sensitivity are:

Public: (Lowest sensitivity)

Confidential: (Moderate sensitivity)

Restricted: (Highly sensitive)

Highly-Restricted: (Highest sensitivity)

#### 4.1. Process for Data Classification

The process of classifying a dataset as Restricted or Highly-Restricted requires filling out a security requirement template, which must then undergo an approval process by the security team. While this formal process is being finalized, please contact Shyam Menon or Kevin Dukelow to get started.

#### 4.2 Accessing Sensitive Data

Accessing data that has been classified as Restricted or Highly-Restricted requires additional roles beyond the standard user personas described in this document.

[^src-1cd950]: Data Platform Access and Roles.docx

[^src-d1f584]: Data Platform Access and Roles.docx
