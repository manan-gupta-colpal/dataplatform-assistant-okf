---
type: Policy
title: "RAW Layer Standards"
description: "Standards for the Snowflake RAW layer."
tags: [snowflake, raw, policy]
generated: { by: "cursor/composer", at: "2026-12-28T11:38:37Z" }
sources:
  - id: src-43c790
    resource: "office://RAW Layer Standards.docx"
    title: "RAW Layer Standards.docx"
---
This concept covers **RAW Layer Standards**. Knowledge is grouped by topic (not by source document).[^src-43c790]

# Content

## Revised RAW Layer Standard Document

### 1. Introduction

This document outlines the standards for organizing datasets within the RAW Layer. The primary goal is to ensure consistent data organization and naming conventions across all data domains and source systems.

### 2. Schema Guidelines

#### 2.1. Purpose of Schemas

In the RAW layer, schemas are used to logically group datasets based on their original source system. This practice is critical for:

Clarity: Easily locate datasets and understand their origin.

Consistency: Ensure a uniform approach to naming.

Conflict Prevention: Reduce naming collisions.

Data Lineage: Simplify tracing data from source to destination.

Targeted Management: Allow for specific data management practices.

#### 2.2. General Schema Naming Convention

All general schemas in the RAW Layer must follow this format:

SOURCE_SYSTEM_NAME[_OPTIONAL_IDENTIFIER]

SOURCE_SYSTEM_NAME (Mandatory): Identifies the external source system (e.g., SALESFORCE, WALMARTLUMINATE).

_OPTIONAL_IDENTIFIER (Optional): Provides additional detail if needed (e.g., _US, _SALES).

Key Rule: Do not use the word "RAW" in any schema name. The database context already implies the layer.For example, within the FIN_RAW database, the _RAW suffix already provides the layer context.

#### 2.3. How to Choose a Schema Name

Choosing SOURCE_SYSTEM_NAME:

Recognizable: Use the most common name or a well-known acronym (e.g., SFDC for Salesforce).

Consistent: Check for existing schemas for the same source system before creating a new one.

Specific: Avoid generic names. Use GOOGLEADS or GOOGLEANALYTICS instead of just GOOGLE.

Case: Always use UPPERCASE.

Using the _OPTIONAL_IDENTIFIER:

Use When Necessary: Only add an identifier if you need to distinguish datasets from the same source system. If SOURCE_SYSTEM_NAME is clear enough, you don't need one.

Meaningful & Concise: The identifier should be brief and clear (e.g., _US for United States, _SALES for sales data).

Standardize: Use common codes where possible (e.g., two-letter country codes like US, CA, MX).

Compounding: If you need multiple identifiers, connect them with underscores in a logical order (e.g., _NA_RETAIL). Keep it simple; long identifiers may mean your SOURCE_SYSTEM_NAME should be more specific.

### 3. Specialized Schemas (Centrally Managed)

Certain schema prefixes are reserved for specific, centrally managed ingestion tools. Domain teams do not have write access to these schemas.

#### 3.1. "SAP_" Schemas (HVR Replication)

Reserved For: RAW data replicated from SAP systems only via HVR (High Volume Replication).

Naming Convention: SAP_<SAP_SYSTEM_NAME> (e.g., SAP_LAP).

Restriction: This prefix must not be used for SAP data ingested through any other method (like file uploads or custom scripts).

For SAP data from other methods (e.g., files):

Follow the general schema convention: SOURCE_SYSTEM_NAME[_OPTIONAL_IDENTIFIER].

Use a descriptive SOURCE_SYSTEM_NAME that indicates a non-HVR source, such as SAPFILES or SAPBATCH.

Example: For SAP data from the LAP system via files, a correct name would be SAPFILES_LAP, not SAP_LAP.

#### 3.2. "CDC_" Schemas (Airbyte Replication)

Reserved For: RAW data replicated from source systems only via Airbyte.

Naming Convention: CDC_<IDENTIFIER> (e.g., CDC_SALESFORCE).

Restriction: This prefix must not be used for CDC data ingested by any tool other than Airbyte.

### 4. Table and Column Naming

The goal is for RAW layer objects to closely mirror their source structure.

#### 4.1. Table Naming Strategy

Core Principle: The RAW table name should match the source object name as closely as possible. This is vital for traceability, validation, and developer understanding.

How to Determine the Source Name:

Databases (SAP, Oracle): Use the exact source table or view name.

APIs (Salesforce, Google): Use the logical name of the API resource or entity.

Files (CSV, JSON): Use the descriptive part of the filename, removing extensions and changing parts like dates. For product_master_20250603.csv, the table name would be PRODUCT_MASTER.

NoSQL (MongoDB): Use the collection name or equivalent data grouping.

Handling Naming Constraints:

Case Convention: All table names must be in UPPERCASE.

