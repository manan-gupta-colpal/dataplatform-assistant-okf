---
type: Policy
title: "Draft Copy of The Analytics Engineering Handbook_"
description: "Knowledge extracted from Draft Copy of The Analytics Engineering Handbook_.docx."
tags: [draft, policy, standard]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
status: draft
sources:
  - id: src-6579b0
    resource: "file://source-documents/Draft Copy of The Analytics Engineering Handbook_.docx"
    title: "Draft Copy of The Analytics Engineering Handbook_.docx"
---

This concept was extracted from the source Office document `Draft Copy of The Analytics Engineering Handbook_.docx` in `source-documents/`.[^src-6579b0]

This source is a draft or template; content may be incomplete.

# Content

The Analytics Engineering Handbook

# 1. Introduction and Purpose

This handbook is the primary technical guide for analytics engineers and data developers building data models on the platform. Its purpose is to provide a complete overview of the dbt data architecture, from the raw layer to consumption, and to define the specific standards and best practices required for development.

When to Use This Handbook: Consult this document for all questions related to:

The purpose and structure of data layers (Raw, Base, Staging, Marts).

dbt project structure and folder organization.

Naming conventions for schemas, models, and tables.

Data modeling best practices, including normalization and diagramming.

Required standards for documentation, metadata, and testing.

SQL coding standards and performance optimization techniques.

This handbook focuses on the what, where, and how of building data models. For instructions on initial, one-time environment configuration, please refer to the Analytics Environment Setup Guide. For questions about user permissions and data access request processes, refer to the Data Platform Access and Roles guide.

# 2. Core Philosophy & Principles

All development should adhere to the Data Platforms' 6-point dbt philosophy. Designs that violate these principles will be rejected.

Let dbt “do its thing”: Use dbt for what it excels at, such as model materialization, dependency management, and data incrementalization, rather than creating custom code.

Use dbt for everything: All transformations, including cleansing, enrichment, and integration, must be encoded within dbt models to ensure uniformity, visibility, and traceability.

Idempotency is paramount: Every dbt model must be designed so that repeated runs produce the same outcome without unintended side effects. Transformations should handle data changes gracefully without manual intervention.

Data needs documentation: Comprehensive, up-to-date documentation for every model and column is non-negotiable.

Modularity and reusability: Each model should encapsulate a single logical transformation, enabling it to be reused. This reduces code duplication and makes the pipeline easier to manage.

Always think incremental: Whenever possible, design models to operate incrementally, processing only new or changed data. This reduces compute costs on Snowflake and decreases development cycle times.

### 3. The Curated Database Layers

The Curated database is where all data transformation and modeling occurs. It’s the core of the analytics engineering workflow, turning raw data into reliable, analytics-ready data models. This database is organized into four distinct sub-layers: base, staging, intermediate, and curated-marts.

### 3.1. Layer: Base

Layer Prefix: base_

#### Purpose

(A preparatory layer used sparingly to combine multiple source tables before they are loaded into the staging layer.)

What it is: The base layer represents multiple external source tables that must be brought together to create a single, complete staging concept. The existence of base models is considered the exception, not the rule.

What it does: It harmonizes parallel schemas from a source to prepare them for unioning. This eliminates unnecessary variety and complexity when using data from an external source of record.

When to use it: This layer is only used in specific cases, such as:

Parallel schemas: When multiple tables share the same schema but are separated by a category like region (e.g., orders_na, orders_la).

CDC-like data: When a source table must be joined with a separate deletions table to form an accurate record.

#### Modeling & Transformations

(Performs light, preliminary transformations on individual source tables before they are combined in the staging layer.)

Modeling Rules:

Each base model has a 1:1 correspondence with a single source table.

The resulting staging model will then contain a simple join or union of these already transformed base models.

Allowed Transformations:

When base models are used, they contain the light transformations that would normally be in a staging model.

Prohibited Transformations:

This layer should not contain complex logic like joins between different concepts or heavy aggregations, as its purpose is to prepare data for a simple combination in the next layer.

#### Access & Naming

(This layer is private and has strict naming conventions to ensure clarity and organization.)

Access Level: Private.

