---
type: Reference
title: "Spicy Mint 3 Release Deck"
description: "Knowledge extracted from Spicy Mint 3 Release Deck.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-3879e9
    resource: "file://source-documents/Spicy Mint 3 Release Deck.pptx"
    title: "Spicy Mint 3 Release Deck.pptx"
---

This concept was extracted from the source Office document `Spicy Mint 3 Release Deck.pptx` in `source-documents/`.[^src-3879e9]

# Content

## Slide 1

Spicy Mint 3

Q3 2025

## Slide 2

Platform and Standards Revisions

Guidance Memo for no_cicd tagging in dbt

Guidance Memo for snowflake drivers end of support

Build for dbt dag factory

Build for standardizing RAP/masking macros

CI/CD lineage automation

Build for custom project evaluator checks

Build for dbt cloud on terraform

Data Engineering

Data Warehousing

Data Visualization

Airflow standards and best practices

Build : Airflow RBAC

Airflow _variables.py

Airflow Validation workflow

New airflow-containers Architecture

New Centralized & Reusable Terraform workflow

Assessment of AI Functionality in Data Visualization Tools

Sigma Connection Management Policy

Sigma Role Management Standard

Sigma Naming Convention Standard

DOMO Connection Management

DOMO Naming Convention Best Practises

## Slide 3

For proper background; review the Spicy Mint Q2 Introduction Slides

In it you will find diagrams of major Spicy Mint Platform changes that Q3 build on.

Recordings of the overview sessions for this deck are also included (look for the 🎥 icon on slide 17)

Review Spicy Mint Q2 Release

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

## Slide 5

Spicy Mint 1 Review

## Slide 6

For proper background; review the Spicy Mint Q2 Introduction Slides

In it you will find diagrams of major Spicy Mint Platform changes that Q3 build on.

Recordings of the overview sessions for this deck are also included (look for the 🎥 icon on slide 17)

Review Spicy Mint Q2 Release

## Slide 7

Data Engineering

## Slide 8

Summary

We’re releasing the first version of of the Airflow Standards & Best Practices!

Details

Document outlines guidelines for requesting support, overall platform architecture, requesting access to instances, interacting with the UI, and writing & reviewing DAGs, both locally and on GitHub

A table of contents on the second page with links to all the sections will help you navigate the document

Forward Action

Review the document and provide feedback (either as comments or the contact email outlined in the document)

Docs : Airflow Standard and Best Practices

## Slide 9

Summary

Airflow in the new architecture supports  RBAC!

Details

Every airflow instance will have a permissions.yaml that explicitly defines users & roles

By default, all Colgate personnel will have Viewer access to the Airflow instances

Admin role is not supported in the new architecture

Full details can be found in the root README, and/or the Airflow Standards doc

Forward Action

If you need access, open a pull request for your instance(s) in the colpal/airflow repository

Build : Airflow RBAC

## Slide 10

Summary

In lieu of Airflow Variables from the UI, we have introduced a Python file in GitHub that defines global variables for DAGs

Details

Unlike Airflow Variables, the _variables.py file within GitHub offers:

Version control, change history, & lineage

Programmatic enforcement of rulesets

Approvals & change management

We currently have a validation action that checks for key congruence between landscapes

Future releases will contain additional validations to ensure quality & ease of use

Read the Airflow Standards doc to view the layout and understand how to use the file!

NOTE: file is meant for global variables used across all DAGs in a given instance - it is not meant for variables used from a single DAG or a small group of DAGs.

Forward Action

Read the section on “_variables.py file” in the Airflow Standards document!

Build : Airflow _variables.py

## Slide 11

Summary

We’re enhancing the developer & reviewer experience for Airflow DAGs by introducing a new validation workflow!

Details

Validation workflow is pinned as a required check in the new architecture

NOTE: This check passing does not guarantee that your code changes meet all the standards and best practices outlined in the Airflow Standards doc

The validation workflow serves as an assistant - it is important for reviewers to still do their due diligence and complete a thorough review

The validation workflow performs:

A Ruff linting on changed Python files

A dagbag check on certain rules outlined in the Standards doc (retry count, email configuration, custom resource request constraints, etc.)

A _variables.py check to ensure variables are constructed across both landscapes

A PR comment is left to guide the developer through remediating violated rules

Forward Action

Read the section on “Airflow related required checks” in the Airflow Standards document!

Build : Airflow Validation workflow

