---
type: Reference
title: "Spicy Mint 6 Release Deck"
description: "Knowledge extracted from Spicy Mint 6 Release Deck.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-77101f
    resource: "file://source-documents/Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---

This concept was extracted from the source Office document `Spicy Mint 6 Release Deck.pptx` in `source-documents/`.[^src-77101f]

# Content

## Slide 1

Spicy Mint 6

Q2 2026

## Slide 3

Build : Upgrading to dbt 1.11

Build : dbt Version Upgrade Framework

Build : dbt Semantic Layer CI/CD Support

Build : Iceberg Native Spicy Mint Hub Layer

Build : Centralized integrity check schema

Build : Upgraded query comments

Build : Metadata Tags in snowflake

Data Engineering

Data Warehousing

Data Visualization

Docs: Airflow Standards and Best Practices (Spicy Mint Q2 2026)

Build: Airflow Permissions Cleaner

Build: NEW & IMPROVED MST Branching Validation Action

Build: Centralized pubsub_dataset Container

Build: Sample uv Python Container

Build: airflow-containers Redeployment Search

Build: NEW Google Groups BQ Table

Build: Domo Access Request (Role Upgrade and Downgrade)

Doc: Domo Cleanup and Best Practices

Doc: Sigma Report Hosting Via Fresh Service

Doc: Sigma Standard for Bulk Onboarding

Build: Sigma Homepage

Build: Sigma Homepage - Utilization

Build: Sigma Homepage - Support Assistant

Docs : Freshservice-okta Usage Guide

Docs : Dag factory Usage Guide

Docs : Secure views Usage Guide

Announcement: DEVELOPER_WH Deprecation

Doc: Sigma Best Practices for Creating Workbook

Doc: Sigma Version Tagging Best Practices

Doc: Sigma Workspace & Folder Management

Doc: Sigma Data Processing Best Practices

Doc: Introduction To Sigma

Doc: Sigma Best Practices for Sharing Content

## Slide 4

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

## Slide 5

Spicy Mint Review

## Slide 6

For a review of prior Spicy Mint Versions see: Spicy Mint 1&2Spicy Mint 3Spicy Mint 4Spicy Mint 5

Audio Overviews of Spicy Mint 5 for each of the divisions can be found in the following posts.

Data Engineering

Data Warehousing

Data Visualization

Review Spicy Mint 5 Release

## Slide 7

Solutions Architecture

## Slide 8

What’s New

An automated AI co-pilot that reviews pull requests for compliance with our Spicy Mint 🌶️🌿 Analytics Engineering Standards. Ex 1, Ex 2

Benefits

Instant feedback on complex code patterns—catching duplicate logic, idempotency issues, and structural design gaps before merge.

A new tool in the toolbox to support and enhance your own team’s code reviews.

What this means for you

Trigger the review by commenting /spicy-mint-review on your GitHub PR. Click the generated report link to view detailed findings.

You can refer to the action repository for more information.

Build: Spicy Mint Review Assistant

## Slide 9

What’s New

A project sandbox space for rapid prototyping, experimentation, and innovation

Benefits

Accelerate time-to-value by testing complex logic and Sigma dashboards in a safe environment without polluting production data

What this means for you

Ready to build? Request a new team sandbox via the Support Form (colgate.link/platforms-support) and Solutions Architecture will provision it for you.

Build: Labs

Open Shelf Life

Project Phoenix

Project Eureka

Active Labs

V1 Legacy Data

V2 Data Products

Sigma

## Slide 10

Data Delivery

## Slide 11

Summary

The document serves as the definitive guide for Enterprise Data Modeling at Colgate-Palmolive, codifying best practices and standards for Analytics Engineers and Data Architects.

Details

The handbook outlines guidelines for two complementary artifacts: the Entity Relationship Diagram (ERD) for data structure and the Data Flow Diagram (DFD) for data movement and transformation.

Logical Modeling mandates a hybrid approach that defaults to the Star Schema for analytics, enforcing strict naming conventions like singular nouns, snake_case, and prefixes such as dim_ and fct_.

DFDs are structured in two levels (Level 1: High-Level Architecture; Level 2: Detailed Data Flow) to visually map the data journey across architectural layers, including raw and curated layers.

Forward Action

Engage your Data Architect early. Data Architect must review and approve your logical schema models in LucidChart before implementing schemas or physical dbt workflows. Also Make sure that data model goes for Data Architecture Review

Docs: Data Modeling Handbook

Read the handbook

Raise Arch review request

## Slide 12

Data Engineering

## Slide 13

Summary

Another document update! This release includes the new Permissions Cleaner, recommended roles and expirations for GCS access requests, and more!

Details

The previous set of Airflow standards & best practices has received a few updates:

A new Receiving emails subsection has been added, outlining requirements for receiving emails from Airflow once it switches to Amazon SES

The support diagram has been reworked for easier viewing

The Permissions Cleaner has been linked in the Role Based Access Control (RBAC) subsection

Recommended GCP roles and durations for elevated GCS access requests have been added to the Staging data in GCS for the raw Snowflake layer subsection

Pull request standards subsection has been updated with an additional requirement

Forward Action

If you’ve already read the previous version, check out the changelog section to see what has changed!

Docs: Airflow Standards and Best Practices (Spicy Mint Q2 2026)

## Slide 14

Summary

Tired of having to purge permissions from users who have left the company? Well rest easy - we’ve automated this process for you!

Details

To facilitate revoking access for individuals who have left the organization, the DPDE team has built an automated workflow that removes deprovisioned users on a monthly scheduled basis.

Instance/repository owners are responsible for reviewing and maintaining their respective permissions YAML(s).

The Airflow RBAC Guide and the most recent Airflow Standards doc has been updated to include this automation.

Forward Action

If you’re curious about how this works, feel free to check out the workflow and/or the technical documentation!

Build: Airflow Permissions Cleaner

## Slide 15

Summary

Struggling with MST? This new validation action might be just what you’re looking for!

Details

Infrastructure improvements:

Consolidated both validation actions (validate-develop-merge.yaml & validate-branch-descendant.yaml) into a centralized, reusable workflow using semantic versioning for better maintenance

Key logic and feature updates:

Implemented colpal/actions-pr-comment from our last release to enable in-place updates for workflow comments, eliminating redundant posts in Pull Requests

Expanded validation beyond feature branch ancestry and MST merge order to include feature branch health checks, ensuring the develop branch has not been merged into the feature branch

Introduced automatic PR closure for merge order violations to optimize self-hosted runner queues and reduce phantom checks from occurring in the UI

Added notifications via PR comments to alert users when merge conflicts are detected and link to a central document explaining how to resolve the conflict without using the UI

Forward Action

Check out the fully revamped colpal/mst-branching repo, which contains documentation on not only the branching strategy itself, but also the new action and how to resolve Merge Conflicts!

Build: NEW & IMPROVED MST Branching Validation Action

## Slide 16

Summary

To expand on the last Airflow Standards release topic of Event-based scheduling using Airflow Datasets, the DPDE team has built a new centralized pubsub_dataset container!

Details

With this new container, you can now combine pubsub with Airflow Datasets to handle and trigger a wider variety of situations and downstream DAGs!

You no longer need to make API calls to the instance to trigger downstream DAGs (thanks to Datasets)

This design also allows for more flexibility in handling different situations and triggering different processes based on those situations - learn more about it in the container documentation

The new pubsub_dataset container effectively replaces the existing centralized pubsub_trigger & pubsub_trigger_v2 containers

These containers have been marked as “legacy” in their documentation

Forward Action

Check out the full documentation for the pubsub_dataset container

For pubsub DAGs in Spicy Mint architecture repositories, you must use this container in conjunction with Airflow Datasets

For legacy pubsub DAGs, we strongly recommend updating to use this container

Build: Centralized pubsub_dataset Container

## Slide 17

Summary

New to using uv to manage Python? Need some direction or examples? Look no further - we’ve built one for you in colpal/analytics-ex!

Details

uv is quickly becoming the industry standard for managing Python packages & projects