Intended to be viewed only by ANALYTICS_<DOMAIN>_DEVELOPER / ANALYTICS_<DIVISION>_DEVELOPER roles

Base models cannot be referenced directly from other domains.

dbt Folder Structure: Base models for a given source must be placed in a dedicated folder following the path: /models/curated/base/base_<source_system>/

E.g.

/models/curated/base/base_shopify_la/

/models/curated/base/base_sap_cap/

Schema Naming Convention: Base models are not deployed to schemas as they are always ephemeral.

Model Naming Convention: Model files must follow the format base_[source_system]_[source_asset].sql (e.g., base_shopify_la_orders.sql, base_sap_cap_vbap.sql).

### 3.2. Layer: Staging

Layer Prefix: stg_

#### Purpose

(The first primary layer that standardizes, cleans, and "checkpoints" all raw source data.)

What it is: A standardized and normalized representation of a source concept. It serves as a buffer zone where data is prepared for more complex transformations.

What it does: It checkpoints data and prepares it for further processing. This is where data is cleaned, standardized, and formatted.

When to use it: This layer is used for all incoming data from raw sources before any heavy transformations or business logic is applied.

#### Modeling & Transformations

(Applies light transformations to create a 1:1 representation of a source concept.)

Modeling Rules:

Models should maintain a 1:1 representation of a source table concept.

If a base layer is used to combine sources, the staging model's primary role becomes unioning or joining those base models.

Allowed Transformations:

Light transformations only, such as data cleaning, handling missing values, eliminating unnecessary columns, standardizing naming conventions, type casting, removing leading zeroes and deduplication.

Prohibited Transformations:

Should not contain joins between different sources, aggregations, or other complex transformation logic.

#### Access & Naming

(This layer is private and organized by source system.)

Access Level: Private.

Intended to be viewed only by ANALYTICS_<DOMAIN>_DEVELOPER / ANALYTICS_<DIVISION>_DEVELOPER roles

Staging models cannot be referenced directly from dbt projects in other domains.

dbt Folder Structure: Staging models must be in a subdirectory of a 'staging' parent directory, organized by data source, following the path /models/curated/staging/stg_<source_system>/ (e.g., /models/curated/staging/stg_shopify/).

Schema Naming Convention: Models must be deployed to schemas with the prefix STG_ and should follow the format stg_<source_system>_<optional_additional_identifier>.( e.g., stg_shopify, stg_walmart_sales).

Model Naming Convention: stg_[source_system]_[source_asset].sql (e.g., stg_shopify_orders.sql).

### 3.3. Layer: Intermediate

Layer Prefix: int_

#### Purpose

(The primary transformation layer where complex business logic is applied to create enriched data models.)

What it is: This is where complex business transformations are applied to the data, including joins, aggregations, and calculated fields. It is often the most complex,and least prescriptive layer of the dbt project. .

What it does: It contains the bulk of the transformation logic needed to produce the final data mart from staging layer models.

When to use it: Use this layer to combine and reshape data from one or more staging/intermediate models before creating a final, user-facing data model.

#### Modeling & Transformations

(Designed to handle heavy, complex transformations and business rule implementation.)

Modeling Rules:

Inputs: Intermediate models must source their data from staging layer models or other intermediate models. They must never source directly from the raw layer or from another domain's private layers.

Modularity: Each intermediate model should perform a single, logical unit of work (e.g., join two entities, aggregate data to a new grain, pivot a field). Avoid creating monolithic models that perform many unrelated transformations.

Chaining Models: It is a best practice to chain intermediate models. This makes the logic easier to debug and reuse.

Allowed Transformations:

Complex joins between entities from one or more staging or intermediate models.

Aggregations, calculations, and pivoting to reshape data for analysis.

Application of complex, multi-step business rules and logic.

#### Access & Naming

(This layer is private and hidden from business users.)

Access Level: Private.

Intended to be viewed only by ANALYTICS_<DOMAIN>_DEVELOPER / ANALYTICS_<DIVISION>_DEVELOPER role

Intermediate models cannot be referenced directly from other domains.

dbt Folder Structure: Models must be in a subdirectory of an 'intermediate' parent directory, organized by entity, following the path /models/curated/intermediate/int_<SubDomain>_<Additional Modifier>/ (e.g., /models/curated/intermediate/int_commerce/).