## Slide 12

Summary

Goodbye MST! The central airflow-containers repository has been enhanced to improve development, testing, and management of containers!

Details

Migrated off MST branching and using a trunk-based approach

All members of the colpal GitHub org can now propose changes from a fork, eliminating the need to grant permissions on the repository

In lieu of a develop branch that deploys dev tagged containers, an ephemeral test container is deployed from the Pull Request for validation

Container is tagged with the PR number and is deleted after 90 days

Allows for concurrent, independent feature development & testing within a container

No more accumulation of dev tagged containers for testing

Improved documentation for developers

Root README now hosts rules, standards, and FAQs

Pull request template introduced, providing developers a checklist when raising a PR

Full changelog details can be found in this Pull Request

Forward Action

Check out the repository and updated docs!

Build : New airflow-containers Architecture

## Slide 13

Summary

We took your feedback regarding working with Terraform in the old architecture and have completely re-written the Terraform workflows!

Details

New workflow is centralized & reusable

Now we can centrally manage your Terraform version

Deployment and validation controlled from a single file

No more having to sync 2 workflow files with Terraform versions, variables, etc.

Proper utilization of artifact storage for TF plans

Previously, a unique plan was generated in the apply workflow

Now the plan validated during validation is stored, fetched, and applied during terraform apply

Supports Workload Identity

Improved design for terraform -var usage within the workflow

Variables from Vault or .env files are mapped in a single config YAML

You can view details in this README section

Forward Action

Check out the repository and docs!

Build : New Centralized & Reusable Terraform workflow

## Slide 14

Data Warehousing

## Slide 15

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

## Slide 16

Summary

Updated guidance on the use of the no_cicd tag in dbt.

Details

Usage of the tag is not recommended as it bypasses the checks and potentially leading to data quality and data integrity issues.

We strongly caution against it by raising the risks without removing the functionality altogether.

Forward Action

Read our full analysis here

no_cicd usage monitoring dashboard is slated for development for V2 architecture. Repos that exceed a specified threshold will be subject to review.

Docs : Guidance for No CI/CD dbt tag

## Slide 17

Summary

Several Snowflake Driver Versions are going out of support as of August 1, 2025

Details

The most used driver is the snowflake python connector.

Snowflake Python Connector 3.1.0 is going out of support as of August 1, 2025.

Forward Action

Test and remediate any Snowflake Python Connector implementations of version 3.1.0 or older in your repos.

We have put together a doc to guide the upgrade, which you can read here.

The full list of drivers are detailed in this Jira Issue: DPB-1363: review any other Snowflake Driver usage against these deprecated version to ensure compliance by August 1, 2025.

Docs : Snowflake drivers end of support guidance

## Slide 18

Summary

When a model in the marts layer in Curated and Consumption databases is modified, your Pull Request will now show the impacted downstream models which belongs to domains other than your own.

Details

Reports impact models which are cross domain (with a depth of 1).

This helps with the impact analysis as any schema changes or transformations in the upstream models are accurately captured and the right people are alerted thus reducing potential downtimes.

Will be directly integrated into dbt common V2, requiring no additional repo changes .

Forward Action

Developers to alert the corresponding repo owners/application owners which are being impacted by their changes where further remediation may be required.

Build : CI/CD Lineage PR Automation

## Slide 19

Summary

DAG Factory simplifies and accelerates dbt DAG creation using declarative YAML configuration files instead of Python.

Details

Available for V2 repos only

This lets you create dags without needing to use python

allows for faster creation of dags using reusable code.

This helps in automating and standardizing your pipelines thus increasing overall efficiency

Forward Action

Find the Developer Usage Guide, complete with implementation details and examples here

Will be rolled out to V2 architecture repos by Data Platforms Team

Build : dbt Dag Factory

dbt_run.py

## Slide 20

Summary

We are standardizing Row Access and Masking policy application with centrally managed macros.

Details

We have added Masking and RAP Macros to the cp-standard-package for use in V1 as well as V2 architectures.

CP Standard Package macros are prefixed with “cp_” to avoid conflicts with repo macros.

CP Standard Package has 2 versioned rolling tags, v1.0 and v2.0, for each architecture, respectively.

Forward Action

New V1 development should use these macros to implement RAP and Masking

All V2 development must use these macros to implement RAP and Masking

Build : Standardize Masking/RAP Macros

cp-dbt-standard-package/macros

## Slide 21