This single tool replaces pip, pip-tools, pipx, poetry, pyenv, twine, virtualenv, and more

10-100x faster than pip, while providing comprehensive project management with a universal lockfile

Read the full benefits in Astral's documentation

To facilitate the adoption of uv for Python containers, the DPDE team has built an example container for developers to reference

This container is not only a functional example, but also includes extensive examples, markdown documentation files, and links to supplemental docs

Forward Action

Check out the sample uv container, as well as Astral’s documentation!

Provide the team with any feedback or requests regarding this samplecontainer!

Build: Sample uv Python Container

## Slide 18

Summary

We have implemented several enhancements to the central Airflow containers repository to streamline the contribution process!

Details

Submitting or drafting a PR in the colpal/airflow-containers repository will result in two new automated comments:

A summary of all modified containers in the PR, including direct links to their Artifact Registry paths and corresponding testing URIs

An impact analysis identifying potential downstream usage of the modified containers within GitHub

Note: This analysis utilizes the GitHub CLI and is limited to searching default branches of repositories

This search is designed to help evaluate coverage and impact of changes; it should be utilized alongside Image Mapper for testing code changes

Forward Action

Keep an eye out for these new automated comments when working in the colpal/airflow-containers repository!

Build: airflow-containers Redeployment Search

## Slide 19

Summary

New table alert! In addition to employee statuses from the Okta API, you can now validate internal Google Groups straight from BigQuery!

Details

The DPDE team as built a Google Groups BQ table to supplement the Okta BQ table

The Okta BQ table is used by various tools and platforms to validate employees’ statuses prior to granting and/or revoking access

The new Google Groups BQ table allows for a similar validation to be done on Colgate’s internal Google Groups without the need for domain-wide delegation

Additionally, we constructed a joined table that can can be queried to validate both internal individual emails as well as Google Groups

Technical details for the pipelines and containers that build all three tables can be found here

Forward Action

If you have a need to programmatically validate the existence of Google Groups, send us an email!

Build: NEW Google Groups BQ Table

## Slide 20

Data Warehousing

Question or clarifications?Email: dp_warehousing_owners@colpal.com cc:dp_solution_architecture@colpal.com

Platform Managers: Mourtallah Faye, Rohit DesaiPlatform Owner: Tanvi Bhagwat

## Slide 21

What’s New

V2 Repos are getting a facelift!

In staying in support with dbt labs and setting the foundations for new Spicy Features by facilitating the upgrade of all v2 repos to dbt-core and dbt-snowflake v1.11 supported by dbt-common Centralized Dockerfile Framework.

Benefits

Stability and Security Compliance : Upgrading to dbt Core v1.11 provides critical bug fixes, stricter and more predictable SQL authoring, and powerful new resource features.

The Latest dbt features - More broadly, keeping dbt updated unlocks performance gains and paves the way for modern tooling and new dbt core features.

What this means for you

Other Spicy Mint Release features require v1.11, this upgrade must be completed before they can be used.

Upgrading to dbt-core v1.11 will require a coordinated effort by repo leaders. Please read our Upgrade Guide thoroughly and follow it closely as you upgrade the core version of your analytics project.

Build : Upgrading to dbt 1.11

Key Contributors: Anushka Nema, Othniel Alexander, Anjietha Khanna (KPMG)

_Notes:_ Codeowners may opt to do this change in two tranches, one for dev and production.

Lock down develop

Concurrency:
No concurrency - incorrect
—-

dbt-common.yaml@v2.0 → incorrect
dbt-common.yaml@v2 → correct 

Standard package : 
revision: release/v2 → incorrect 
revision : v2 → correct

Integrate workflow alone through to main
– do the conversion on develop/main

dbt version
DBT_VERSION_TYPE : 1.9 incorrect 
DBT_VERSION_TYPE : 1.11 correct 
– raise another PR change dbt version type to 1.11 with any dbt change

– All clear? Merge up to main.

Unlock down develop

## Slide 22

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

## Slide 23

What’s New

Semantic Layer support for analytics projects running dbt v1.11.

dbt Semantic Models can now be maintained in analytics repos.

We have integrated MetricFlow into dbt-common as a pre-merge validation to catch database and compilation errors early.

In dbt-common, dbt Semantic Models and Snowflake Semantic Views integrate seamlessly through a custom translation script that converts the dbt model to the snowflake view in the schema of its corresponding model.

Benefits

Single Source of Truth: Provides a consistent definition for key business metrics, enforcing a canonical representation of our most important metric and KPI definitions across the organization.

Foundation of Scalable Agent Architecture: Establishes foundations and guidance for declaring, storing and maintaining semantic metadata in the data platform.

Enforcement Data Consistency: dbt model and semantic metadata deployments are tightly coupled in a ci/cd process that respects their dependencies, ensuring consistency throughout the platform.

What this means for you

Our Semantic Layer Runbook  contains detailed guidance on how to declare, store and maintain dbt semantic models and how they are handled in our CI/CD.

To provision architecture for approved POC’s leveraging deployed semantic metadata in AI for BI tools raise a request using our  Data Platforms Service Ticket.

Build : dbt Semantic Layer CI/CD Support

Key Contributors:Jason Wang, Alisha Hussain & Anushka Soni (Aimpoint)

## Slide 24

What’s New

Iceberg support for analytics projects running dbt v1.11.

Analytics repos are migrating to Apache Iceberg on the Snowflake Managed Iceberg Catalog, setting the foundations for transitioning a monolithic data warehousing environment to an open, modern, high-performance data lakehouse ecosystem.

This V2 architecture enables us to materialize and manage Iceberg tables seamlessly using our established dbt-common CI/CD deployment workflows.

Upon request, Snowflake managed Iceberg Tables can be synchronized with External Tables in BigQuery, seamlessly making data available in both platforms.

Benefits

Foundations for Multi Engine Access - By using the Snowflake Native Catalog, you can transform data using dbt and Snowflake while allowing external engines like Spark , Trino, Bigquery and more to read the same files, allowing us to more readily leverage the right tool for a given data case.

Interoperability - Real-Time BQ Synchronization - Snowflake automatically manages the Iceberg metadata, ensuring that any data additions or modifications are reflected in BigQuery in real-time.

What this means for you

You can refer to the detailed Iceberg Migration Guide here to migrate to Iceberg.

To begin provisioning BigQuery Sync Integration for you domain raise a request using our  Data Platforms Service Ticket.

Build : Iceberg Native Spicy Mint Hub Layer

Key Contributors: Tessema Michael, Othniel Alexander, Jake Bumgarner (KPMG)

_Notes:_ → add catalog.yml.
→  edit the project.yaml with iceberg configurations
→ Connect with Data Platform for BQ Sync infrastructure
→ MUST REDEPLOY ALL MODELS

## Slide 25

What’s New

Centralized Integrity Check Schema :We are introducing a dedicated REFERENTIAL_INTEGRITY schema within the OPS_CUR database which hosts approved, single-column views (following the V_ID_[DOMAIN]_[TABLE] convention) that allow teams to reference key IDs like Material ID or Customer ID without accessing the full sensitive curated layer of another domain.

Standardized Request Framework: We have established a formal process for Analytics Engineers to request new ID exposures, requiring a documented business reason and Data Platform team approval.

Benefits

Architectural Compliance: Enables critical cross-domain joins and validations while strictly adhering to the Spicy Mint principle of preventing direct curated-layer access between domains.

Enhanced Security & Governance: Provides a governed path for ID lookups that ensures no PII or sensitive attributes are exposed, while maintaining strict column-level permissioning.

What this means for you

You can refer to the Centralized Integrity Checks Usage Guide to understand the process for creation of a view in the REFERENTIAL_INTEGRITY schema which essentially requires you to raise a new PR in the Ops repo for creating the view.

Build : Centralized integrity check schema for cross domain access

Key Contributors: Anushka Nema, Shyam Menon

## Slide 26

What’s New

We have integrated a step to programmatically inject metadata into queries as part of our CI/CD pipelines.

Your repo’s dbt_project.yml file is edited dynamically during deployment to append the text of every query with a payload of rich metadata that can help with not only smoother debugging, but platform analytics as well.