Schema Naming Convention: Models must be deployed to schemas with the prefix INT_ and should follow the format INT_<SubDomain>_<optional_dataset_modifier>.(e.g., int_treasury_cash_forecasting). Subdomain identifiers are defined in the official data domain hierarchy and must be referenced when creating the schema.

Model Naming Convention: Models must be named to clearly communicate their purpose, following the format int_<business_logic_or_transformation>.sql

Enforced

“Int_” - layer prefix for all intermediate models, enforced via CI/CD checks.

Guidance:

For Joins: Use a pattern that combines the entities and ends with the transformation (e.g., _joined, _join).

Example: A model joining orders with customers could be named int_order_customers_joined.sql.

Example: A model joining a primary entity to its attributes could be named int_customer_attrs_join.sql.

For Aggregations: Use the pattern nt_<entity>_aggregated_by_<grain>.sql

Example: A model that aggregates orders by month would be named int_orders_aggregated_by_month.sql.

For Other Transformations: Use descriptive verbs that explain the action taken.

Example (Filtering): int_customers_filtered_for_active.sql

Example (Pivoting): int_sales_pivoted_by_product_category.sql

Naming Chained Models: When building a model that depends on another intermediate model, name the new model based on the logical entity its predecessor created.

Example:

Step 1: int_order_customers_joined.sql creates a new logical entity representing "customer orders".

Step 2: A second model aggregates this result. It should be named int_customer_orders_aggregated_by_month.sql, reflecting its own clear purpose.

What to Avoid: Do not create model names by concatenating the full name of the upstream model. This leads to excessively long and unreadable table names.

### 3.4. Layer: Curated Marts

Layer Prefix: dim_ / fct_

#### Purpose

(The final presentation layer of the curated pipeline, serving business-ready data models as a source of truth.)

What it is: This layer serves as the main data mart for end-users to browse and consume. It contains high-quality, business-entity conformed data models that act as a trusted source of truth for analysis.

What it does: It pulls together intermediate layer outputs into models that represent finished data models, optimized for deriving insights and for creating cross-domain data products

When to use it: This is the final output of the curated pipeline, intended for direct querying by business users or for sourcing consumption-layer models.

#### Modeling & Transformations

(Focuses on data modeling for analysis and applying light, final touches to an intermediate layer output.)

Modeling Rules:

You must utilize star or snowflake schemas to differentiate measurable events (facts) from descriptive attributes (dimensions).

All tables in the curated layer must be normalized using appropriate modeling techniques.

Allowed Transformations:

Curated Marts layer models do not contain transformations of their own. Rather it consumes the output of an intermediate model.

Prohibited Transformations:

All transformations are prohibited; they must be completed in the intermediate layer.

#### Access & Naming

(This layer is public and designed for end-user consumption.)

Access Level: Public.

Viewer roles(business users) can access and query them.

Mart models can be referenced directly from other domains for building consumption models.

Schema Naming Convention: Curated-marts schemas do not have a layer-specific prefix. The name should follow the format <SubDomain>_<Optional_Dataset_Modifier> (e.g., treasury_cash_forecasting). Subdomain identifiers and dataset modifiers are defined in the official data domain hierarchy and must be referenced when creating the schema.

dbt Folder Structure: Organize models by data sub-domain, following the path /models/curated/marts/<schema_name>/ (e.g., /models/curated/marts/treasury_cash_forecasting/).

Model Naming Convention:[dim/fct]_[entity].sql  Models must be prefixed with dim_ (for dimensions) or fct_ (for facts) (e.g., dim_customer.sql). Avoid using the layer identifier like the database or schema names in your model names to prevent redundancy, as this designation is already in the database name.

## 3.5. Detailed Standards for the Curated Marts Layer

### 3.5.1. Documentation & Diagrams

You must create and maintain Entity-Relationship Diagrams (ERDs) in LucidChart for your data models.

The URL for the diagram must be embedded in the DBT model's description to guarantee organization-wide access.

The focus should be on maintaining conceptual or logical diagrams.

### 3.5.2. Technical Metadata