Summary

dbt project evaluator has now been enhanced to add custom checks to address specific needs or exceptions within your project.

Details

The first custom check we have implemented is for our checking column names against our standards.

Custom checks for standards and best practices not natively captured by project evaluator will be rolled out in future releases.

Forward Action

Contact dp_warehousing_owners to suggest new custom checks for us to build or to report bugs.

Build : dbt Project Evaluator custom checks

## Slide 22

Summary

dbt cloud Projects are now backed by Terraform

Details

dbt cloud Project set up was poorly coordinated and prone to errors.

V2 architecture dbt cloud project deployment and set-up will be managed centrally by Platforms team including the configuration of connections and environment variables.

Forward Action

Checkout the dbt-cloud README and Terraform configuration in the platforms repo here.

V2 Repos (i.e. whose name is of the form analytics-{domian_key}) are launched in our dbt cloud instance.

Feel free to use them and test them out:contact dp_warehousing_owners@colpal.com with any blockers or bugs.

Build : dbt cloud on terraform

## Slide 23

Data Visualization

## Slide 24

Summary

Outlines the assessment of AI capabilities within Data Visualization solutions (DOMO & Sigma), and details the strategic planning for the development of a formal policy to govern AI utilization across Data Visualization platforms.

Details

The assessment process will involve a cross-functional team responsible for various evaluation activities like hands-on testing and document reviews.

Future components of the assessment include evaluating AI criteria and noting key findings and observations.

Evaluation activities include running pilots, determining data privacy control levels, and training platform users.

Forward Action

Look for future updates to this document or any AI related communications within the Data Platforms Topic in Colab.

Docs: Assessment of AI Functionality in Data Visualization Tools

## Slide 25

Summary

This standard outlines guidelines for managing Sigma data connections.

It covers configuration, security, access, and resource utilization to improve efficiency and reduce risk.

Details

This document will outline the steps and requirements for requesting the creation of a new connection, requesting access to an existing connection, and user access controls based on role permissions.

The basis for all future inquiries and Sigma admin activities relating to connections will align with the rules stated in this standard.

Forward Action

For a thorough detailing of Sigma Connection Management Standards, refer to the full document.

Any additional questions may be sent to Sigma Admins.

Docs: Sigma Connection Management Standard

## Slide 26

Docs: Sigma Naming Convention Best Practices

Summary

This best practice guide covers the recommended naming scheme for any new or existing connections, datasets, data models, workbooks, and more.

The pre-approved guidelines help users quickly understand the environment, team, project, etc .

Details

The naming convention guide is broken down into components such as object type, instance, and domain, with examples to show ease of readability.

For example, DS | PROD | FIN | DCD is the name of a DataSet in the PROD environment, belonging to the Finance team for the Daily Commercial Deck project.

Forward Action

For more policies on naming specific objects in Sigma, please refer to the Naming Conventions document.

Any additional questions may be sent to Sigma Admins.

## Slide 27

Docs: Sigma Role Management Standard

Summary

Effective role management ensures users have appropriate access based on their responsibilities, reducing risk and simplifying administration.

Standardized roles support consistent governance, security, and user experience across the platform.

Details

This role management document provides details defining the roles currently available at sigma, the capabilities of each, as well as an overview of automated assignment

Some key points are the following name changes:

Viewer (previously called Social)

Explorer (previously called Reader)

Connection Manager (previously called Developer)

Forward Action

For more policies on Roles available in Sigma, please refer to the extended Role Management Standard.

Any additional questions may be sent to Sigma Admins.

## Slide 28

Summary

Effective connection management in DOMO is essential for maintaining data integrity, streamlining workflows, and ensuring seamless access to DOMO.

Details

DOMO connections enable integration with various data sources such as databases, cloud platforms, and third-party applications to ingest data into DOMO for analysis.

This covers the recommended vs. non-recommended ways of connecting your database to DOMO.

Forward Action

For more on the DOMO Connection Standards, complete with implementation details, click here.

Docs: DOMO Connection Management

## Slide 29

Summary

Establishing standard naming conventions in DOMO ensures assets are easily searchable, promotes clarity, and reduces confusion across teams.

Details

This standard provides details around the naming conventions that need to be followed for each component created in DOMO.

Forward Action

For in-depth specifications on each of the naming convention best practices to be followed, click here.

Docs: DOMO Naming Convention Best Practises

## Slide 30