Benefits

Helps Categorizes Spend: Breaks down Snowflake costs by dbt project, target , materialization and resource type and other rich metadata.

Deep-Dive Debugging: Makes finding problematic models easier to find and nominate for more focused, high leverage optimization.

Fuels SELECT Platform Integration: Add run and cost metadata to all queries giving more visibility to the cost and context of a many runs of a models via the SELECT.dev platform.

What this means for you

You can aggregate credit consumption and execution time by specific dbt models and projects.

Build : Upgraded Query Comments

Key Contributors:Sanil Varghese

## Slide 27

What’s New

We have implemented a systematic metadata tagging framework across our Snowflake environment. This ensures all Databases, Schemas, and Models are automatically associated with standardized metadata upon creation.

Every data asset is now tagged across five key dimensions: Domain (e.g., Supply Chain, Finance), Division (e.g., North America, EMEA), Subdomain, Layer (Staging, Intermediate, Marts), and Database Layer (Curated or Consumption).

Benefits

Granular Cost Attribution: By tagging assets by Domain and Division, we can now generate precise chargeback reports. This allows leadership to see exactly how Snowflake credits are being utilized by specific business units.

Enhanced Data Discovery: Data consumers can now filter the account usage views by Layer or Domain,making it significantly faster to identify the right datasets for their specific analysis.

Improved Governance & Compliance:  The teams can more easily apply data access controls based on the sensitivity and purpose of the data.

What this means for you

You can start leveraging these tags to accelerate data discovery by filtering for Marts or Curated layers and to streamline security by replacing hard-coded logic with dynamic, tag-based Row Access Policies.

Keep on the lookout for tagging enhancements in future releases. We intend to make data product and data source (i.e. tags for consumption and raw data, respectively) available in the platform in a similar fashion.

Build : Metadata Tags in snowflake

Key Contributors: Atul Sharma (KPMG), Tanvi Bhagwat, Sagar Raythatha

## Slide 28

What’s New

Access management will  be streamlined  by replacing manual PRs with a seamless Freshservice request form for Viewer, Developer and Admin roles in Snowflake V2 Architecture.

Approved requests now trigger instant Okta push-group synchronization with Snowflake Roles, accelerating onboarding and eliminating administrative bottlenecks.

Benefits

Streamlined  access management: routing access requests to domain-specific approvers reduces friction and bottlenecks by eliminating the handoffs between domain and data platform teams in the process of routine data access requests.

Domain Level Automonomy for requests: Gives domains leader authority to approve and provision access to their domain without intervention from Data Platforms, empower domain leaders and saving coordination times and shortening time to platform onboarding.

What this means for you

Access to the V2 Platform can be requested via our new V2 Access Form on Fresh Service.

Find the form and detailed guidance on the end to end process in  our V2 Role Access Usage Guide

The Platform Team are default approvers for all domains. As explained in the Usage Guide, Domain leads are encouraged to add their desired delegates to this sheet to enroll routing of Developer and Viewer request to them as opposed to the Platforms Team.

Docs : Freshservice-okta Usage Guide

Key Contributors: Rohit Desai, Manan Gupta

## Slide 29

What’s New

Expanded Feature Support: Workflows now natively support datasets for data-aware scheduling, as well as full refresh DAG configurations.

New Standardized Task-Level Parameters: New specific keys for dbt actions, such as bash_command (run, test, snapshot), selector (node selection), and database (curated vs. consumption) are now used.

Clear Guidance on YAML-Based DAG Definition: This guide explains how Instead of writing boilerplate Python code or manually managing Airflow operators, users define workflows using structured .yaml files.

Benefits

Rapid Deployment: Engineers can move from a blank configuration to a functional DAG with clarity, without writing any custom Python code.

Optimized Orchestration: Support for datasets enables smarter, event-driven pipelines, while full refreshes ensure greater control over how and when datasets are rebuilt.

Standardization and governance: Ensures all dbt workflows follow the same execution patterns across Domains (CDO, Finance, etc.)

What this means for you

Find the Developer Usage Guide, complete with implementation details, troubleshooting steps and examples here.

Docs : Dag factory Usage Guide

Key Contributors: Manan Gupta, Othniel Alexander,

## Slide 30

What’s New

SAP Secure Views Automation is a framework used to expose raw SAP data directly into domain teams’ staging layer.

This provides a consistent interface for teams to query SAP data without needing to source them as base layer models across subsystems and combine them in a staging layer nor needing to understand the complexities of the replication process.

Each table is mapped to a specific domain, and upon request, will be deployed that domain’s  raw database as one table harmonized and pre-unioned across all its source systems.

Benefits

Fully Standardized SAP Staging Layer: Increased data consistency through providing SAP data as a service rendered to domain teams, giving us more control over how and where SAP data is surfaced in Snowflake.

Increased Efficiency for Analytics Engineering Work: Increased efficiency by eliminating the current manual, time-consuming process  of creating base and staging layers for sap tables.

What this means for you

You can refer to the usage guide to understand the end of end  process for creation of a  secure view.

Docs : Secure views Usage Guide

Key Contributors: Joe Gordon, Tanvi Bhagwat, RJ Yawger

## Slide 31

What’s New

The general purpose DEVELOPER_WH will be decommissioned through the end of this year.

We will start the process of communicating next steps on this decommissioning through the beginning of Q3.

Benefits

Crowding workflows in the DEVELOPER_WH causes bottlenecks and queuing, especially at peak times.

Unfettered access to DEVELOPER_WH obfuscates cost attribution and discourages prudence in selecting the appropriate compute resource for the given scenario.

What this means for you

This decommissioning will require workflows, pipelines, dashboards and the like to be updated with appropriate domain compute resources.

Keep on the lookout for follow ups instructions and notifications about actions that will be taken or need to be taken to smoothly transition compute usage off of the DEVELOPER_WH.

Announcement: DEVELOPER_WH Deprecation

Key Contributors: Gaurav Tungare, Kevin Dukelow, RJ Yawger

## Slide 32

Data Visualization

## Slide 33

Summary

Colgate-Palmolive uses an automated self-service system to manage Domo roles.

This automation replaces manual tickets, providing 24/7 instant access within 10 seconds.

To preserve the 8,000 paid license limit, the system automatically downgrades inactive users to a "Social" role.

Details

Role Definitions: -> Social users are restricted from editing. -> Editors have full creation and dashboard management capabilities.

Inactivity Thresholds: Accounts are automatically downgraded to Social if inactive for: -> 45 days for CP Users.

-> 30 days for Business Partners.

Forward Action

Refer to this document for more information

Note: Do not reply to the Fresh Service ticket, as the process is fully automated and not monitored by the admin team.

Build: Domo Access Request (Role Upgrade and Downgrade)

Question or clarifications: Email domoadmins@colpal.com

## Slide 34

Summary

Domo environment optimization is critical to ensure data accuracy, clarity, system speed, and cost efficiency.

Regular cleanup prevents stale or "junk" data from impacting business decisions and dashboard performance.

Details

Defined key DOs, DON’Ts, and cleanup actions for following DOMO assets:

Cards

Dashboards & Apps

Accounts

Datasets

Beast modes.

Promoted Snowflake-based federated connections over replicated datasets.

Focused on reducing duplicate, stale, and unused content to improve system performance and governance.

Forward Action

Regularly audit and clean unused/test assets.

Migrate all replicated datasets to Snowflake federated connections

Refer to this document for more information

Doc: Domo Cleanup and Best Practices

Question or clarifications: Email domoadmins@colpal.com

## Slide 35

Summary

Centralized Governance: Establishes Freshservice as the exclusive portal for accessing production-grade Sigma assets, ensuring a “Single Source of Truth” for report discovery.

Tiered Ecosystem: Balances enterprise grade reliability for Domain/Divisional reports with the flexibility of localized, user driven Self-Service analysis.

Security Integration: Hardens the platform by strictly aligning Sigma access with underlying Snowflake Viewer roles and a Zero-Trust “No Link Sharing” policy

Details

