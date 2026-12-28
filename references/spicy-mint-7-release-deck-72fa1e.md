---
type: Reference
title: "Spicy Mint 7 Release Deck"
description: "Knowledge extracted from Spicy Mint 7 Release Deck.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-72fa1e
    resource: "file://source-documents/Spicy Mint 7 Release Deck.pptx"
    title: "Spicy Mint 7 Release Deck.pptx"
---

This concept was extracted from the source Office document `Spicy Mint 7 Release Deck.pptx` in `source-documents/`.[^src-72fa1e]

# Content

## Slide 1

Spicy Mint 7

Q3 2026

## Slide 3

Semantic Layer Validation Framework

Agentic Analytics Engineer Development Program

Dag factory Raw Layer Snapshot Support

Data Engineering

Data Warehousing

Data Visualization

Actions-Terraform Upgrade (v2 → v3)

DOMO Account Configuration

DOMO Data Replication Restrictions

Sigma Access Process Update

Sigma Enterprise Standard for Bulk Onboarding

Sigma Role Upgrade & Reactivation Automation

Sigma Utilization Dashboard Update

Sigma Dataset Audit, Governance, and Deprecation SOP

Data Visualization Report Hosting Via Fresh Service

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

Spicy Mint 6

Audio Overviews of Spicy Mint 6 for each of the divisions can be found in the following posts.

Data Engineering

Data Warehousing

Data Visualization

Review Spicy Mint 6 Release

## Slide 7

Data Engineering

## Slide 8

Summary

Terraform version upgrade to enhance security, enable OPA and align with terraform standards.

Details

We are upgrading the actions-terraform workflow to v3 across all analytics-* repositories to

Enhance security (mandatory plan artifact encryption),

Enable Policy-as-Code (OPA) compliance, and

Align with current Terraform standards.

This update introduces a breaking change: plan artifact formatting changes from pr-{number}-tf-plan-{env} to terraform.plan.enc, making existing plan artifacts on active PRs incompatible.

Forward Action

Email communication will follow once your repository is scheduled for upgrade.

Close and reopen any open pull requests on affected repositories to trigger a fresh, v3-compatible plan generation.

Build: Actions-Terraform Upgrade (v2 → v3)

## Slide 9

Data Warehousing

Question or clarifications?Email: dp_warehousing_owners@colpal.com cc:dp_solution_architecture@colpal.com

Platform Managers: Mourtallah Faye, Rohit DesaiPlatform Owner: Tanvi Bhagwat

## Slide 10

What’s New

We have integrated an LLM-based evaluation check into dbt workflow to score semantic models against a standardized quality rubric. Question-answer pairs can now be maintained alongside every semantic model in analytics repos for this purpose. The validation framework automatically executes test queries, compares output results against ground-truth answers you provide, and determines whether the semantic model passes or fails pre-merge checks.

Benefits

Enhanced Model Accuracy: Ensures that dbt semantic metadata accurately reflects complex business logic and answers real-world questions correctly before deployment and reduce regressions and performance degradation.

Automated Quality Assurance: Replaces manual review of semantic definitions with a standardized, automated grading rubric, drastically reducing human effort and human error.

What this means for you

The Semantic Layer Runbook provides end-to-end instructions for analytics engineers to configure, validate, and deploy AI-ready semantic models.

We have updated it with sections covering local MetricFlow CLI validation, QA pair setup for automated AI-driven testing, and details on the new CI/CD testing components of dbt-common.

Build : Semantic Layer Validation Framework

Key Developers: Jason Wang, Anushka Nema, Manan Gupta, Chetan Talele, Alisha Husain (Aimpoint)Special Thanks and Acknowledgements : Bart Luczynski, Aleks Ozerov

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

## Slide 11

What’s New

The platform features an intelligent sub-agent skill routing system that parses user prompts and delegates tasks to dedicated Snowflake, dbt, or GitHub sub-agents.

To ensure reliability, every generated model and query runs inside an isolated, auto-provisioned sandbox to safely validate data transformations before deployment.

Going beyond simple code generation, these agents directly interface with GitHub to manage end-to-end version control workflows—analyzing project context to raise detailed pull requests for new or modified dbt models and surfacing potential risk factors or optimization opportunities through automated PR reviews.