Thank you!

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-3-release-deck__image48.png](../assets/spicy-mint-3-release-deck__image48.png)
- [spicy-mint-3-release-deck__image43.jpg](../assets/spicy-mint-3-release-deck__image43.jpg)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)
- [spicy-mint-3-release-deck__image46.png](../assets/spicy-mint-3-release-deck__image46.png)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-3-release-deck__image24.png](../assets/spicy-mint-3-release-deck__image24.png)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-3-release-deck__image37.png](../assets/spicy-mint-3-release-deck__image37.png)
- [spicy-mint-3-release-deck__image19.png](../assets/spicy-mint-3-release-deck__image19.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-3-release-deck__image54.png](../assets/spicy-mint-3-release-deck__image54.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-3-release-deck__image49.png](../assets/spicy-mint-3-release-deck__image49.png)
- [spicy-mint-3-release-deck__image51.png](../assets/spicy-mint-3-release-deck__image51.png)
- [spicy-mint-3-release-deck__image42.png](../assets/spicy-mint-3-release-deck__image42.png)
- [spicy-mint-3-release-deck__image50.png](../assets/spicy-mint-3-release-deck__image50.png)
- [spicy-mint-3-release-deck__image35.png](../assets/spicy-mint-3-release-deck__image35.png)
- [spicy-mint-3-release-deck__image55.jpg](../assets/spicy-mint-3-release-deck__image55.jpg)
- [spicy-mint-3-release-deck__image52.png](../assets/spicy-mint-3-release-deck__image52.png)
- [spicy-mint-3-release-deck__image33.png](../assets/spicy-mint-3-release-deck__image33.png)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-3-release-deck__image45.png](../assets/spicy-mint-3-release-deck__image45.png)
- [spicy-mint-3-release-deck__image28.png](../assets/spicy-mint-3-release-deck__image28.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)
- [spicy-mint-3-release-deck__image44.png](../assets/spicy-mint-3-release-deck__image44.png)
- [spicy-mint-3-release-deck__image32.png](../assets/spicy-mint-3-release-deck__image32.png)

# External links found in the source

- https://docs.google.com/presentation/d/1U7OHonUilIWMCWAjV1YJoyTcJc5J8L40JEClM0iRIWo/edit?slide=id.g35dd54448f0_2_59#slide=id.g35dd54448f0_2_59
- https://docs.google.com/document/d/1GntOELohFV72fEMoRGgHTeMVGhH6KcOHpK0LhDhayWk/edit?usp=sharing
- https://github.com/colpal/airflow?tab=readme-ov-file#permissionsyaml
- https://docs.astral.sh/ruff/
- https://github.com/colpal/airflow-containers?tab=readme-ov-file#welcome-to-airflow-containers-
- https://github.com/colpal/airflow-containers/blob/master/.github/pull_request_template.md
- https://github.com/colpal/airflow-containers/pull/2175
- https://github.com/colpal/airflow-containers
- https://github.com/colpal/cloudeng-tf/tree/main/module/workload-identity-github
- https://github.com/colpal/actions-terraform/tree/v1?tab=readme-ov-file#example-terraformconfigyaml
- https://github.com/colpal/actions-terraform
- https://docs.google.com/spreadsheets/d/1wu98XiBFOSkiZAJwnDCom7-HdcQmvlEsshs1v6PK0fE/edit?gid=0#gid=0
- https://docs.google.com/spreadsheets/d/1mpuKLmv0G6AusGVbvDAZk70es23u590a9cyG4YEj0SA/edit?gid=0#gid=0
- https://docs.google.com/document/d/12Iuk2jgR3x271_tSGZtFhJIPJ0GiWh4D8bOg8xYVjDs/edit?tab=t.0#heading=h.ecf1fsh9cpvw
- https://docs.google.com/document/d/10Vr49TguqnV_5NEYy9M7KedzX1DMx4cYHe9REfk9QL4/edit?tab=t.0#heading=h.ytkblkt10709
- https://docs.google.com/document/d/1gKzPmusXLArKT8WJkKKIErXwCw0XwIVFKgT1yO4LcAg/edit?tab=t.0
- https://docs.google.com/document/d/1vpO5efqI4WbUrz4W3c5VVggfOZidbLF2a12XsaTMMTg/edit?tab=t.0#heading=h.6nv7sdtxu6ov
- https://docs.google.com/document/d/1qZe9zhVy42O38fOGwhsBH3eL5El3YLvpX0Tp6MRFMSw/
- https://docs.google.com/document/d/1u-XTrbS9Z_r0m4LOfH3IB619cl3U8iUeYSiblcB8-lQ/edit?tab=t.0
- https://docs.google.com/document/d/1_f5ZsM47n1tuirCeNIu4Lhn_ts4zLTyIN1FHgLLTR0E/edit?tab=t.0
- https://docs.google.com/document/d/1HZkKjmmp6llL_hsF5FCIl6fhno5Y2AlOEbkbGKu5_qA/edit?tab=t.0
- https://docs.google.com/document/d/1vJIDYO5Efu5SecORqbOQUQarUqsNQ80DFX51gJj7n6E/
- https://docs.google.com/document/d/1fhTywcyZPSoURnQlSt6f6PYHenvywSVANFgN26BKEqk/
- https://cp9.atlassian.net/browse/DPB-1363
- https://docs.google.com/document/d/1UP1DntZKjra89_w2Vx8yMEaNloh6HlhyWJ6o4US46G0/edit?tab=t.0
- https://github.com/colpal/cp-dbt-standard-package/tree/v1.0/macros
- https://github.com/colpal/cp-dbt-standard-package/tree/v2.0/macros
- https://github.com/colpal/data-platforms-infrastructure/tree/main/dbt-cloud
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/channels/7829718/posts
- https://docs.google.com/document/d/1lNpYaJ2lnkY6CFNaxdqrG2lC3BQzz-kj76gMRhN7_Vc/edit?usp=sharing
- https://docs.google.com/spreadsheets/d/1LF5SOPDuJLyhnxuGoePWfQyrMhay_HUMZbQYNt6GNKQ/edit?usp=sharing
- https://docs.google.com/document/d/14dMn7Li4tFgUYlnM843T-fRa6lbnC160Lqga0q0mzoA/edit?usp=sharing
- https://docs.google.com/document/d/1oEb71CaIHmx0jDgo1btkKE6A_Fk6MTyC4fc-JF-nPPE/edit?tab=t.0
- https://docs.google.com/spreadsheets/d/1CnVoc_Pa5twR58DYZ34ayePcK7slkmHIuVLuLEFHmTQ/edit?usp=sharing

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-3-release-deck__image48.png