Enterprise Reports: High stakes assets hosted in dedicated Domain/Division workspaces. These require mandatory Freshservice registration and receive full Data Platform team support.

Metadata Standards: Every report must including a standardized name, assigned business/technical owners, and a defined Sigma workspace path.

Forward Action

Refer to this document for more information

Ensure all current production reports are registered in the Freshservice Catalog and mapped to the correct Hybrid Workflow.

Inform all business users and stakeholders that Freshservice is now the only authorized entry point for requesting report access.

Note: Violation of the “Link-Only” distribution policy is a breach of platform security standards. Consistency in Freshservice registration is mandatory for platform auditability and support alignment.

Doc: Sigma Report Hosting Via Fresh Service

Question or clarifications: Email sigma_admins@colpal.com

## Slide 36

Summary

Established a governed framework for large-scale user rollouts (300+ users), moving away from manual, individual requests.

Standardized SLA, sets clear timelines and expectations for both Domain Leads (preparation) and the Sigma Admin team execution

Operational Security ensures that high-volume access grants are synchronized with Snowflake data permissions and corporate VPN/SSO requirements.

Details

Governance & Prerequisites: ->Threshold reserved for audience of 300+ new users to ensure rollout stability-> Requests must be submitted 5 business days prior to the launch date

-> Domain/Division leads must notify the target audience at least 5 days before the invite launch date

Forward Action

Refer to this document for more information

Use this SOP for all upcoming major report or application launches to ensure a seamless “Go-Live” experience.

Domain/Division Leads must audit their user lists for Snowflake role alignment before submitting bulk requests to the Admin team.

Note: Consistency in this process is mandatory for platform auditability, technical support, and alignment with enterprise security standards.

Doc: Sigma Standard for Bulk Onboarding

Question or clarifications: Email sigma_admins@colpal.com

## Slide 37

Summary

New homepage centralizes access to key Sigma resources for all users.

It serves as an intuitive entry point, consolidating updates and essential information.

The page includes an integrated Gemini chat assistant for common FAQ support, as well as a highly requested Utilization dashboard

Details

The new centralized homepage is designed to streamline access to announcements, learning, support, Sigma roles, and connections.

The page features tabs for Home, Learning, Connections, Roles, Best Practices, Design Review, Support, and Utilization.

The linked Gemini chat assistant delivers 24/7 technical assistance, eliminating wait times for queries on topics like onboarding and troubleshooting.

Forward Action

You can access the NEW Sigma Homepage by opening Sigma and logging in, or by visiting this link.

Any additional questions may be sent to Sigma Admins.

Build: Sigma Homepage

Question or clarifications: Email sigma_admins@colpal.com

## Slide 38

Build: Sigma Homepage - Utilization

Summary

The Utilization dashboard offers essential insights into Sigma platform usage.

It allows filtering data by users, teams, documents, and report activities.

This feature enhances visibility into member and document-level activities.

Details

The dashboard includes high-level views like the Users and Team Table.

Specific views track both Teams and Members Activities for performance monitoring.

It provides granular views for Document, Connection User, Report, and User Activities.

Forward Action

You can access the Sigma Utilization Dashboard by opening Sigma and logging in, then clicking on the Utilization tab of the Homepage, or by visiting this link.

Any additional questions may be sent to Sigma Admins.

Question or clarifications: Email sigma_admins@colpal.com

## Slide 39

Build: Sigma Homepage - Support Assistant

Summary

The CP Sigma Support Agent provides 24/7 technical assistance for common Sigma FAQs.

Built using Notebook LLM, it sources information from internal Sigma standards and policies that were previously released during prior Spicy Mint versions and formalized on the Sigma Homepage.

This is a great resource for users, especially across all time zones, eliminating wait times.

Details

It is a great place to go to for common FAQs related to Sigma, covering onboarding, access, and troubleshooting.

The assistant delivers immediate, end-to-end guidance from initial platform access to advanced data modeling.

Forward Action

You can access the Sigma Utilization Dashboard by opening Sigma and logging in, then scrolling down and clicking on the CP Sigma Support Assistant Interaction button, or by visiting this direct link.

Any additional questions may be sent to Sigma Admins.

Question or clarifications: Email sigma_admins@colpal.com

## Slide 40

Summary

Sigma Workbooks provide a collaborative, visual environment for everything from ad-hoc data exploration to enterprise-grade BI reporting

Governed Lifecycle in the development and management through a structured transition from temporary explorations to private drafts and final “Version of Record” publications

Role based execution access and creation capabilities are strictly define by user roles (Connection Manager,Analyst,Explorer) to maintain data security and platform integrity

Details

Workbook Lifecycle Management: To keep the organization’s workspace clean and secure, user must understand the three states: Exploration, Draft and Published.

Design & Visualization Standards: Choosing the correct chart type is essential for digestible narratives such as KPI Chart, Line Chart, Sankey/Funnel and Map

Forward Action

Refer to this document for more information

Publishing Discipline ensure all developers transition workbooks to the “Published” state once validated to ensure stakeholders are viewing the correct version.

Note: Consistency in workbook creation and visualization selection is mandatory to ensure real-time insights remain actionable and accessible across the entire enterprise.

Doc: Sigma Best Practices for Creating Workbook

Question or clarifications: Email sigma_admins@colpal.com

## Slide 41

Summary

SDLC integration with a version control framework  for Sigma rules, data model, workbooks to mirror professional software development lifecycles.

Provides a clear, permanent record of modifications to ensure every changes is traceable back to a specific window

Aligns Sigma development with CP enterprise change management and audit requirements.

Details

Version Tag Structure: -> Include environment where relevant (DEV - UAT- PROD) are defined-> Ensure tags match official change records

Tagging in Sigma:

-> Tags must be included in data sources and workbook and its description

-> Include the tag in any relevant folder or datasource description when changes are released.

Forward Action

Refer to this document for more information

Ensure each new Sigma release has its corresponding version tags

Note: Ad-hoc or free-text labels are strictly prohibited. Consistency in version tagging is a mandatory requirement for platform auditability, support, and change management alignment

Doc: Sigma Version Tagging Best Practices

Question or clarifications: Email sigma_admins@colpal.com

## Slide 42

Summary

Hierarchical Architecture: Aligns Sigma workspace with the CP data Domain Hierarchy, serving as the primary unit for categorizing documents by functional domain or division.

Additive & Inherited Permissions: Implements a downward-inheritance model where baseline access is set at the workspace level, and elevated permissions are added specifically at folder or document levels.

Lifecycle Governance: Enforce environment integrity through a standardized Dev-QA-Prod split, ensuring that only validated, “Badge” content reach the end-user production environment.

Details

Lifecycle Management (The Environment Split): To maintain a clean and governed production space, projects must follow this progression:-> Dev (Development) Initial builds and drafts; owned by report authors.-> QA (UAT) Testing and stakeholder validation; owned by developers and business owners

-> Prod (Production) Live, approved reports; restricted to admins and designated domain / division workspace managers.

Forward Action

Refer to this document for more information

Audit existing workspace to ensure they mirror the CP Data Domain Hierarchy and the standardized Dev-QA-Prod folder structure.

Note: Maintaining environment integrity is a critical governance rule. Direct link sharing as a primary access method is prohibited; all access must be managed through the established workspace and folder permission models.

Doc: Sigma Workspace & Folder Management

Question or clarifications: Email sigma_admins@colpal.com

## Slide 43

Summary

Strategic Architectural Shift: Sigma is transitioning its primary modeling object to Data Models, establishing them as the Future Standard for scalable data architecture and complex, many-to-one join logic (Star Schema), while Datasets are phased out.

Single Source of Truth: Centralizing logic within Data Models or Datasets creates a single source of truth; any updates to the parent object are automatically reflected in all dependent Workbooks, ensuring metric consistency across the organization.

Data Team Ownership: Data Models and Datasets are designed to be created by Data Teams (Sigma Admins or Connection Managers) to provide centralized, reusable, and shareable data definitions for business user exploration.

Details

Embed Calculations: Ensure metric consistency by creating calculated columns (like Revenue or COGS) directly within the Data Model/Dataset, so analysts do not need to repeat common calculations in their workbooks.