Every table must have a logical and business-oriented description approved by a domain data architect.

This description must cover:

The business context and content of the table.

A link to the data model diagram.

The data's granularity (e.g., by time or category).

The start date of data availability.

The data update frequency, if applicable.

### 3.5.3. Data Quality and Access

All key fields and figures should have relevant data quality tests configured in a data quality tool.

By default, table-level observability checks for volume, freshness, and schema should be enabled in the data observability tool (DQLabs).

By default, tables in the curated layer should be accessible in 'view' mode to all groups within the organization, unless specifically restricted by the domain owner.

You must comply with stipulated guidelines for any special access permissions to safeguard sensitive or critical data.

### 4. The Consumption Database

The Consumption database tailors curated data for specific, cross-domain analytics needs. It contains two sub-layers: a preparatory intermediate layer and a final marts layer designed for end-user applications.

### 4.1. Layer: Consumption Intermediate

Layer Prefix: int_

#### Purpose

(A connective layer that prepares curated data for a specific consumption use case.)

What it is: This is a connective layer between the curated-marts layers across the organization and the final consumption models. Its models are designed and optimized to support a specific downstream use case, whether that be a dashboard, report, or ML model. This is the least prescriptive layer.

What it does: It holds the transformations necessary to produce the final consumption models from the curated models.

When to use it: Use this layer when you need to join data from multiple curated marts, marts in other domains, certified consumption models or otherwise apply complex, use-case-specific logic to produce a final application-ready table.

#### Modeling & Transformations

(Designed to handle the final, complex business logic required to solve specific use case.)

Modeling Rules:

Built to produce models at the data grain required by the downstream consumption use case.

While they can be materialized for performance, the default materialization should be ephemeral.

Allowed Transformations: May contain complex logic depending on the data transformations needed on the curated layer data.

#### Access & Naming

(This layer is private and intended to support the final consumption marts.)

Access Level: Private.

Intended exclusively to be viewed by ANALYTICS_<DOMAIN>_DEVELOPER / ANALYTICS_<DIVISION>_DEVELOPER roles.

dbt Folder Structure: Organize folders by the use case they support (e.g., 
consumption/intermediate/int_[use_case/data_product]/).
consumption/intermediate/int_dtc_reporting/).

Model Naming Convention: int_[entity_set]_[transformation]_[Optional_Additional_Modifier].sql (e.g., int_direct_commerce_ltv/int_ltv_agg_by_month.sql).

Schema Naming Convention: Models must be deployed to Intermediate schemas with the prefix INT_. They should follow the naming format of  INT_<USE_CASE/DATA_PRODUCT>_<Optional_Additional Modifier> where USECASE_NAME could be the application name,or a data product name or the dashboard name any other appropriate use-case name broadly identified in the org like DFR, or RGM for example.

### 4.2. Layer: Consumption Marts

Layer Prefix: rpt_, ml_, viz_, app_

#### Purpose

(Represents the final, application-ready data products derived from intermediate models.)

What it is: Final data products designed to support specific external use cases like reports, dashboards, and machine learning applications across the organization.

What it does: Presents the final output of the intermediate layer in a format ready for direct external consumption.

When to use it: This is the final layer that directly powers an external tool, report, or application.

#### Modeling & Transformations

(Focuses on presenting pre-built use case data  with minimal final transformations.)

Allowed Transformations: Minimal transformations should occur here, as most logic resides in the preceding intermediate layer.

Prohibited Transformations: Any complex logic that should have been handled in the consumption intermediate layer.

#### Access & Naming

(This layer is public and designed for end-user applications and tools.)

Access Level: Public.

Allows Viewer roles and business users to access and query them.

dbt Folder Structure: Organize folders by the use case they support (e.g.,consumption/marts/dtc_reporting_dashboard ).

Model Naming Convention: Models use specific prefixes to denote their purpose and follow a format like [prefix]_[use_case]_[table_name].sql (e.g., rpt_dtc_dashboard_kpis_by_week.sql or ml_dtc_dashboard_ltv_predictions.sql).