Benefits

Accelerated Data Delivery - Automating dbt modeling and SQL generation cuts dev cycles from hours to minutes by eliminating manual boilerplate.

Zero-Risk Deployment - Pre-testing in dedicated sandboxes catches broken schemas and bad joins early, ensuring higher code quality and fewer pipeline failures.

Unified Developer Experience - Developers manage database queries, dbt transformations, and version control from a single natural-language interface.

What this means for you

We are announcing this harness as a limited private preview beta to Analytics Engineers building Data Models and Data Products in the V2 Architecture.

Help build the future of Agentic Analytics Engineering with us! Apply by filling out this short google form!

Build : Agentic Analytics Engineer Development Program

Key Developers: Anushka Nema, Chetan Talele, Manan Gupta, Othniel Alexander, Jason Wang, Tessema Michael Special Thanks and Acknowledgements : Shyam Menon, Sagar Raythatha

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

## Slide 12

What’s New

Raw-Layer Snapshot Execution: Snapshots are now executed directly at the raw layer rather than in curated or consumption environments, capturing historical changes immediately as data enters your platform.

Source Freshness in DAG Factory: Support for dbt source freshness checks is now natively available as part of the DAG Factory code, allowing engineers to declare data latency validations directly within their DAG configurations.

Benefits

Preserved Source Integrity: Deploying snapshots at the raw layer keeps them close to the ingestion boundary, preserving unaltered source history before transformations occur.

Early Anomaly Detection: Native source freshness checks flag pipeline delays at entry, preventing stale data from cascading into downstream models.

Standardization & Governance: Ensures consistent snapshot patterns and freshness validations across all domain teams (CDO, Finance, Analytics) via standardized YAML configurations.

What this means for you

Find the updated Developer Usage Guide—complete with raw-layer snapshot patterns, source freshness YAML syntax, troubleshooting steps, and configuration examples—in our team repository.

Build : Dag factory snapshot support at raw layer

Key Developers: Othniel AlexanderSpecial Thanks and Acknowledgements : Brandon Hansen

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

## Slide 13

Data Visualization

## Slide 14

DOMO Account Configuration

What’s New:

Standardised configuration guidelines for all DOMO connection accounts

Clear rules on what cannot be used (Developer roles/warehouses, Sandbox warehouses)

Defined expectations for using application-specific Snowflake roles and warehouses

Details/Benefits:

Improved security & governance by prohibiting the use of DEVELOPER role / DEVELOPER_WH and Sandbox (SBX) warehouses for dashboards

Reduced configuration risk by requiring Default Role and Default Warehouse fields to be populated (no blanks)

Better performance & alignment through use of application-specific roles and warehouses (e.g., SC_VIEWER, FIN_VIEWER)

Consistent setup enabled by Warehouse Mapping to identify the correct Snowflake role and warehouse for each application

Forward Action:

When creating or updating DOMO connections:

Do not use DEVELOPER role/warehouse or any Sandbox (SBX) warehouse

Do not leave Default Role or Default Warehouse fields empty

Use the application-specific Snowflake role and warehouse identified in the Warehouse Mapping

Ensure all relevant users have access to the selected role and warehouse before updating

Refer to “DOMO - Connection Configuration Document” for step-by-step instructions

## Slide 15

DOMO Data Replication Restrictions

What’s New:

Defined standards for what data can and cannot be replicated into DOMO

Clear restrictions on replicated data (e.g., google sheets, csv, or flat files datasets)

Updated governance and approval process for new data replication requests

Details/Benefits:

Reduced duplication of data at multiple layers (Ideally data should be stored in data warehouse tool “Snowflake”)o

Better performance & cost management by ensuring only federated datasets are used for reporting

Stronger data governance through defined ownership, approval, and documentation requirements for replicated datasets

Forward Action:

Before configuring replication to DOMO:

Review the Data Replication Restrictions and check that your dataset is available in Snowflake

Reach out to DOMOAdmins in case of any confusion or any further questions

Please refer to detail document for further details

## Slide 16

Sigma Access Process UPDATE - Lumos App Store

What’s New:

Standardized, self-service request workflow for obtaining Sigma tool access via the Colgate Lumos App Store.

Automated system approval that provides instant default access ("Explorer" role) upon request submission.