Use Badges for Governance: Add Endorsed, Warning, or Deprecated badges to Datasets to clearly indicate content quality and status to all organization members.

Forward Action

Refer to this document for more information

Any additional questions may be sent to Sigma Admins.

Doc: Sigma Data Processing Best Practices

Question or clarifications: Email sigma_admins@colpal.com

## Slide 44

Summary

Sigma is a powerful analytics tool for ad hoc analysis, data exploration, building enterprise-grade analytics, developing apps, and embedding analytics into products.

The core components of a Sigma organization include Data Sources (which connect to data platforms like Snowflake but do not store the data itself), Data Models/Datasets (curated data built for reuse), and Workbooks (used to display analysis, similar to BI dashboards).

Analysis is primarily conducted in Workbooks using elements (data, UI, control, and layout), and tables function at the column level for scalability, supporting grouping columns for advanced aggregate calculations.

Details

Column-based calculation: Unlike traditional spreadsheet tools that use a per-cell basis, Sigma manages data at the column level, meaning calculations and formatting changes apply to every cell in a column, which scales better for large amounts of data.

Note: Support for uploaded .csv files is not in alignment with Data Platform strategy.

It is more efficient to create and reuse data models or datasets for multiple workbooks than to continually start from raw data and rebuild modifications. Workbooks also support parent-child element relationships, where one element can serve as a data source for another.

Forward Action

Refer to this document for more information

Any additional questions may be sent to Sigma Admins.

Doc: Introduction To Sigma

Question or clarifications: Email sigma_admins@colpal.com

## Slide 45

Summary

Access is managed through the Team to ensure scalability and avoid orphaned content. Workspaces should maintain a 1-to-1 relationship with a specific domain/division Team, which automatically grants the default "Can view" permission.

For granular control, non-personalized content should be organized into Project folders within a workspace and shared with the relevant Domain/Division team using one of four permission types: Can View, Can Contribute, Can Explore, or Can Manage.

Permissions and asset continuity are governed by a hierarchy of roles (Organization Admins, Workspace/Folder Managers, and Document Owners); ownership is protected by rules such as automatic transfer to a designated Sigma Admin upon owner deactivation.

Details

General Sharing is Prohibited: The use of “Allow general sharing by link” is strictly prohibited for non-personal content, and all access must be managed solely via Team membership.

Elimination of Production Edits: The introduction of version tagging will eliminate edits in Production environments, meaning edits to a dataset or data model will be restricted to authorized users in Dev or Test.

Forward Action

Refer to this document for more information

Any additional questions may be sent to Sigma Admins.

Doc: Sigma Best Practices for Sharing Content

Question or clarifications: Email sigma_admins@colpal.com

## Slide 46

Thank you!

## Slide 47

Summary

Data Platforms issue intake has shifted to a 3-tier model.

Benefits

…

…

What this means for you

Announcement : Solutions Architecture Support Strategy

## Slide 48

What’s New

Benefits

…

…

What this means for you

Docs :

## Slide 49

Docs : Google Drive Updates

## Slide 50

Docs : Certified and Cross Domain Tagging

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-6-release-deck__image39.png](../assets/spicy-mint-6-release-deck__image39.png)
- [spicy-mint-6-release-deck__image81.png](../assets/spicy-mint-6-release-deck__image81.png)
- [spicy-mint-6-release-deck__image63.png](../assets/spicy-mint-6-release-deck__image63.png)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-6-release-deck__image65.png](../assets/spicy-mint-6-release-deck__image65.png)
- [spicy-mint-6-release-deck__image55.png](../assets/spicy-mint-6-release-deck__image55.png)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-6-release-deck__image73.png](../assets/spicy-mint-6-release-deck__image73.png)
- [spicy-mint-6-release-deck__image30.png](../assets/spicy-mint-6-release-deck__image30.png)
- [spicy-mint-6-release-deck__image47.png](../assets/spicy-mint-6-release-deck__image47.png)
- [spicy-mint-6-release-deck__image40.png](../assets/spicy-mint-6-release-deck__image40.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)
- [spicy-mint-6-release-deck__image53.png](../assets/spicy-mint-6-release-deck__image53.png)
- [spicy-mint-6-release-deck__image67.png](../assets/spicy-mint-6-release-deck__image67.png)
- [spicy-mint-6-release-deck__image37.png](../assets/spicy-mint-6-release-deck__image37.png)
- [spicy-mint-6-release-deck__image71.png](../assets/spicy-mint-6-release-deck__image71.png)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)
- [spicy-mint-6-release-deck__image49.png](../assets/spicy-mint-6-release-deck__image49.png)
- [spicy-mint-6-release-deck__image51.png](../assets/spicy-mint-6-release-deck__image51.png)
- [spicy-mint-6-release-deck__image69.png](../assets/spicy-mint-6-release-deck__image69.png)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-6-release-deck__image77.png](../assets/spicy-mint-6-release-deck__image77.png)
- [spicy-mint-6-release-deck__image60.png](../assets/spicy-mint-6-release-deck__image60.png)
- [spicy-mint-6-release-deck__image58.png](../assets/spicy-mint-6-release-deck__image58.png)
- [spicy-mint-6-release-deck__image28.png](../assets/spicy-mint-6-release-deck__image28.png)
- [spicy-mint-6-release-deck__image75.png](../assets/spicy-mint-6-release-deck__image75.png)
- [spicy-mint-6-release-deck__image64.png](../assets/spicy-mint-6-release-deck__image64.png)
- [spicy-mint-6-release-deck__image72.png](../assets/spicy-mint-6-release-deck__image72.png)
- [spicy-mint-6-release-deck__image82.png](../assets/spicy-mint-6-release-deck__image82.png)
- [spicy-mint-6-release-deck__image46.png](../assets/spicy-mint-6-release-deck__image46.png)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-6-release-deck__image70.png](../assets/spicy-mint-6-release-deck__image70.png)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-3-release-deck__image43.jpg](../assets/spicy-mint-3-release-deck__image43.jpg)
- [spicy-mint-6-release-deck__image62.jpg](../assets/spicy-mint-6-release-deck__image62.jpg)
- [spicy-mint-6-release-deck__image54.png](../assets/spicy-mint-6-release-deck__image54.png)
- [spicy-mint-6-release-deck__image36.png](../assets/spicy-mint-6-release-deck__image36.png)
- [spicy-mint-6-release-deck__image66.png](../assets/spicy-mint-6-release-deck__image66.png)
- [spicy-mint-6-release-deck__image79.png](../assets/spicy-mint-6-release-deck__image79.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-6-release-deck__image85.png](../assets/spicy-mint-6-release-deck__image85.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-6-release-deck__image78.png](../assets/spicy-mint-6-release-deck__image78.png)
- [spicy-mint-6-release-deck__image50.png](../assets/spicy-mint-6-release-deck__image50.png)
- [spicy-mint-6-release-deck__image52.png](../assets/spicy-mint-6-release-deck__image52.png)
- [spicy-mint-6-release-deck__image33.png](../assets/spicy-mint-6-release-deck__image33.png)
- [spicy-mint-6-release-deck__image68.png](../assets/spicy-mint-6-release-deck__image68.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-6-release-deck__image61.png](../assets/spicy-mint-6-release-deck__image61.png)
- [spicy-mint-6-release-deck__image31.png](../assets/spicy-mint-6-release-deck__image31.png)
- [spicy-mint-6-release-deck__image74.png](../assets/spicy-mint-6-release-deck__image74.png)
- [spicy-mint-6-release-deck__image76.png](../assets/spicy-mint-6-release-deck__image76.png)
- [spicy-mint-6-release-deck__image44.png](../assets/spicy-mint-6-release-deck__image44.png)
- [spicy-mint-6-release-deck__image80.png](../assets/spicy-mint-6-release-deck__image80.png)

# External links found in the source