Illustration of interlocking blue and gray gears with cartoon business people inside, suggesting teamwork and coordinated processes. Light blue sky background with clouds; no readable text.

## spicy-mint-3-release-deck__image43.jpg

Decorative photograph of snow-covered mountains, trees, and a winding road under a bright overcast sky. No text or diagram content.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image46.png

IDE folder tree under dags/dbt/dag with domain subfolders each containing a YAML DAG config: Customer/customer.yaml, DFR/DFR.yaml, NVO/NVO.yaml, PnL/PnL.yaml, SF_METRICS/sf_metrics.yaml, SF_WH_ASSIGNMENT/sf_wh_assignment.yaml. Shows how Airflow/dbt DAGs are organized by business area.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image24.png

Marketing banner for Colgate-Palmolive "SPICY MINT DATA PLATFORM RELEASE" on a blue tech-themed background with city silhouettes. CP branding at top left; "SPICY MINT" in white and "DATA PLATFORM RELEASE" in yellow. Illustrations mirror the release theme: chili and mint leaves, coding laptop, database stack, circuit lines, upward arrow into a cloud.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-3-release-deck__image37.png

Documentation excerpt on dbt deployment tagging. Explains developers use a tag to skip model deployment in CI/CD when runtimes are high or to avoid downstream full refreshes. Data Platforms Team recommends against the no_cicd tag (shown in green monospace) because it bypasses CI/CD; sentence is cut off at the bottom.

## spicy-mint-3-release-deck__image19.png

Colgate-Palmolive release title slide on a dark teal circuit-board background. Header shows the CP logo and "COLGATE-PALMOLIVE." Main title: "SPICY MINT 3" with subtitle "DATA PLATFORM RELEASE" in teal. Footer text: "Q3 2025." Graphics include mint leaves, a red chili, a laptop with code, a stacked database cylinder, an upward red arrow, and a cloud icon suggesting cloud data movement.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image54.png

Domo platform infographic: central DOMO logo in a glowing circle, surrounded by a multicolor infinity-loop path connecting icons for analytics (bar chart), database and search, cloud upload, pipelines/network, and megaphone/alerts. Depicts Domo as a hub for data lifecycle stages.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image49.png