Schema Naming Convention: Consumption-mart schemas do not have a layer-specific prefix. They should follow the naming format of <USECASE_NAME>_<Additional Modifier> where USECASE_NAME could be the application name,or a data product name or the dashboard name any other appropriate use-case name broadly identified in the org like DFR, or RGM for example.

## 4.3. Detailed Standards for the Consumption Layer

### 4.3.1. Documentation Standards

Documentation expectations are similar to the Curated Layer, requiring comprehensive model and column descriptions.

Column descriptions should closely align with business terminology to be easily understood by end-users.

Unlike the Curated Layer, Entity-Relationship Diagrams (ERDs) are not expected for consumption models.

### 4.3.2. Performance Expectations

Consumption models have high performance expectations for querying, as they directly serve end-users and applications.

### 4.3.3. Ownership and Certification

Ownership of a consumption model resides with the domain team that built it.

Consumption models from one domain generally cannot be used as a source for building consumption models in another domain unless the model first undergoes a formal certification process.

# 5. Technical Standards and Documentation

## 5.1. dbt Project Structure

Folder structure is extremely important, as it serves as one of the main representations for understanding a dbt project. dbt projects are modeled to mirror the structure of the Snowflake database.

Example Project Structure:

/seeds

/models

/curated

/base

/base_shopify_na

/metadata

/docs.md

/sources.yml

/schema.yml

/base_shopify_na_orders.sql

/base_shopify_la

/metadata

/docs.md

/sources.yml

/schema.yml

/base_shopify_la_orders.sql

/staging

/stg_shopifyl

/metadata

/docs.md

# /sources.yml -- this layer unions bases, will not have a source.yml

/stg_shopify_orders.yml

/stg_shopify_orders.sql

/stg_bloomberg

/metadata

/sources.yml

/docs.md

/stg_bloomberg_orders.yml

/stg_bloomberg_exchanges.yml

/stg_bloomberg_orders.sql

/stg_bloomberg_exchanges.sql

/intermediate

/int_shopify

/int_orders_agg_by_month.sql

/int_orders_agg_by_month.yml

/int_treasury_cash_forecasting

/int_to_do.sql

/int_to_do.yml

/marts

/treasury_cash_forecasting

/fct_sales.sql

/fct_sales.yml

/dim_accounts.sql

/dim_accounts.yml

/consumption

/intermediate

/int_cash_forecasting

/int__sales_order_join.py

/int__sales_order_join.yml

/marts

/treasury_cash_forecasting

/app__sales_report.sql

/app__sales_report.yml

## 5.2. SQL Coding Standards

CTEs: Models should be composed almost exclusively of Common Table Expressions (CTEs). It is recommended to end the model with one CTE named final that brings all prior CTEs together for the final output. Example CTE Structure:
 SQL


with source_data as (

select * from {{ source('source_name', 'table_name') }}

),

renamed as (

select

id as new_id,

value as new_value

-- other columns

from source_data

),

final as (

select

new_id,

new_value

from renamed

-- final logic or joins

)

select * from final



General Principles:

Use lower-case..

Use trailing commas.

Place ANDs and ORs at the end of the line.

Use underscores in column and table names; do not use special characters, spaces, or quotes.

Lint your code before pushing it to Github.

Do not commit .log files or user.yml files to the repository.

Readability: Always add a single new line before starting a new CTE, before a FROM statement, and after a config block to enhance readability.

GROUP BY: Do not abuse GROUP BY. If you find yourself having to group by more than 5 columns, consider refactoring your data model.

ORDER BY: Do not use ORDER BY in your dbt models strictly to sort the dataset or in seeking performance gains. Sorting and ordering should be handled by the downstream consumption application as needed

Refer to the SQL Linting Guidance for the complete list of SQL coding rules that will be required as pre-merge checks.

### 5.2 dbt Features

### 5.2.1 Macros

### Use macros to apply the DRY (Don’t Repeat Yourself) principle i.e. reduce repetition.

Good macros are Generalized, Reusable, Intentional, Documentated and Testable (GRID-T).

Use macros primarily as a SQL generator. Do not do DML operations in your macros, unless absolutely necessary to achieve idempotency. Such cases will be subject to review.

Avoid hardcoded-values.

Avoid deeply nested jinja layers.

### 5.2.2 Seeds