Updated instructions after change to Lumos from Okta App Store

Details/Benefits:

Instant Onboarding: Access the Lumos App Store, search for "Sigma," fill in the brief request details, and submit to get instant access via the Sigma Home Page.

The same process is used for DOMO except the search keyword is “DOMO”

Role elevation requests (to Explorer, Analyst, or Connection Manager) can be easily requested via service ticket once initial login is complete.

Forward Action:

Click here for full documentation on how to access Sigma

Role Elevation: Submit a Sigma Role Upgrade Request if advanced permissions are needed.

Reach out to sigma_admins@colpal.com or chat with the Sigma Assistant for any questions or support.

## Slide 17

Sigma Enterprise Standard for Bulk Onboarding UPDATE

What’s New:

Lowered Threshold: Bulk provisioning eligibility now starts at 50+ users (lowered from the previous 300-user threshold) to support agile report and application launches.

Standardized, onboarding for Domain/Division leads launching major reports.

Enforced 5-day expiration window for automated email invitations.

Details/Benefits:

Teams can now leverage administrative bulk onboarding for medium-sized rollouts (50+ users) instead of submitting individual tickets.

Invited users are automatically onboarded, assigned to their respective Domain/Division team, and granted immediate access to production workspaces upon SSO login.

Requires a 5-day advance notification to end-users and a 5-business-day processing SLA for the Admin team.

Forward Action:

Click here for the full documentation to review the complete policy and technical release guide.

Reach out to sigma_admins@colpal.com or chat with the Sigma Assistant for any questions or access governance inquiries.

## Slide 18

Sigma Role Upgrade & Reactivation Automation – Self-Service Solution

What’s New:

Automated self-service microservice reduces processing times for Explorer role upgrades and account reactivations from 72 hours to under 15 seconds.

Automates over 95% of routine access tickets via Freshservice webhooks, Google Cloud Run, and Sigma V2 APIs.

Enforces automatic 90-day inactivity role downgrades and 180-day inactivity account suspensions.

Details/Benefits:

Explorer upgrades and account reactivations are 100% automated

Privileged roles (Analyst, Connection Manager, Admin) remain governed by strict manual security reviews.

Continuous Availability: Operates 24/7/365 to instantly restore access and upgrade user capabilities without manual IT intervention.

Forward Action:

Click here for full documentation to review the Okta prerequisites and full self-service architecture.

Submit Request: Submit an automated Sigma Access Modification Request for instant processing.

Questions or System Errors? Contact the team at sigma_admins@colpal.com or chat with the Sigma Assistant

## Slide 19

SIGMA Utilization Dashboard UPDATE

What’s New:

Removed all connection relationships from the report to optimize performance and streamline analytics.

Granular tracking of activities (active documents, creations, opens, interactions, and publishes) by document workspace, type, and name.

Real-time visibility into top documents, active users, and individual user report access levels.

The SIGMA user & team table now tracks status categories (active, inactive, or recently onboarded).

Details/Benefits:

Evaluates report performance using combined metrics: total document opens, total interactions, and total active concurrent users.

Broadened activity scope to capture the full lifecycle—opens, interactions, creations, and publications—by document type.

Captures top platform power users by total opens and interactions, alongside transparency into total report permissions per user.

Forward Action:

Click here to view the Sigma Home Page and Utilization Dashboard

Reach out to sigma_admins@colpal.com or chat with the Sigma Assistant for any questions or feedback.

## Slide 20

Sigma DATASET Audit, Governance, and Deprecation SOP

What’s New:

Standardized, risk-managed workflow for auditing, lineage tracing, and deprecating legacy Datasets.

Migration drive from legacy Datasets to Data Model architecture.

System-level DEPRECATED badge application to visually flag legacy assets and queue them for automated archival.

Details/Benefits:

Mandatory downstream impact analysis via the Lineage tab to prevent dashboard breakage and audit active workbooks before deprecation.

Deprecating stale legacy datasets reduces warehouse compute overhead, eliminates technical debt, and prevents data sprawl.

Direct identification of object owners in the Lineage tab enables coordinated migration to unified Data Models prior to asset retirement.

Forward Action:

Click here for the full documentation to review the complete policy and technical release guide.