Abstract blue digital "data stream" pillar with glowing particles curving outward at the base on a dark background. Decorative technology imagery; no labels or readable text.

## spicy-mint-3-release-deck__image51.png

Apache Airflow UI DAGs list: 4 DAGs, 2 Active, 2 Paused, 0 Running, 1 Failed. Table rows—customer (tags dbt, dbt_selector, dummy_data; schedule None; mixed success/fail indicators), DFR (dbt tags; many failures), NVO and PnL (paused; @daily; dbt tags). Owner column shows airflow.

## spicy-mint-3-release-deck__image42.png

GitHub screenshot of repository cp-dbt-standard-package, macros/ folder, banner "9 commits ahead of main." Lists folder materializations/ and SQL macros: cp_apply_masking_policy, cp_apply_row_access_policy, cp_data_type_mapping, cp_drop_unneeded_objects, and Iceberg helpers (insert/update). Recent commits by TanviBhagwat23 renamed/updated macros.

## spicy-mint-3-release-deck__image50.png

SharePoint or team site header: red curtain banner with black square icon (red dot-chain graphic), title "Data Platforms," subtitle "Updates and communication about and within the Data Platforms Team."

## spicy-mint-3-release-deck__image35.png

Snowflake client support notice: drivers below listed minimums are out of support after August 1, 2025 per Snowflake Support policy (linked). Bulleted minimum versions include SnowSQL 1.2.32, Python Connector 3.1.0, JDBC 3.14.0, ODBC 3.0.2, Node.js 1.7.0, Go 1.6.23, .NET 2.1.0, SQLAlchemy 1.4.7, PHP PDO 1.2.7, Kafka 2.0.0, Spark 2.12.0.

## spicy-mint-3-release-deck__image55.jpg

3D illustration titled "AI AND DATA VISUALIZATION" on a central white panel, surrounded by blue platforms showing AI chips, charts, dashboards, gears, and bar graphs. Concept art for AI plus analytics; no product-specific labels beyond the title.

## spicy-mint-3-release-deck__image52.png

Sigma branding slide: white Sigma wordmark and green origami-bird logo over a photo of two people writing at a desk with laptops and papers. Promotional/decorative; no technical diagram.

## spicy-mint-3-release-deck__image33.png

Technical slide with Objective stating Python and Snowflake Python connector versions in app repos are deprecated and must be upgraded. Airflow change for GitHub repo file dbt/Dockerfile: upgrade to Python 3.10+. Dockerfile snippet shows line 1 highlighted: FROM python:3.10, followed by apt-get update/install commands.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-3-release-deck__image45.png

GitHub view of data-platforms-infrastructure / dbt-cloud with modules/, README.md, backend.tf, dbt_cloud_terraform_design.png, main.tf, terraform.tfvars, variables.tf. README title "dbt Cloud Terraform": uses dbt Cloud Terraform Provider for Colgate Palmolive domains/division sandboxes; notes curated/consumption DBs use dbt Core; module dbtcloud_project creates per-domain projects.

## spicy-mint-3-release-deck__image28.png

RBAC concept graphic: large blue text "RBAC" with subtitle "Role-Based Access Control" on a light gray background. To the right, a blue tree/network diagram branches from a central node to endpoint icons—documents, gears/settings, bar charts, a gauge showing 61%, and small window UIs—illustrating permissions reaching multiple resources.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

## spicy-mint-3-release-deck__image44.png

Entity-relationship style diagram of dbt Cloud Terraform resources. Central dbtcloud_project links via project_id to dbtcloud_repository (which links to dbtcloud_project_repository via repository_id), dbtcloud_environment, and dbtcloud_environment_variable. dbtcloud_global_connection connects to dbtcloud_environment via connection_id; dbtcloud_environment links to dbtcloud_environment_variable with label [type exists].

## spicy-mint-3-release-deck__image32.png

Documentation cover slide titled "Data Engineering & Analytical Engineering Airflow Standards & Best Practices" (underlined). Version line: "Spicy Mint Q3 2025 - Released on Jul 14, 2025"; "Last Updated Jul 11, 2025." Apache Airflow pinwheel logo top left, GitHub Octocat top right, red connected-dot graphic center, Colgate "data platforms" footer.

[^src-3879e9]: Spicy Mint 3 Release Deck.pptx