Limit seeds to small, infrequently changing datasets, like lookup tables, exclusion lists, etc.

Don’t forget to document seed models.

Store seeds in subdomain seeds schemas.

### 5.2.3 Snapshots

Limit snapshots usage to Type 2 Slowly Changing Dimensions.

Do not use snapshots for frequently changing datasets.

Limit snapshots in cases where historical, auditable records of data changes are important.

Do not use snapshots if only the current state of a table is important.

When configuring snapshots avoid using check_columns. If necessary, do not use check_columns on frequently changing dimensions.

### 5.2.4 Sources.yml files

#### Purpose

A sources.yml file is a dbt configuration file used to declare the raw data tables that your dbt models will select from.

#### File Location

To keep the dbt project organized, it is recommended that the sources.yml file defining a source be placed inside a metadata subdirectory within that source's folder.

Example Path: /models/curated/staging/stg_shopify/metadata/sources.yml

#### Naming and Structure

Source Naming: The name of a source defined in a sources.yml file should match the name of the dbt folder where its models are located. For example, a source representing Shopify data should be named
 stg_shopify and be defined within the /stg_shopify/ directory.

Cross-Domain Source Naming: When sourcing a curated or consumption model from another domain, the source block must be named using the format cur_<domain_key> / con_<domain_key>.

Example:


sources:

- name: cur_sc

description: "Supply chain curated marts"

database: sc_cur

schema: marts_test

tables:

- name: fct_test

description: "Test table for demonstrating source data across domains"

#### Required Fields for Production Models

For a source to be considered "production ready," it must include the following configurations in the

sources.yml file:

name: The name for the group of source tables (e.g., stg_shopify).

description: A clear description of the source.

database: The database where the source table is located (e.g., FIN_RAW).

schema: The schema where the source table is located.

tables: A list of the source tables, each with the following properties:

name: The name of the source table.

description: A clear, semantic description of the source table's business purpose.

## 5.3. Documentation Standards

Purpose

Thorough documentation is essential for building a trustworthy and maintainable data platform. It ensures that data models are discoverable, their business logic is understood, and their data is used correctly by consumers.

Core Requirement:

Every model in a private layer (base, staging, intermediate) must have a model-level description.

Every model in a public layer (marts) must have detailed model-level and column-level descriptions.

Documentation Approach by Layer (Guidance)

The following are the recommended best practices for documenting models based on their layer and visibility.

### 1. Private Layers (base, staging, intermediate)

For models in the private, non-customer-facing layers, documentation should be concise and focused on the model's primary function. Only a model-level description is required.

File Organization: Create a single schema.yml file and place it within a metadata subdirectory

Path Example: /models/curated/staging/stg_shopify/metadata/schema.yml

Content Example (schema.yml):


models:

- name: stg_shopify_orders

description: "Cleans and standardizes order data from the Shopify source. This model handles data type casting, column renaming, and basic deduplication. One record per order."

- name: stg_shopify_customers

description: "Cleans and standardizes customer data from the Shopify source."

### 2. Public Layers (marts)

For models in the public marts layer, documentation must be comprehensive. The strategy is to use reusable documentation blocks for common definitions and inline descriptions for unique ones.

File Organization:

The model's .yml configuration file (e.g., fct_orders.yml) must reside in the same folder as the model's .sql file.

Reusable documentation blocks must be written in a Markdown (.md) file (e.g., docs.md).

This Markdown documentation file must be placed in a metadata subdirectory.

Documentation Strategy:

For Reusable Concepts: For columns that appear in multiple models (e.g., customer_id, order_id), create a dedicated docs block in the .md file. In the .yml file, reference this block using the {{ doc("block_name") }} macro. This promotes consistency and reusability.

For Specific Concepts: For columns whose definition is unique to the current model, write the description inline directly within the .yml file.

Example:

Step 1: Create the reusable documentation file in the metadata folder. This file contains multiple, small, reusable blocks that can be referenced from many different models.

Path: /models/marts/finance/metadata/docs.md

Content (docs.md):


{% docs fct_orders_docs %}

This table is the primary source of truth for all customer orders. It is designed for analyzing order patterns, revenue trends, and customer purchasing behavior. Each row represents a single, successfully placed order. Excludes canceled and fraudulent orders.