- https://docs.google.com/presentation/d/1U7OHonUilIWMCWAjV1YJoyTcJc5J8L40JEClM0iRIWo/edit?slide=id.g336650bd85a_0_25#slide=id.g336650bd85a_0_25
- https://docs.google.com/presentation/d/160mLgoLJASy_awwwnSMuSE3z9OCwObmr79U6WwqRyxs/edit?slide=id.g36dd931d490_1_0#slide=id.g36dd931d490_1_0
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40819428
- https://docs.google.com/presentation/u/0/d/18Ql6EBjzhC6YpFcad_8nrD3H8-O1YNxZvyXc2l9gtdg/edit
- https://docs.google.com/presentation/u/0/d/1us2Q1eVfQS-pvJdD09Dd19kpsZiUw-vecjZwzlAdK5A/edit
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40747235
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40770126
- https://github.com/colpal/analytics-md/pull/726#issuecomment-4490864209
- https://github.com/colpal/analytics-md/pull/727#issuecomment-4499798198
- https://github.com/colpal/actions-dp-review-assistant
- https://docs.google.com/document/d/1rQwMgUB0nlCbAx-0lYHZDDlOH-17pphKiFlhqCZox6M/edit?tab=t.0
- https://cp9.atlassian.net/jira/software/c/projects/DD/form/920?atlOrigin=eyJpIjoiNmJjYWVmNGUyMTUyNDU4NDkzYjgyNWEyOTAzMDdlZTMiLCJwIjoiaiJ9
- https://docs.google.com/document/d/1XceAFA3Bt6v-ETCDKS4wWAsWzAxWrJmI3jcLLiSjaWo/view?tab=t.0
- https://github.com/colpal/airflow/blob/main/.github/workflows/user-permissions-cleaner.yaml
- https://docs.google.com/document/d/1Mp6BU9F8tSM1_v18GpCzaliGzjM-8WXib4St8m2rQZo/edit?tab=t.0#heading=h.nk2pt5jiqac
- https://github.com/colpal/airflow/tree/main/tools/emails#clean_inactive_user_emailspy
- https://github.com/colpal/MST-branching#mst-branching
- https://docs.google.com/document/d/1aKLn32Ua4XB764E6CfV5GiReLt93s8T-ok4AESfPmMo/edit?tab=t.0#heading=h.272s5od4pkz9
- https://docs.cloud.google.com/pubsub/docs/overview
- https://github.com/colpal/airflow-containers/tree/master/containers/pubsub_dataset#branching-approach
- https://github.com/colpal/airflow-containers/tree/master/containers/pubsub_trigger#pubsub-trigger-container
- https://github.com/colpal/airflow-containers/tree/master/containers/pubsub_trigger_v2#pubsub_trigger_v2-container
- https://github.com/colpal/airflow-containers/tree/master/containers/pubsub_dataset#pubsub-dataset-container
- https://docs.astral.sh/uv/#highlights
- https://github.com/colpal/analytics-ex/tree/master/containers/uv_sample#uv-sample
- https://docs.astral.sh/uv/#uv
- https://github.com/colpal/airflow-containers
- https://console.cloud.google.com/bigquery?referrer=search&project=cp-gis-prod-okta&ws=!1m5!1m4!4m3!1scp-gis-prod-okta!2scolpal_com!3sgroups
- https://console.cloud.google.com/bigquery?referrer=search&project=cp-gis-prod-okta&ws=!1m10!1m4!4m3!1scp-gis-prod-okta!2scolpal_com!3sgroups!1m4!4m3!1scp-gis-prod-okta!2scp_okta_com!3susers
- https://workspaceupdates.googleblog.com/2020/08/use-service-accounts-google-groups-without-domain-wide-delegation.html
- https://console.cloud.google.com/bigquery?referrer=search&project=cp-gis-prod-okta&ws=!1m10!1m4!4m3!1scp-gis-prod-okta!2scolpal_com!3sgroups!1m4!4m3!1scp-gis-prod-okta!2saggregated_emails!3sokta_users_and_google_groups
- https://github.com/colpal/cpsec-airflow-dags/blob/main/dags/README.md#dags
- https://docs.google.com/document/u/0/d/1o3n3L2f136gytFbQbXk5zKpT-y5srRXrrE5QB8ey9z8/edit
- https://contacts.google.com/anushka_nema@colpal.com
- https://contacts.google.com/othniel_alexander@colpal.com
- https://contacts.google.com/bp_anjietha_khanna@colpal.com
- https://docs.google.com/document/d/1GW7k0a3BBN2txpzU4avmxq3R3dK0uyNXiFb8oK0-FMc/edit?tab=t.nacakzzhwdmp
- https://contacts.google.com/tanvi_bhagwat@colpal.com
- https://contacts.google.com/dinesh_rupchandani@colpal.com
- https://contacts.google.com/person/112798101814373005965
- https://docs.google.com/document/d/1Rb59GiNDCcpjjsJG3suRw3R8b0fBSwqPzoHH72V4nHM/edit?tab=t.0
- https://contacts.google.com/bp_alisha_husain@colpal.com
- https://cp9.atlassian.net/jira/software/c/projects/DPB/form/986
- https://contacts.google.com/jason_wang@colpal.com
- https://contacts.google.com/bp_jake_bumgarner@colpal.com
- https://docs.google.com/document/d/1qPycTQbPfmQ-WdNZWBst0DXVa73LcW-kyHOQVNXWZ18/edit?tab=t.ajdi3n25e7ps
- https://contacts.google.com/tessema_michael@colpal.com
- https://docs.google.com/document/d/1BNwm3iKe0IZTjwtIGE3NHAYq-LYxpTchTauJCfMINOg/edit?tab=t.0
- https://contacts.google.com/Shyam_menon@colpal.com
- https://contacts.google.com/sanil_varghese@colpal.com
- … and 25 more

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-6-release-deck__image39.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image81.png

Sigma User Detail table listing 13 admin users (@colpal.com), active licenses, active in last 90 days True, kind internal, not deactivated; Updated at Utc uniformly 2026-05-18 20:16:03. Partial charts above show users per team/domain and queries last 90 days (top deepak_edake@colpal.com 24,466). Footer shows 13 rows, 9 columns. Admin utilization view for Sigma power users.

## spicy-mint-6-release-deck__image63.png

Web UI section for CP Sigma FAQ Assistant with a feedback link Have feedback or suggestions? Let us know here. Heading Need Help? Ask the CP Sigma Support Assistant introduces the CP Sigma Admin Assistant for 24/7 automated guidance aligned to CP Data Platform Strategy and CP BI strategy (workbook mastering, role upgrades). A large blue button reads Click Me for Interactions. Teal header bar labels CP Sigma FAQ Assistant.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-6-release-deck__image65.png

Snowflake SQL worksheet under role ANALYTICS_CDO_DEVELOPER and warehouse CDO_ANALYSIS_SMALL querying SNOWFLAKE.ACCOUNT_USAGE.TAG_REFERENCES_WITH_LINEAGE for tag OPS_CUR.TAGS.LAYER. Filters require TAG_VALUE = MARTS, DOMAIN = TABLE, OBJECT_DATABASE LIKE FIN_%, OBJECT_DELETED IS NULL. Results show 94 rows with columns including TAG_DATABASE OPS_CUR, TAG_NAME LAYER, TAG_VALUE MARTS, and financial object databases/schemas such as FIN_CON and FIN_CUR. The example supports governance queries to find MARTS-tagged tables in FIN databases.

## spicy-mint-6-release-deck__image55.png

Screenshot labeled Step 3 Verification (Airflow UI) showing an Apache Airflow Graph view for a DAG whose tasks run in parallel and then merge. The graph has nodes mrt_folder1, mrt_folder2, and mrt_folder3 feeding into a shared downstream task mrt_folder, all outlined in green for success. A small overlay lists related DAGs with color-coded statuses, including mart_folder (green success) and etias_daily (red fail). A green status timeline bar at the top reinforces that the run completed successfully. The slide illustrates using the Airflow UI to confirm DAG structure and task outcomes after deployment.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-6-release-deck__image73.png