Reach out to sigma_admins@colpal.com or chat with the Sigma Assistant for any questions or access governance inquiries.

## Slide 21

Thank you!

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-7-release-deck__image39.png](../assets/spicy-mint-7-release-deck__image39.png)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-7-release-deck__image38.png](../assets/spicy-mint-7-release-deck__image38.png)
- [spicy-mint-7-release-deck__image29.png](../assets/spicy-mint-7-release-deck__image29.png)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-7-release-deck__image40.png](../assets/spicy-mint-7-release-deck__image40.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-3-release-deck__image43.jpg](../assets/spicy-mint-3-release-deck__image43.jpg)
- [spicy-mint-7-release-deck__image41.png](../assets/spicy-mint-7-release-deck__image41.png)
- [spicy-mint-7-release-deck__image36.png](../assets/spicy-mint-7-release-deck__image36.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-7-release-deck__image42.png](../assets/spicy-mint-7-release-deck__image42.png)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-6-release-deck__image30.png](../assets/spicy-mint-6-release-deck__image30.png)
- [spicy-mint-7-release-deck__image33.png](../assets/spicy-mint-7-release-deck__image33.png)
- [spicy-mint-7-release-deck__image43.png](../assets/spicy-mint-7-release-deck__image43.png)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-7-release-deck__image34.png](../assets/spicy-mint-7-release-deck__image34.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-6-release-deck__image28.png](../assets/spicy-mint-6-release-deck__image28.png)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)

# External links found in the source

- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/42519547
- https://docs.google.com/presentation/d/1U7OHonUilIWMCWAjV1YJoyTcJc5J8L40JEClM0iRIWo/edit?slide=id.g336650bd85a_0_25#slide=id.g336650bd85a_0_25
- https://docs.google.com/presentation/d/160mLgoLJASy_awwwnSMuSE3z9OCwObmr79U6WwqRyxs/edit?slide=id.g36dd931d490_1_0#slide=id.g36dd931d490_1_0
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/42477663
- https://docs.google.com/presentation/u/0/d/18Ql6EBjzhC6YpFcad_8nrD3H8-O1YNxZvyXc2l9gtdg/edit
- https://docs.google.com/presentation/u/0/d/1us2Q1eVfQS-pvJdD09Dd19kpsZiUw-vecjZwzlAdK5A/edit
- https://docs.google.com/presentation/d/1mb4YZ30_WsFSzkSp7mEi2hJkNQHd1lOm_M3DR7ui1ig/edit?slide=id.g368f00b5ead_1_0#slide=id.g368f00b5ead_1_0
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/42444205
- https://docs.google.com/document/d/1Rb59GiNDCcpjjsJG3suRw3R8b0fBSwqPzoHH72V4nHM/edit?tab=t.0
- https://docs.google.com/forms/d/e/1FAIpQLSdRjPNikllc5-WdqceS9itrGuo6Y-gPOwuJIAzX6CAjdmA6qw/viewform?usp=publish-editor
- https://docs.google.com/document/d/1gZg6PaqadkjuRyPA-8cogKide1oRLRXUg40eKs8OcSY/edit?tab=t.0
- https://docs.google.com/document/d/15j_SmEPSwIiW-MFn0fL16M6cbLVcvTPCOe1DdtpwJ98/edit?usp=sharing
- https://docs.google.com/document/d/1A9XQEeORyP2GvM_4tKymY8Kkq2QxXzqQw14HmjGfx80/edit?usp=sharing
- https://colgategit.freshservice.com/support/catalog/items/362
- https://docs.google.com/document/d/1ZHvYgxXCgfuBQPDozHTxz40D5dGn9CE_POD8Slumbj0/edit?usp=sharing
- https://notebooklm.google.com/notebook/2ae93ce9-71b3-4ba5-abd0-464a964c25d2
- https://docs.google.com/document/d/1WKj8fwgyLJ7TJ_fdargsOJgg8vClXGlY9EHNoo8Ek7g/edit?usp=sharing
- https://docs.google.com/document/d/1oG0gqWKDQHsfXfW1B5mWGHN5rgyhj8K0jrRexGX8maQ/edit?usp=sharing
- https://app.sigmacomputing.com/colgate/workbook/CP-Sigma-Landing-Page-adjQn6ifIQr2qE80XfKzK
- https://docs.google.com/document/d/1KbEwkmlzIIDo5bE_z7cHVaZk-1J4Kb3eamSRv2kxhS8/edit?usp=sharing

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-7-release-deck__image39.png