{% enddocs %}

{% docs order_id %}

This is the unique identifier for an order, sourced from the operational system. It serves as the primary key for this table.

{% enddocs %}

{% docs customer_id %}

The identifier for the customer associated with this order. This can be used to join to the `dim_customers` model.

{% enddocs %}



Step 2: Create the model's .yml file in the main folder. This file references the docs blocks created in Step 1 and handles testing configuration.

Path: /models/curated/marts/finance/fct_orders.yml

Content (fct_orders.yml):

models:

- name: fct_orders

description: '{{ doc("fct_orders_docs") }}'

columns:

- name: order_id

description: '{{ doc("order_id") }}'

tests:

- unique

- not_null

- name: customer_id

description: '{{ doc("customer_id") }}'

tests:

- not_null

- name: is_first_time_order

description: "A boolean flag (True/False) indicating if this was the cu



Diagrams: You must create and maintain Entity-Relationship Diagrams (ERDs) in LucidChart for your data models. The URL for the diagram must be embedded in the DBT model's description.

Testing: Model tests must be included in the same folder as the model that it tests. Primary Key tests (using unique and not_null) are required on the platform.

## 5.4. Project Configuration Governance

Core Configuration Files: The dbt_project.yml, profiles.yml, and packages.yml files are inherited from the cp-data-engineering-template and are preconfigured to work with the data platform architecture. Any updates to these files will require a Data Platforms PR review.

Data Modeling Approaches: The platform standard is to use star or snowflake schemas. If you wish to use another approach (e.g., Data Vault, One Big Table), you must contact dp_warehousing_owners for a dbt project design review before implementation.

#### 5.5. CI/CD and Automated Checks

A key requirement across all analytics repositories is the mandatory use of dbt-common, a centralized library that standardizes deployment patterns. This library integrates the dbt Project Evaluator package, which automatically enforces best practices on pull requests.

# 6. Performance and Configuration

## 6.1. Materialization Strategy

In general, private models are pre-configured to default to ephemeral as they are not directly accessed within the data platform. However, as data volumes scale, it may become advantageous to strategically materialize tables as incremental to boost performance or ease the debugging process.

## 6.2. Clustering Strategy

Clustering in Snowflake is a powerful technique to optimize query performance by organizing data storage based on the ordering of specific columns. However, it comes at a cost and must be used judicially.

When to Consider: Start to consider clustering once your dataset is 800mb in size or above. The decision should be based on how a speed boost would materially impact business outcomes.

Key Configuration: Limit the number of cluster keys to no more than 4.

Key Ordering: Order your cluster keys from lowest to highest cardinality, as this improves Snowflake’s ability to prune partitions efficiently.

## 6.3. Snowflake Warehouse Management

Effective warehouse management is critical to balancing performance and cost. To optimize compute resource usage, dbt-common dynamically manages and routes workloads to the appropriate Snowflake warehouse size based on recent run history.

Dynamic Routing: When dbt jobs are triggered via CI/CD pipelines, dbt-common automatically analyzes the data size processed in the last successful run and dynamically allocates the appropriate warehouse size. Smaller models are assigned smaller, cost-efficient warehouses, while more compute-intensive models are routed to larger warehouses.

CI/CD Overwrites: All in-project warehouse configurations are overwritten during CI/CD execution. Developers should not attempt to manually assign warehouses within their dbt projects for productionized models.

Exceptions: If a model or domain requires a custom warehouse setup, developers must request an exception by contacting dp_warehousing_owners@colpal.com for a review

Use case: A scenario in which data is used to achieve a business goal or solve a business problem, including the personas impacted, objectives, and business value.

Data model: A logical representation of a Colgate business domain in the form of tables and views stored in a pre-defined format in Snowflake.

Data product: A high-quality, consumable dataset (in a consumption layer) that people across an organization can easily access and apply to different business use cases.

# 7. Requesting Support

Support for issues on our Data Platform is broken down into a 3 Tier structure:

In order to escalate support requests from Tier 1 to Tier 2, Tier 1 support teams can fill out the support form provided by the Data Platforms Solutions Architecture team.