Before (left) vertical pipeline across PSA_PROD, SAP_RAW, and MD_RAW databases/schemas (S4_HU_LO, ECC_CA_LO, SAP_CAP, SAP_LAP, SAP) each containing MART objects. After (right) two-tier architecture: SAP_RAW layer with MARA and MART secure views (lock icon) feeding MD_RAW.SAP with MARA and MAKT in stacked cards. Red arrow marks secure view linkage replacing the longer four-step chain. Depicts consolidation and secure-view pattern between raw SAP and master-data layers.

## spicy-mint-6-release-deck__image30.png

Duplicate-style Spicy Mint 5 release graphic: CP COLGATE-PALMOLIVE, “SPICY MINT 5,” “DATA PLATFORM RELEASE,” “Q1 2026,” mint/chili, laptop, DB-to-cloud, orange circuit motif on dark blue.

## spicy-mint-6-release-deck__image47.png

Two github-actions PR comments. “Airflow Containers” table: cloudsql_to_gcs and load_from_query images at us-east4-docker.pkg.dev/.../airflow-containers/...:2309. Second comment: no DAGs use cloudsql_to_gcs in colpal org; load_from_query used by cp-saa-external-sales DAGs scheduled_query_builder and template_file, and cpsec-airflow-dags join_okta_users_and_google_groups.

## spicy-mint-6-release-deck__image40.png

Cover slide matching Airflow standards doc: title “Data Engineering & Analytical Engineering Airflow Standards & Best Practices,” “Spicy Mint Q2 2026,” released May 20, 2026, last updated May 15, 2026. Airflow, GitHub, and red dot-column logos; Colgate data platforms footer.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

## spicy-mint-6-release-deck__image53.png

Workflow step labeled “STEP 1: CONFIGURATION (YAML).” Document shows sample Airflow DAG YAML: dag_id atlas_daily, schedule_interval "0 2 * * *", tasks with selector tag hourly. Network/binary motifs behind; green checkmark; arrow points right to next step.

## spicy-mint-6-release-deck__image67.png

Dark-mode CP Sigma Support Assistant chat dated Monday April 13; user asks How can I get into Sigma. Assistant replies to request access via Freshservice Service Catalog, then after approval connect to CP VPN (message truncates with scroll arrow). Header shows origami-style logo and 0 sources Feb 5, 2026 metadata. Bottom input reads Ask a question or create something. Demonstrates self-service onboarding guidance from the FAQ assistant.

## spicy-mint-6-release-deck__image37.png

GitHub PR comment “Spicy Mint Review” from github-actions: AI review of 32 changed files reports 10 errors and 1 finding; disclaimer that AI output needs skepticism. Highlights: incomplete base-layer setup (missing metadata, calculations in raw-to-curated base models); redundant view materialization in staging. Table under “dbt Folder Structure and File Placement” lists FS-002 errors—missing metadata/sources.yml in base_sap_cap, base_sap_ccp, base_sap_hup folders per Analytics Engineering Handbook.

## spicy-mint-6-release-deck__image71.png

Sigma Share Folder modal with blue info box Sharing and OAuth warning that viewers see data per their warehouse permissions and may get errors if access differs. Search for members and teams; Sigma Admin (Team) listed with Permission dropdown open showing Can view, Can explore, Can contribute, Can manage (manage selected). Illustrates folder-level permissions versus underlying Snowflake row/column security.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image49.png

Platform architecture in three columns: Load, Transform, Tooling. Load: external sources → Airflow on k8s → LAKEHOUSE BUCKET GCP + Open Catalog (catalog/namespace/tables); Snowflake compute with CATALOG INTEGRATION (OAuth), external volume, database/schema/tables. Transform: Curated and Consumption layers with Open Catalog ↔ Snowflake sync (SF_SA for GCP), lakehouse read/write; vertical “semantic layer” bar. Tooling: Visualization, ML, AI layers. Security icons: SOC_PRINCIPAL, SOC_PROLE, SOC_C_ROLES, SOC_SA for GCP on writes and sync.

## spicy-mint-6-release-deck__image51.png

Google BigQuery console for project cp-gis-prod-okta, dataset colpal_com, table groups—Schema tab. Fields: id (STRING, REQUIRED), email (STRING, REQUIRED), whoCanPostMessage (STRING, NULLABLE). Tabs include Details, Preview, Table Explorer; Query and Open in actions at top.

## spicy-mint-6-release-deck__image69.png

Process diagram Sigma Report Hosting via Freshservice: Governed Access Workflow with CP footer GOVERNED | SECURE | AUDITABLE | SSO-ENFORCED. Self-Service Reports are unsupported for ad-hoc analysis; Enterprise (Domain) Reports are fully supported but require mandatory Freshservice registration. Developer path is Dev to UAT (validation, version tagging) to Prod (domain workspace), then catalog listing with owner, tech team, and data role metadata. User access flows through Service Item Catalog, hybrid approval (business owner then technical validate), Okta SSO to Sigma Production, with zero-trust prohibition on direct Sigma link sharing.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image77.png

Flat illustration of two monitors facing each other with arms exchanging folders: orange folder with bar chart sent left-to-right, yellow folder with gears sent right-to-left, with bidirectional arrows. Light blue background; no labels beyond implied data exchange. Visual metaphor for peer-to-peer or system-to-system file and analytics sharing.

## spicy-mint-6-release-deck__image60.png

Snowflake Query Details for query ID 01c4d7d6-0009-6432-003e-850246ddb1a7 running on warehouse FIN_ELT_X-SMALL under role FIN_ELT_CUR. Status is Running with an 18s duration bar; client is PythonConnector 3.18.0, warehouse size X-Small, session id shown. SQL text is CALL OPS_CUR.UTIL_COMMON.GRANT_CERTIFIED_READ_ACCESS() followed by a dbt JSON comment block (dbt 1.9.0, project analytics_fin, target FIN_CUR.PUBLIC, invocation and run_started_at 2026-05-20). An Analyze with Cortex Code button appears in the header. The slide shows post-model-run privilege automation invoked from a dbt job.

## spicy-mint-6-release-deck__image58.png

Snowflake catalog UI for table FIN_CUR.INT_COMMFIN_PNL.INT_PLAN_COLGATE owned by FIN_ELT_CUR, showing about 5.7M rows and 76.8MB, last updated two weeks ago. The Table Details tab is open with a CREATE OR REPLACE TABLE DDL snippet listing columns DATE, VERSION, ACCOUNT, and SALESORG with types and column comments. Tags at the bottom include DATABASE_LAYER | CUR, DOMAIN | FIN, and LAYER | INTERMEDIATE. Other tabs visible are Columns, Data Preview, Copy History, Data Quality, and Lineage. The image documents governed financial intermediate-layer table metadata in Snowflake.

## spicy-mint-6-release-deck__image28.png

Colgate-Palmolive banner “SPICY MINT 6” / “DATA PLATFORM RELEASE” / “Q2 2026” on purple circuit-board background with mint and chili, laptop with code, database-to-cloud icon.

## spicy-mint-6-release-deck__image75.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image64.png

Full Sigma portal home for Colgate data platforms with nav tabs Home, Learning, Connections, Roles, Best Practices, Design Review, Support, Utilization and contact sigma_admins@colpal.com. Tagline From Data to Decisions in Seconds sits under the Sigma logo with icon shortcuts for each nav area. Announcements cover Fresh Service for incidents/folder setup and a role retention policy (downgrade to Viewer after 90 days inactive; deactivate Viewers after 90 more days). Getting Started links include Colab, Mindspark onboarding course, Sigma website, YouTube, and Basic End User Guide. Bottom banner promotes the CP Sigma FAQ Assistant bot.

## spicy-mint-6-release-deck__image72.png

Infographic Best Practices for Creating Sigma Workbooks with CORE FRAMEWORK sections. Governed lifecycle Exploration to Draft to Published and roles Connection Manager, Analyst, Developer, Explorer. Workbook creation methods: from data source (Snowflake/dataset), from scratch, or via templates/duplication. Strategic visualization table maps business questions (KPI, trends, correlations, funnel, geospatial) to chart types. Design optimization flow ends in enhanced work quality; Forward Action checkboxes cover publish validated versions, adopt templates, and visualization audits.