Spaces: Replace spaces with a single underscore (_). Example: "Customer Order Details" becomes CUSTOMER_ORDER_DETAILS.

Special Characters: Remove or replace with underscores. Example: Product-Info becomes PRODUCT_INFO.

Prefixes/Suffixes: Do not add prefixes like RAW_ or suffixes like _TABLE. The schema name and database context provide this information.

#### 4.2. Column Naming Strategy

Core Principle: Mirror the source column names.

Case Convention: All column names must be in UPPERCASE.

Spaces/Special Characters: Replace spaces with a single underscore (_). Example: "User Email Address" becomes USER_EMAIL_ADDRESS. Remove or replace other special characters as needed.

Transformation: Apply only minimal transformations to ensure names are valid and consistent. Avoid renaming or abbreviating columns.

### 5. Required Metadata Columns

These columns should be added to all RAW tables to ensure traceability and are typically handled by the ingestion framework.

INGESTION_TIMESTAMP (Mandatory): The UTC timestamp when the record was written to the RAW table.

Data Type: TIMESTAMP_NTZ

Purpose: Tracks data arrival time for incremental processing and auditing.

SOURCE_FILENAME (Optional): The name of the original source file, if applicable.

Data Type: VARCHAR

Purpose: Provides direct traceability to the source file for debugging.

INGESTION_CONTEXT (Optional): A JSON object containing details about the ingestion process.

Data Type: VARIANT

Purpose: Stores flexible metadata, such as Airflow dag_id and dag_run_id, to link data to the exact process that loaded it.

### 6. Infrastructure and Provisioning

#### 6.1. Core Principles

Infrastructure Provisioning: Terraform must be used for all infrastructure, including schemas and tables.

Data Ingestion: Use approved tools like Airflow and Airbyte.

#### 6.2. Roles and Responsibilities

Schema Creation:

Domain Teams identify the need for a new schema and define it according to these standards.

The request is submitted to the central data-platforms-infrastructure repository for provisioning.

Table Creation & Ingestion:

Domain Teams define table / structures using Terraform in their own domain analytics repository (e.g., analytics-fin).

Once the table structure is provisioned, Domain Teams develop and manage the ingestion pipelines (e.g., Airflow DAGs) to load data into those tables.

### 7. SAP Data Governance (for HVR Ingestion)

This applies to data in the SAP_ schemas.

Ownership: Each SAP table replicated via HVR is owned by one and only one data domain. This ensures clear accountability.

Access Control: Direct access to RAW SAP tables is restricted to the owning domain only.

Data Sharing: Other domains must not access another domain's RAW SAP tables directly. To consume this data, they must use governed data products built from it (e.g., views in a Curated or Consumption layer).

### 8.1. Example: Creating a New Schema

Scenario: The marketing team needs to ingest data from Google Analytics for a specific property, "Website A."

Determine the Name:

SOURCE_SYSTEM_NAME: GOOGLEANALYTICS

_OPTIONAL_IDENTIFIER: _WEBSITEA to identify the specific website property

Final Schema Name: GOOGLEANALYTICS_WEBSITEA

Submit the Request:

The domain team defines the schema according to the naming guidelines.

They initiate a request through a Pull Request with Terraform configurations to the central data-platforms-infrastructure repository.

### 8.2. Example: Creating a New Table

### Example: Creating a New Table

Scenario: The Customer Development (CDO) team needs to create a table to ingest a specific data feed from the Walmart Luminate API for US-based data.

Identify the Schema: To make the source easily identifiable, the data will be loaded into the WALMARTLUMINATE_US schema. This name clearly indicates the source system (Walmart Luminate) and region (US).

Determine the Table Name:

The source is an API data feed named WeeklySalesSummary_Channel.

Following the standard to mirror the source object name, the table name will be WEEKLYSALESSUMMARY_CHANNEL.

Define and Provision the Table:

The Customer Development team defines the table's structure (columns, data types) in a Terraform configuration file.

This Terraform file is stored in their domain-specific repository: analytics-cdo.

The CI/CD pipeline associated with the repository applies the configuration to create the WALMARTLUMINATE_US.WEEKLYSALESSUMMARY_CHANNEL table in the RAW layer.

### 8.3. Example: Handling Special Cases (SAP)

Scenario: A domain team requires access to SAP tables that are replicated into the RAW layer via HVR (High Volume Replication).

Identify the Need: The team requires data from an SAP system like LAP, which will be housed in a schema named SAP_LAP.

Request Process: Until the formal self-service process is live, the domain team must contact the Data Warehouse team to make the table available in their RAW SAP_ schema.

Contact Email: dp_data_warehousing@colpal.com

Ownership: As part of the request, the team must be designated as the official data domain owner for each specific SAP table, as a single table can only be owned by one domain.

[^src-7fce2d]: RAW Layer Standards.docx

[^src-43c790]: RAW Layer Standards.docx