If the issue requires escalation to Tier 3, the Solution Architecture team will handle the escalation - do not directly escalate support requests from Tier 1 to Tier 3. Support requests that do not abide by the outlined support structure will not be prioritized. The flow diagram below visually outlines the full support model:

# Spicy Mint Q2 / 2026

A section has been added outlining the Data Platforms support model.

| Layer | Default | Second Choice | When to switch? |

| --- | --- | --- | --- |

| Base | Ephemeral | N/A | Base models are always ephemeral and never materialized. |

| Staging | View | Incremental | When models are reused often, or when persistent staging areas other historical data keeping is needed. |

| Curated Intermediate | Ephemeral | Incremental | When transformations are complex or data is large enough to where recomputation is costly or more efficiency debugging is needed. |

| Curated Marts | View | Incremental | When fact tables are high volume entities, or when performance benefits can be again on tables for which only new changed data needs reprocessing. |

| Consumption Intermediate | Ephemeral | Incremental | For downstream performance optimization. May also use Table based on use case. |

| Consumption Marts | View | Incremental | For large frequently refreshed application datasets |

|  | Tier 1 | Tier 2 | Tier 3 |

| --- | --- | --- | --- |

| Team responsible & contact | Data Delivery and/or Domain Team | Data Platforms - Solution Architecture | Data Platforms - Data Warehousing |

| Description | Users of the Data Platform as well as domain repository owners have responsibility over the individual DBT model(s) they have authored and/or approved into their environment(s). This includes first-level troubleshooting such as investigating and resolving basic operational issues or errors in the platform. | The solution architecture team can offer advanced technical support to Tier 1 teams for more complex issues that require data platform expertise. Tier 2 will help analyze support requests to determine if they are truly platform related, and escalate to Tier 3 if appropriate. | Tier 3 support is for addressing systemic issues on the platform affecting multiple teams/domains. Once support requests reach this level, the goal will be to provide long-term remediation(s) and/or enhancement(s). |

| Contact | Domain repository owner can be found in each repository’s CODEOWNER file under .github/ | Support Form Email | Email |

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [airflow-standards-and-best-practices__image8.png](../assets/airflow-standards-and-best-practices__image8.png)

# External links found in the source

- https://docs.google.com/document/d/1SDOjjIl0gso8HZtReMFzvdpVBgZlC9HtJ0NaYrQqaFs/edit?tab=t.0
- https://docs.google.com/spreadsheets/d/1FUAMdiQPGbJ7iwoeptxjDEBDMS9RZ59Y9H_YIxRhIjg/edit?gid=0#gid=0
- https://docs.google.com/document/d/1_n_1Pa2XRA2NaOrX6e0FWFb1PSP6AkEPX3DEKsWBSYM/edit?tab=t.0#heading=h.q7dgxg46qe0e
- https://docs.google.com/spreadsheets/d/1svWTqmRKT1MC2F67ztYXnMdDyn1tJ7ll7rmS8Wc7VyA/edit?gid=675372276#gid=675372276
- https://docs.google.com/document/d/12Iuk2jgR3x271_tSGZtFhJIPJ0GiWh4D8bOg8xYVjDs/edit?tab=t.0#heading=h.ecf1fsh9cpvw
- http://docs.md
- https://colgate.link/platforms-support

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## airflow-standards-and-best-practices__image8.png

Flowchart titled "3-Tier Support Model Workflow" in three columns: Tier 1 (Data Delivery/Domain), Tier 2 (Data Platform Solution Architecture), Tier 3 (Data Platform/Enterprise Architecture). Tier 1: Issue Observed → check GCP/Airflow playbook → initial troubleshooting/DQ checks → decision to resolve (Monitor & Verify) or escalate (gather info → Tier 2). Tier 2: receives ingestion/delivery issues → deeper analysis → resolve (communicate to Tier 1) or escalate systemic issues to Tier 3. Tier 3: troubleshoot → strategic guidance → long-term/architectural fix → communicate and implement. Shapes: green start, blue steps, red decisions, black terminals; vertical escalation up tiers, feedback loops down.

[^src-6579b0]: Draft Copy of The Analytics Engineering Handbook_.docx