## spicy-mint-6-release-deck__image82.png

Four-step Domo role upgrade flow from Social Role to Editor Colpal Role. Step 1 Submit Request via Fresh Service (Submit Domo Role Upgrade Ticket). Step 2 automated verification with verifying progress UI. Step 3 instant elevation: Social Role locked greyed capabilities vs Editor Colpal unlocked dashboard/dataset/card creation. Step 4 confirmation email and ticket resolved.

## spicy-mint-6-release-deck__image46.png

Horizontal flow “dbt SEMANTIC LAYER CI/CD WORKFLOW.” (1) Develop & commit: define metrics/semantics in dbt. (2) Create pull request triggers CI. (3) CI build bracket: Validate semantic structure; Run dbt core checks / semantic layer integration tests; Data semantic environments; PR database generates temporary semantic layer models. (4) Merge & deploy: automated deployment of semantic layer models and Snowflake semantic views. Blue arrows left to right.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image70.png

Before/after Snowflake warehouse diagram: deprecated single DEVELOPER_WH with many users causes bottlenecks, long queues, and obfuscated cost (question-mark cloud). Green TRANSITION/MIGRATION arrow leads to dedicated warehouses ETL_WH ($1,250 example), ANALYTICS_WH, and ADHOC_WH with direct compute targeting and clear cost charts per team. Labels contrast unfettered access and lack of prudence with prudence in resource selection (separate warehouses recommended). Footer action: create and assign dedicated warehouses.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-3-release-deck__image43.jpg

Decorative photograph of snow-covered mountains, trees, and a winding road under a bright overcast sky. No text or diagram content.

## spicy-mint-6-release-deck__image62.jpg

Conceptual before-and-after illustration of data cleansing: left side labeled Junk data shows scattered cubes and error marks; right side shows organized charts and KPI cards (Optimized Performance, Data Integrity, Streamlined Reporting). Flowing lines pass through a central glowing circular filter portal from messy inputs to structured analytics widgets. The metaphor supports messaging that platform cleanup improves performance, integrity, and reporting. No fine technical labels beyond the three card titles.

## spicy-mint-6-release-deck__image54.png

Snowflake cross-domain referential integrity diagram. Source Domain A (Finance): CURATED_SCHEMA dim_transactions with TRANSACTION_ID, CUSTOMER_ID [PK], AMOUNT, DATE—arrow from CUSTOMER_ID. Middle ops_cur REFERENTIAL_INTEGRITY view V_ID_FIN_CUST exposing CUSTOMER_ID. Lookup Domain B (Marketing): CURATED_SCHEMA MART_CAMPAIGN_ATTRIBUTION JOIN of MART_DATA with CUSTOMER_ID from integrity view.

## spicy-mint-6-release-deck__image36.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image66.png

Sigma Utilization dashboard (Last Refresh 2026-05-18) with KPI cards: Total Users 7,081; Active 4,825; Inactive 2,256; 68% active. Users and Team Table tab shows Top Teams by Membership Volume (e.g., SIGMA Global Supply Chain 3,147; SIGMA Global Finance 3,040) and Most Active Users last 90 days with emails and activity counts (e.g., sangmin_song@colpal.com 52,393). Filter Top N users on a team set to 20. The view is for monitoring adoption and heavy users across teams.

## spicy-mint-6-release-deck__image79.png

Sigma workbook Production Line Monitoring dashboard in edit mode with collaborators and DRAFT/Publish controls. Left panel configures Daily Performance combo chart (Day on X-axis; Downtime % and Target % on Y-axis; metrics include Date, Stops, Output, OEE, Quality). Main view shows Downtime 9.4% KPI, rejections donut (157 total), combo chart for May 2024 lines, and Daily Production Line Metrics table (Welding, Stamping, Paint Priming, etc.). Color picker open on Target % series with hex #F6BD16.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image85.png

Architecture comparison V1 vs V2 across analytical, warehousing, and storage layers. Both show cp dbt hub zone over cp snowflake; V1 storage is snowflake blackbox with simple dbt config materialized table; V2 storage is cp gcp iceberg with config adding table_format iceberg and external_volume domain_ext_vol. Same select from ref my_dbt_model in both code blocks. Illustrates move from proprietary storage to Iceberg on GCP with dbt config changes.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image78.png

Step 2 Auto-Deployment and Logic diagram: Validate YAML document with checkmark feeds DAG Factory cloud (variables.py parsing) connected to code output screen and funnel with gears below. Circuit-style lines link validation, factory, generated logic, and filtering. Explains automated DAG generation from validated YAML through a factory that parses variables.py.

## spicy-mint-6-release-deck__image50.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image52.png

Colgate-Palmolive infographic (header mentions automated Snowflake role access; body centers “DBT Version Upgrade Framework” with dbt logo). Circular H1/H2 cycle: Beta Testing Period (pilot errors/debug) → Stable Version Upgrade & Rollout (broad adoption; “Global Rollout Breaks” risk) → Deprecation of stale versions → Deletion/stale version removed. Left “What’s New”: twice-yearly process, central DBT-Core images to artifact registry, planned beta → rollout → deprecation. Right “Benefits”: fresh supported versions, pilot catches edge bugs, operational predictability. Okta and Snowflake logos in header.

## spicy-mint-6-release-deck__image33.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image68.png

Stock-style photo of hands on a laptop with a holographic overlay: central document icon, cloud sync arrows, and a network of folders and file nodes linked by lines. Cool blue tones suggest cloud document management and digital workflows. No readable UI text or specific product names. Supports generic themes of organized files, cloud integration, and data platform work.

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image61.png

Infographic titled Sigma Bulk User Onboarding SOP: Governed Access for Large-Scale Rollouts (300+) with CP branding. Step 1 Summary highlights Scalable Provisioning, Standardized SLA, and Operational Security. Step 2 Details split Preparation (Champion duties: 300+ users, T-5 day audience notice and Freshservice request, catalog listing) from Activation (VPN, invitation email, Okta SSO, default role and team) with a critical 5 business days only deadline and zero-trust separation of duties (sharing links prohibited). Step 3 Forward Action lists audit user lists, verify Snowflake roles, use SOP for launches, and follow internal guidelines.

## spicy-mint-6-release-deck__image31.png

Spicy Mint 4 release graphic: CP COLGATE-PALMOLIVE, blue title “SPICY MINT 4 DATA PLATFORM RELEASE,” “Q4 2025,” green circuit background, mint/chili, red laptop with code, red database arrow into cloud.

## spicy-mint-6-release-deck__image74.png

Workflow DOCS: Freshservice-Okta Usage Guide in three steps. Step 1: Freshservice Service Catalog Data Platforms Access Request form (replaces manual PRs) with add/remove, user type, Prod/Dev, domain/division scope, subdomain, users; roles Viewer, Developer, Admin defined. Step 2: ticket hub routing to domain approvers; rejected path vs approved path to post-approval automation (hours/days to instant). Step 3: Freshservice approval triggers Okta push-group sync to Snowflake; user must re-login for Viewer/Developer/Admin role.

## spicy-mint-6-release-deck__image76.png

Diagram Sigma Workspace and Folder Management Standard with CP domain hierarchy workspaces (Sales, Finance, Folget, CDO) under Sigma Platform Admin and baseline Can View inheritance for new domain members. Lifecycle folders: Project to Dev (drafts) to QA/UAT (business owner check) to Prod (end-user consumption). Additive permissions ladder Can View through Can Manage with higher level precedence. Governance pillars: share via teams not individuals; zero-trust (no link sharing, no upstream access); changes only Dev to Prod.

## spicy-mint-6-release-deck__image44.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-6-release-deck__image80.png

Explainer of Sigma workbook versioning: UI chips DRAFT, PUBLISHED, and Production with dropdowns. Versions (development area): unsaved work in Draft; saved snapshot in Published; edits flow Draft then save to Published. Tagged Versions: Production and custom tags are read-only view-only copies. Brackets group Draft/Published under Versions and Production under Tagged Versions.

[^src-77101f]: Spicy Mint 6 Release Deck.pptx