Internal agent portal home greeting Hey Shreena, How can I help today? with search bar containing Sigma and dropdown options Sigma entity and Start a chat about Sigma. Top nav includes menu, filters, My Requests, and + Ask Agent. Thumbnail below shows Device Readiness Process. Demonstrates domain-aware chat entry point for data platform support.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-7-release-deck__image38.png

Three-step dbt snapshot pipeline infographic. Step 1 Configuration (DAG template): dbt_model.sql with snapshot macro example and checklist Configured. Step 2 Pipeline Generation: Orchestration Pipeline Engine with Snapshot Logic Parser (Validate YAML), cloud Snapshot Logic and Execution Planner, Code Generation Engine gears, Deploy and Execute funnel. Step 3 Snapshot Execution and Reconciliation: Airflow-style DAG dbt_run_models to create_snapshot_tables to reconcile_results plus Snapshot Summary table (SNAPSHOT_ID, STATUS, TIMESTAMP, MODIFIED ROWS).

## spicy-mint-7-release-deck__image29.png

Release cover art: SPICY MINT 7 DATA PLATFORM RELEASE, Colgate-Palmolive logo, Q3 2026. Illustrations include mint leaves, chili pepper, laptop with code, database cylinder with arrow up into cloud. Dark red background with circuit trace pattern. Marketing slide for a quarterly data platform release, not a technical diagram.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-7-release-deck__image40.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image43.jpg

Decorative photograph of snow-covered mountains, trees, and a winding road under a bright overcast sky. No text or diagram content.

## spicy-mint-7-release-deck__image41.png

Vector illustration of mobile app development: large phone with search bar labeled Text and colored content blocks, two figures adjusting UI windows and gears around browser mockups and checkmark bubble. Blue gradient background with decorative cogs. Generic software/mobile platform artwork without specific product documentation text.

## spicy-mint-7-release-deck__image36.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-7-release-deck__image42.png

Illustration of a person on a laptop in front of a large purple upward trend arrow with sparkle lines and a colorful percent symbol. Purple gradient circular backdrop. Conveys growth, analytics success, or improved metrics without labeled diagram content.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-6-release-deck__image30.png

Duplicate-style Spicy Mint 5 release graphic: CP COLGATE-PALMOLIVE, “SPICY MINT 5,” “DATA PLATFORM RELEASE,” “Q1 2026,” mint/chili, laptop, DB-to-cloud, orange circuit motif on dark blue.

## spicy-mint-7-release-deck__image33.png

Horizontal workflow dbt Semantic Layer CI/CD: Develop and Commit (define metrics/semantics in dbt) to Create Pull Request (triggers CI) to CI Build box with Validate semantic structure, Run dbt core checks and Semantic Layer integration tests, Q/A pairs for metric validation, and PR database for temporary semantic models to Merge and Deploy (checkmark on server: deploy semantic layer models and Snowflake semantic views). Shows PR-gated semantic layer promotion pipeline.

## spicy-mint-7-release-deck__image43.png

Futuristic data-flow art: finger touches multicolor pixel cluster on the left; light streams organize into four rows of color blocks on the right with a cursor click mid-flow. Dark tech background with blurred characters. Metaphor for raw data ingestion, transformation, and structured outputs; no readable labels.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-7-release-deck__image34.png

Agentic Routing System diagram: user prompts (dbt models, Snowflake SQL, CI/CD failure questions) enter central brain router and dispatch to Snowflake, dbt, and GitHub sub-agents. Outputs flow to Deploy to Dev/Prod server and Isolated Domain-Specific Testing Sandbox with success checkmarks on screens. Depicts multi-agent orchestration for data platform tasks across tools and environments.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-6-release-deck__image28.png

Colgate-Palmolive banner “SPICY MINT 6” / “DATA PLATFORM RELEASE” / “Q2 2026” on purple circuit-board background with mint and chili, laptop with code, database-to-cloud icon.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

[^src-72fa1e]: Spicy Mint 7 Release Deck.pptx
