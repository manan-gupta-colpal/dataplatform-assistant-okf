---
type: Reference
title: "Spicy Mint 5 Release Deck"
description: "Knowledge extracted from Spicy Mint 5 Release Deck.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-51035c
    resource: "file://source-documents/Spicy Mint 5 Release Deck.pptx"
    title: "Spicy Mint 5 Release Deck.pptx"
---

This concept was extracted from the source Office document `Spicy Mint 5 Release Deck.pptx` in `source-documents/`.[^src-51035c]

# Content

## Slide 1

Spicy Mint 5

Q1 2026

## Slide 2

INSERT COVER SLIDE

## Slide 3

Decommission of Legacy Service Users - Extended Platform

Certified Models tagging process

Lineage Impact Integration

Data Platform Infrastructure V2 Refactoring

SAP Secure views

Docs : Debugging Project Evaluator errors

Docs: Transitioning Your App to the V2 Architecture

Docs: Snowflake drivers out of support Guidance

Data Engineering

Data Warehousing

Data Visualization

Airflow receives CP’s 2025 Open Source Software (OSS) Contribution Grant

Airflow Standards and Best Practices (Spicy Mint Q1 2026)

Airflow DAG Disabler

Airflow Image Mapper

colpal/actions-pr-comment

HVR Incident Management

DOMO Role Upgrade/Downgrade

Data Visualization Support Summary

DOMO User Troubleshooting Guide

Sigma Best Practices for Sharing Content

Sigma User Downgrade/Deactivation Policy

Sigma Role Type Breakdown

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

Spicy Mint Review

## Slide 6

For a review of prior Spicy Mint Versions see: Spicy Mint 2Spicy Mint 3Spicy Mint 4

Review Spicy Mint 4 Release

## Slide 7

Data Engineering

## Slide 8

Summary

Airflow has won Colgate Palmolive’s Open Source Software (OSS) Contribution Grant for 2025! 🎉

Details

In 2025, Colgate launched the OSS Contribution Grant to give back to the OSS community and support the health and sustainability of projects we use daily.

Across 166 votes, Airflow earned a staggering average of 4.0 on the 5-point voting scale.

Forward Action

Check out the CoLab post for more details on the OSS Contribution Grant and Airflow’s impact on Colgate-Palmolive in 2025!

Join the 'Open Source Extended Network' Google Chat to join Colgate’s Open Source Community!

Check out colpal/open-source on GitHub to learn more about Colgate’s Open Source initiatives!

News: Airflow receives CP’s 2025 Open Source Software (OSS) Contribution Grant

## Slide 9

Summary

Another document update! This time we focused on documenting the DAG Disabler, as well as highlighting Airflow Datasets & event-based scheduling.

Details

The previous set of Airflow standards & best practices has received a few updates:

New sections added! Now you can read up on the DAG Disabler, Image Mapper, Using Datasets from the UI, and Event-based scheduling using Airflow Datasets.

The Changelog section has been updated to clarify the definition of Spicy Mint as a release.

Certain footnotes have been updated with more user-friendly hyperlink texts.

Forward Action

If you’ve already read the previous version, check out the changelog section to see what has changed!

Docs: Airflow Standards and Best Practices (Spicy Mint Q1 2026)

## Slide 10

Summary

Since Wednesday November 12, 2025, DAGs that have not been edited in over 2 months via GitHub have been automatically disabled on a weekly basis via the DAG Disabler.

Details

To optimize resource consumption and reduce overall compute costs, we have decided to periodically turn off “unused” DAGs in non-production environments.

This practice will help keep environments clean, improve performance, and address cases where non-production DAGs are left running unnecessarily after promotion to production.

Once the DAG Disabler runs, you will receive an automated email that outlines the total number of DAGs that were disabled for instances you have access to.

ONLY re-enable any DAGs that you are actively testing or working on - the goal of this exercise is to leave unneeded DAGs off so that they do not run in the future and consume unnecessary costs.

Since its inception, we’ve programmatically disabled over 1900 DAGs, contributing to a projected ~$250,000 worth of savings in annual Snowflake compute costs!

Forward Action

Check out the DAG Disabler document (available in the Helpful Links banner of every shared-staging instance) to learn more about the DAG Disabler!

Build: Airflow DAG Disabler

## Slide 11

Summary

We have developed a custom plugin to streamline testing changes for frequently used containers!

Details

This plugin enables the remapping of container images for all KubernetesPodOperators in an instance, simulating container changes being promoted to deployment branches.

This will primarily be used for testing proposed container changes in the airflow-containers repository before they are merged into master and released as the latest :prd tag image.

The Data Engineering Platforms team will proactively reach out to impacted instances for consent and alignment before the custom plugin is leveraged for testing.

Forward Action

Check out the Image Mapper section in the new Airflow Standards and Best Practices document to learn more!

Check out the plugin README to learn more about the technical implementation!

Build: Airflow Image Mapper

## Slide 12

Summary

The Data Engineering Platforms team has released an open source action for creating, updating, and hiding comments within GitHub Pull Requests!

Details

Released under the Apache-2.0 license, this action allows developers to easily manage creating, updating, and/or hiding Pull Request comments.

This action is already in use in the following workflows:

retool-schema-management

SQL linter

OPA validation for 'actions-terraform'

Airflow DAG Validation

Airflow IaC 'values.yaml' validation

Forward Action

Check out colpal/actions-pr-comment and the repository’s documentation!

Try it out for yourself in any GitHub workflows where you leave comments in the Pull Request!

Build: colpal/actions-pr-comment

## Slide 13

Summary

Now raise a Fresh Service Incident for any discrepancy observed between SAP, Beat SQL Service (Source), and Snowflake (Target).

Details

HVR is a data replication tool used at Colgate to move data from SAP & SQL servers to Snowflake.

The new incident report ticket in Freshservice allows  better tracking, trend & communication regarding your requests.

You can navigate to this form via Colab (Colab → IT Support → Report an Issue  → Select GIT Application → Select Application Name → HVR (Table replication to Snowflake)

Forward Action

Going forward, use the Freshservice ticket for HVR related incident reporting.

Build: HVR - Incident Management

## Slide 14

Data Warehousing

## Slide 15

What’s New

Migration of all service users to key-pair authentication as legacy service users using username password authentication will be disabled in Dev post Jan 31st and will be disabled in Prod post 28th Feb.

Benefits

Faster, Easier Migration: The automated script enhancements require less manual effort from the engineering teams and migration itself will be quicker and less prone to human error.

Focus on Risk Reduction and Stability by migrating the changes in a phased manner which reduces the risk of service disruption.

What this means for you

Repository and application owners to refer to the

Snowflake Key-pair Authentication Migration Guide in order to configure key-pair authentication.

There will be one final reminder for Production SAs before they are disabled. It will highlight any legacy service users still being used in prod. Please review it for to ensure your pipelines’ SA are not on that list, any pipelines user SAs are will begin to fail after Feb 28.

Build : Decommission of Legacy Service Users

Feb 28th

Production

## Slide 16

What’s New

Introduces a certified metadata tag for dbt models in the consumption layer to clearly mark trusted, high‑quality cross-domain data products.

Automates Snowflake access via a stored procedure that grants SELECT on certified models to domain roles.

Adds a mandatory PR check so any model tagged certified must be approved by repo Code Owners and Enterprise Data Delivery leads before merge, establishing a formal certification gate.

Benefits

Authortizes Data Products to other domains: Certified models become the clearly endorsed, vetted datasets for cross‑domain analytics, reducing confusion and duplicate modeling effort

Stronger governance: Domain Owner approvals, automated grants/revokes, and a quarterly audit create a repeatable governance framework around the most critical data assets

What this means for you

If you’re an analytics engineer: You can certify high‑value models to other domains  by applying the certified tag and following the PR review workflow with Domain Owners; once merged, access is handled automatically

If you’re a data consumer (BI/reporting): Use certified models as your default starting point for trusted cross domain data.

If you’re a Domain Owner or governance stakeholder: You now have a clear, enforceable approval step for critical models to keep the certified tier reliable

Read the Certified Model Tagging Usage Guide to get the full details on administering the tag and model certification.

Build : Certified Models Tagging

Data Platforms

_Notes:_ Certified Data Models – Summary for DPB-1576
What’s New
Introduces a certified metadata tag for dbt models in the consumption layer to clearly mark trusted, high‑quality data assets
Automates Snowflake access via a stored procedure that grants SELECT on certified models to a CERTIFIED_READ role, reducing manual access management and ad hoc requests
Adds a mandatory PR check so any model tagged certified must be approved by designated Domain Owners before merge, establishing a formal certification gate
Delivers a Usage Guide and communication plan so analytics engineers and data consumers know how to certify models, request access, and use the new tier confidently
Benefits
Trusted source of truth: Certified models become the clearly endorsed, vetted datasets for cross‑domain analytics, reducing confusion and duplicate modeling effort
Simplified access: Analysts and BI users can rely on role‑based access (CERTIFIED_READ) to consume certified models without repeated one‑off access requests
Stronger governance: Domain Owner approvals, automated grants/revokes, and a quarterly audit create a repeatable governance framework around the most critical data assets
What this means for you
If you’re an analytics engineer: You can certify high‑value models by applying the certified tag and following the PR review workflow with Domain Owners; once merged, access is handled automatically
If you’re a data consumer (BI/reporting): Use certified models as your default starting point for trusted data—access will be easier and more standardized through the CERTIFIED_READ role
If you’re a Domain Owner or governance stakeholder: You now have a clear, enforceable approval step for critical models and a documented process (plus periodic audits) to keep the certified tier reliable over tim

## Slide 17

What’s New

When a public model (i.e. in the marts layer of a Curated or Consumption databases) is modified, your Pull Request will now show the impacted downstream models in other domains.

An email is sent out to the codeowners of both downstream and upstream models.

Benefits

This helps with the impact analysis as it provides a more complete picture of your changes and how they affect downstream data objects  in other domains.

This helps you anticipate and address potential issues before they cause problems and reduces the time spent remediating integration failures.

By accurately identifying and alerting the analytics engineers about schema or transformation changes, we can proactively prevent breakages and significantly reduce unexpected downtime due to cross-domain dependencies.

What this means for you

Each domain is provisioned a codeowners github team (e.g. analytics-{dmn}-codeowners) for their repo  which will receive these email  notifications in case of upstream changes.

You can refer to the Usage Guide for more information.

Build : Lineage Impact Integration

## Slide 18

What’s New

We are releasing a refactored Data Platform Infrastructure repo for easier IaC contributions.

Path-based CI/CD triggering for  faster more granular deployments

OPA policy validation: Automated policy-as-code checks for naming conventions, resource isolation, and module-first compliance.

Single-file, single-resource rule: Each .tf file contains exactly one module, matching the filename, for clearer ownership and review

Benefits

Easier navigation and maintenance: Clear domain separation and module standardization reduce complexity

Faster CI/CD: Deployments run only for affected paths/domains, reducing wait times significantly as changes to your domain infrastructure occurs  or waiting for other domains’ tf plans to run.

Better governance: Automated validation and policy enforcement reduce human error and security risks

What this means for you.

All PRs must follow the new pattern (dev/ and prod/); no changes to older folders (development/ and production/ will be reviewed).

Read the README for a full breakdown of how the new repo works, folder structure, relevant workflows, and best practices to get started smoothly

Build: Data Platform Infrastructure V2 Refactoring -

## Slide 19

What’s New

SAP Secure Views Automation is a framework used to expose raw SAP data directly into domain teams’ staging layer, providing  a consistent interface for teams to query SAP data without needing to source them across subsystems and combine them as base layer models or  understand the complexities of the replication process.

Each table is mapped to a specific domain, and upon request, will be deployed that domain’s  raw database as one table harmonized and pre-unioned across all its source systems.

Benefits

Automating the deployment of these views eliminates the manual effort required to code base and staging layers, significantly accelerating the analytics engineering workflow while ensuring consistency of raw SAP across all domains.

Eliminates data duplication and enhances security by more closely aligning the platform to least privileges principles by ensuring that raw SAP data is produced and owned solely by one domain team and only exposed through their curated layers.

Ensures that changes to the raw replication layer do not disrupt downstream analytics models, effectively establishing a governed "Data-as-a-Service" pattern.

What this means for you

Domain teams must fill out HVR request form by filling in Source Database, Source Schema, and Source Table from the origin system, alongside the intended Target Database, Target Schema, and Target Table within the Snowflake environment.

Build : SAP Secure Views Automation

MARA

MARA

Database:MD_RAW

Schema:SAP

MART

MAKT

Database:SAP_RAWSchema:S4_HU_LO,

ECC_CA_LO

Secure views

Database:PSA_PRODSchema:S4_HU_LO,

ECC_CA_LO

MART

Database:SAP_RAWSchema:S4_HU_LO,

ECC_CA_LO

MART

Database:MD_RAWSchema: SAP_CAP,

SAP_LAP

MART

Database:MD_RAWSchema:SAP

MART

After

Before

## Slide 20

Step 1: Check the CI Logs: When you see the summary job failed you can expand it to locate the exact step that has failed in the CI/CD workflow.

Step 2:  If it is project evaluator then you can navigate to the project evaluator logs

And check under DBT project evaluator for error step.

Step 3: Identify the Rule: Each error corresponds to a specific "Rule ID" (e.g., fct_marts_or_intermediate_reporting_directly_from_source).

Step 4: You can refer to Project Evaluator Rules to understand more on the error you are facing and take necessary steps to fix them.

Docs : Debugging Project Evaluator errors

Step 1:

Step 2&3:

## Slide 21

What’s New

Formalized Review Gate: We have established a standardized Data Architecture Review process that must be performed at the start of every v2 data project.

Centralized Initiation: A new structured intake method has been launched via a dedicated JIRA form to streamline the submission of project details and technical artifacts

Benefits

Strategic Alignment: Ensures all new data initiatives are fully aligned with our overall data strategy and standards from day one.

Early Risk Mitigation: Identifies potential technical issues, relationship complexities, and cross-domain data gaps early in the lifecycle, preventing costly downstream re-work.

What this means for you

Initiate Review via Tracker: Navigate to the Data Architecture Review Process & Requirements document to access the JIRA initiation form and review the mandatory documentation templates.

Complete Technical Documentation: Project teams must prepare and submit detailed documentation as part of the review requirements.

Docs : Transitioning Your App to the V2 Architecture

## Slide 22

Summary

Several Snowflake Driver Versions are going out of support as of May 1, 2026

Details

The most used driver is the snowflake python connector.

Snowflake Python Connector < 3.10.0 is going out of support as of May 1, 2026.

Forward Action

Test and remediate any Snowflake Python Connector implementations older than 3.10.0 in your repos.

We have put together a doc to guide the upgrade, which you can read here.

Docs : Snowflake drivers end of support guidance

## Slide 23

Data Visualization

## Slide 24

Summary

Domo Role Upgrade & Downgrade is now fully automated and self-service, delivering faster, 24/7 role management.

Upgrade: Social → Editor in 15–30 minutes, no manual admin needed.

Downgrade: Inactive Editor accounts are automatically downgraded to Social based on inactivity rules.

Details

Role Upgrade (Social → Editor)

Self-service request, processed automatically within 15–30 mins.

Replaces previous manual process of 10–15 Fresh Service tickets/day taking 1–3 days.

Provides a faster, user-driven, always-on experience.

Role Downgrade (Editor → Social)

All users start as Editor by default.

Automatic downgrade to Social on inactivity:

CP Users: after 45 days of inactivity

Business Partners: after 30 days of inactivity

Forward Action

Use the self-service Domo Role Upgrade for Social → Editor; avoid raising tickets unless there’s an error

Refer to this document for more information

DOMO Role Upgrade/Downgrade

Question or clarifications: Email domoadmins@colpal.com

## Slide 25

Summary

Data Visualization Support (Domo & Sigma) is managed centrally via Fresh Service to ensure tracking, prioritization, and timely response.

Users must raise a ticket for all Domo/Sigma issues; direct emails to admins are not a substitute for a ticket.

Details

This is only for Data Visualisation Platform Support and not for Application Support.

Submit a Ticket (Mandatory)

All Domo & Sigma support requests must be logged via the Fresh Service Portal.

Follow the attached/linked steps to:

Raise a ticket for Domo issues

Raise a ticket for Sigma issues

Forward Action

Always use the Fresh Service Portal for any Domo or Sigma support needs.

Refer to this document for more information

Data Visualisation Support Summary

Question or clarifications - Email dp_datavisualizationteam@colpal.com

## Slide 26

Summary

Domo Error Troubleshooting is a self-service hub where you can quickly search common errors and solutions before raising a ticket.

Designed to reduce downtime and minimize tickets for known issues.

Details

Central Repository of Known Issues

All commonly faced Domo errors, issues, and fixes are documented in one place.

Step-by-step guidance to help you self-resolve frequent problems.

When to Use It

Check the Domo Error Troubleshooting page first whenever you encounter an error.

Use it to:

Understand the error

Try recommended fixes

Forward Action

First stop: Refer to the Domo Error Troubleshooting guide before contacting Domo Admins.

If the issue persists or is not listed, then raise a Fresh Service ticket with details and screenshots

For more information please refer to this document.

DOMO User Troubleshooting Guide

Question or clarifications: Email domoadmins@colpal.com

## Slide 27

Summary

In Sigma, the Team is the unit of access. To ensure scalability and avoid orphaned access, follow the hierarchy rules presented in the best practices standard around sharing from a workspace, folder, or navigation page.

Workspace/Folder Managers, Document Owners, and Sigma Admins all have permissions to grant or share access to items.

Details

Content sharing is governed by a hierarchy that uses Inherited Permissions on folders to propagate one of four permission types (View, Contribute, Explore, Manage)

"Allow general sharing by link" is strictly prohibited.

Ownership is managed by Admins and Managers to maintain continuity, and the recommended practice is to share with Teams instead of individuals for automated access management.

Forward Action

The extended best practices can be viewed here.

Please review at your convenience and make sure you are aligned and understand the access and sharing.

Sigma Best Practices for Sharing Content

Question or clarifications: Email sigma_admins@colpal.com

## Slide 28

Summary

To maintain workspace hygiene and ensure high-tier licenses are allocated to active contributors, Sigma Admins perform occasional cleanup of inactive users.

This involves downgrading of higher role users to a lower role and lower role users to being deactivated completely out of the tool.

Any users who find themselves deactivated or at a role lower than their use case can reach out to the Admins team for reinstatement.

Details

This document covers the criteria around cleanup after 90 days of inactivity and what specific checks are performed to deem a user/account as qualified for deactivation or downgrade

Exceptions are also listed

Forward Action

The extended policy can be viewed here.

Please review at your convenience and make sure you are aligned and understand the policy as it impacts you.

Sigma User Downgrade/Deactivation Policy

Question or clarifications: Email sigma_admins@colpal.com

## Slide 29

Summary

The breakdown details five Sigma Role Types, including Admin, Connection Manager, Analyst, Explorer, and Viewer.

These roles govern capabilities like creating data sources, managing reports, setting user permissions, and exporting data, specifically outlining which users are responsible for supporting domains or managing teams.

Details

This slide deck has the full list of capabilities for each role in Sigma

There are screenshots of permissions exactly

The final slide includes a comparison table of capabilities across roles

Forward Action

The full role type breakdown can be viewed here.

Please review at your convenience and make sure you are aligned and understand the capabilities of each role.

Sigma Role Type Breakdown

Question or clarifications: Email sigma_admins@colpal.com

## Slide 30

Thank you!

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-5-release-deck__image39.png](../assets/spicy-mint-5-release-deck__image39.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-5-release-deck__image38.png](../assets/spicy-mint-5-release-deck__image38.png)
- [spicy-mint-3-release-deck__image33.png](../assets/spicy-mint-3-release-deck__image33.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-5-release-deck__image29.png](../assets/spicy-mint-5-release-deck__image29.png)
- [spicy-mint-5-release-deck__image30.png](../assets/spicy-mint-5-release-deck__image30.png)
- [spicy-mint-5-release-deck__image40.png](../assets/spicy-mint-5-release-deck__image40.png)
- [spicy-mint-5-release-deck__image57.jpg](../assets/spicy-mint-5-release-deck__image57.jpg)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-5-release-deck__image41.png](../assets/spicy-mint-5-release-deck__image41.png)
- [spicy-mint-5-release-deck__image36.png](../assets/spicy-mint-5-release-deck__image36.png)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)
- [spicy-mint-5-release-deck__image47.jpg](../assets/spicy-mint-5-release-deck__image47.jpg)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-5-release-deck__image50.png](../assets/spicy-mint-5-release-deck__image50.png)
- [spicy-mint-3-release-deck__image43.jpg](../assets/spicy-mint-3-release-deck__image43.jpg)
- [spicy-mint-3-release-deck__image19.png](../assets/spicy-mint-3-release-deck__image19.png)
- [spicy-mint-5-release-deck__image48.jpg](../assets/spicy-mint-5-release-deck__image48.jpg)
- [spicy-mint-5-release-deck__image52.png](../assets/spicy-mint-5-release-deck__image52.png)
- [spicy-mint-5-release-deck__image33.png](../assets/spicy-mint-5-release-deck__image33.png)
- [spicy-mint-5-release-deck__image43.png](../assets/spicy-mint-5-release-deck__image43.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-5-release-deck__image49.jpg](../assets/spicy-mint-5-release-deck__image49.jpg)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-5-release-deck__image31.png](../assets/spicy-mint-5-release-deck__image31.png)
- [spicy-mint-5-release-deck__image53.jpg](../assets/spicy-mint-5-release-deck__image53.jpg)
- [spicy-mint-5-release-deck__image44.png](../assets/spicy-mint-5-release-deck__image44.png)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-3-release-deck__image24.png](../assets/spicy-mint-3-release-deck__image24.png)

# External links found in the source

- https://docs.google.com/presentation/d/1U7OHonUilIWMCWAjV1YJoyTcJc5J8L40JEClM0iRIWo/edit?slide=id.g336650bd85a_0_25#slide=id.g336650bd85a_0_25
- https://docs.google.com/presentation/d/160mLgoLJASy_awwwnSMuSE3z9OCwObmr79U6WwqRyxs/edit?slide=id.g36dd931d490_1_0#slide=id.g36dd931d490_1_0
- https://docs.google.com/presentation/u/0/d/18Ql6EBjzhC6YpFcad_8nrD3H8-O1YNxZvyXc2l9gtdg/edit
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/41721063
- https://chat.google.com/room/AAAAbFnEGEk?cls=1
- https://github.com/colpal/open-source
- https://docs.google.com/document/d/16ha8h4nWJOtJ2aC0KHugdHtJ7w25oZ_wR0TwwffOqKQ/edit?tab=t.0#heading=h.edoppad0sauz
- https://docs.google.com/document/d/1aKLn32Ua4XB764E6CfV5GiReLt93s8T-ok4AESfPmMo/edit?usp=sharing
- https://docs.google.com/document/d/1kx10xzLq-A171wydtUJZbbdsbktyU6RyZSVQnDONzj4/edit?usp=sharing
- https://github.com/colpal/airflow-containers?tab=contributing-ov-file#pull-request--approval-process
- https://github.com/colpal/airflow/tree/main/images/2.7.3-python3.11-kpo7.14.0-airbyte3.8.1-im/plugins/image_mapper_plugin#image-mapper-plugin
- https://github.com/colpal/retool-schema-management/blob/main/.github/workflows/apply.yaml#L76-L78
- https://github.com/colpal/sql-style-guide/blob/main/.github/workflows/linter.yaml#L72-L75
- https://github.com/colpal/actions-pr-comment
- https://github.com/colpal/actions-terraform/blob/v3.0/validate-opa/action.yaml#L149-L151
- https://github.com/colpal/airflow/blob/v1.1.8/actions/dagbag-scanner/action.yaml#L147-L150
- https://github.com/colpal/airflow/blob/v1.1.8/.github/workflows/validation.yaml#L142-L145
- https://colgategit.freshservice.com/support/tickets/new
- https://www.google.com/url?sa=t&rct=j&esrc=s&source=appssearch&uact=8&cd=0&cad=rja&q&sig2=pYttktgnv6w-9tvI8Ad3ow&ved=0ahUKEwimg5DTvfiQAxVUaSoJHW_cEi84ABABKAAwAA&url=https://drive.google.com/a/colpal.com/open?id%3D1HQiiPn6B1dcexL9xVmZd7QiFNftBX7eyN-m4705_mUc&usg=AOvVaw3upXiCLad7HtFX1qHHLZsd
- https://cp9.atlassian.net/browse/DPB-1056
- https://docs.google.com/document/d/1SDOjjIl0gso8HZtReMFzvdpVBgZlC9HtJ0NaYrQqaFs/edit?tab=t.0
- https://cp9.atlassian.net/browse/DPB-1576
- https://docs.google.com/document/d/1qbYoSiklnpVZ1zJC2S4BwyHmftVWerjz-hTX3heRDrM/edit?tab=t.0
- https://cp9.atlassian.net/browse/DPB-1220
- https://github.com/colpal/data-platforms-infrastructure
- https://github.com/colpal/data-platforms-infrastructure?tab=readme-ov-file#snowflake-colgate-snowflake-infrastructure-as-code
- https://cp9.atlassian.net/browse/DPB-1402
- https://colgategit.freshservice.com/support/catalog/items/479
- https://cp9.atlassian.net/browse/DPB-1599
- http://google.com/url?sa=t&rct=j&esrc=s&source=appssearch&uact=8&cd=0&cad=rja&q&sig2=oiW4koMPIduottnGqSX3qQ&ved=0ahUKEwiA5_nNktaSAxWy7DgGHcJ3Nfk4ABABKAAwAA&url=https://drive.google.com/a/colpal.com/open?id%3D1FUAMdiQPGbJ7iwoeptxjDEBDMS9RZ59Y9H_YIxRhIjg&usg=AOvVaw1BXDGce0lbAWicbSVYyMEo
- https://docs.google.com/document/d/1oodKTIX66E7CDOW-pY3mj_tdDq3OKu27zBV9t_j0aBY/edit?tab=t.0
- https://docs.google.com/document/d/1u-XTrbS9Z_r0m4LOfH3IB619cl3U8iUeYSiblcB8-lQ/edit?tab=t.0
- https://docs.google.com/presentation/d/1SdWwrGnK3B0Fw1KDIZOWX6saU1Ev9-Nz_XTN_6x8Wic/edit?usp=sharing
- https://docs.google.com/presentation/d/17bGNoHj-vyKu4ZWGlh_xzwgWOhqRcx7u_nC0Abf3sSs/edit?usp=sharing
- https://docs.google.com/document/d/11BSBvUcR7_a6BOU9DYkVYUbscPKw-idzkzvEvv79jS4/edit?usp=sharing
- https://docs.google.com/document/d/1hZNt93IfvXLbw3fbpUMIZNgsinXlkdfo8pouSqJTe6Q/edit?usp=sharing
- https://docs.google.com/document/d/1tk658d34cG26NRHNCns8U2E_VRW0vjdmJiSnqVA8C9Y/edit?usp=sharing
- https://docs.google.com/presentation/d/13PR1KNWyhtj9FyZMEhsESMJpOt9jl3Rrtq4TDDP21-I/edit?usp=drive_link

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-5-release-deck__image39.png

GitHub Actions UI for “Run DBT deployment.” Left: mostly green steps (Setup Environment Variables, Snowflake PR DB, DBT Project Evaluator, DBT Build for Pull Events, metrics); skipped push-event steps. Failed “Summary” under Handle Multi-Step Errors; expanded log “Combine All Error Logs” shows “DBT Project Evaluator failure” and exit code 1. Annotations: 1 error, 2 warnings.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-5-release-deck__image38.png

GitHub comment from github-actions bot notifying upstream (@colpal/analytics-md-codeowners) and downstream (@colpal/analytics-git-codeowners) domain owners of lineage impact. Table columns “Changed Models” and “Cross-domain Downstream Models”: rows include MD_CUR.PRODUCT_UNVERIFIED.DIM_MAT_SALES → GIT_CUR.MARTS_TEST.TEST_LINEAGE_GIT, and DIM_MAT_PLANT → “No downstream lineage found.”

## spicy-mint-3-release-deck__image33.png

Technical slide with Objective stating Python and Snowflake Python connector versions in app repos are deprecated and must be upgraded. Airflow change for GitHub repo file dbt/Dockerfile: upgrade to Python 3.10+. Dockerfile snippet shows line 1 highlighted: FROM python:3.10, followed by apt-get update/install commands.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image29.png

Cover slide: underlined title “Data Engineering & Analytical Engineering Airflow Standards & Best Practices.” Subtitle “Spicy Mint Q1 2026 - Released on Feb 17, 2026,” “Last Updated Jan 30, 2026.” Center: Apache Airflow pinwheel logo, GitHub Octocat, and a red dot-column graphic. Footer: Colgate script logo plus “data platforms.”

## spicy-mint-5-release-deck__image30.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image40.png

Diagram “CROSS-DOMAIN DATA IMPACT ANALYSIS: Proactive Prevention of Data Downtime.” Curated/consumption marts: Model A (Domain X) and Model B (Domain Y). Change to Model A triggers “MODIFICATION DETECTED” → GitHub PR with comment “IMPACTED DOWNSTREAM MODELS” (e.g. Model C Domain Z, Domain W) and “Fuller Impact Analysis,” plus “AUTOMATED EMAIL NOTIFICATIONS” to code owners in Domains X, Z, W. Ends with Analytics Engineer action: “Update GitHub Teams (Usage Guide).”

## spicy-mint-5-release-deck__image57.jpg

Same scene as other team-dashboard stock photo: five people around a horizontal touch table at dusk with city windows; dark UI shows pies, donuts, bars, line trend, and radar chart. Woman in blue blazer uses a stylus; others discuss data. No legible metrics—collaborative analytics imagery.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image41.png

Architecture titled “New DPI2 (Domain-Based).” Root Terraform Project branches to dev/ and prd/ folders; each has fin/, mkt/, ops/ team domains. In dev, each domain has path-based triggers (e.g. only fin/ deploys) converging to “Fast, isolated deployments.” prd/ shows the same domain folders without trigger detail.

## spicy-mint-5-release-deck__image36.png

Flowchart for certified dbt models and access control. Top: “Data Governance & Platform Engineers” maintain PR check logic, CERTIFIED_READ role/tagging in OPS, and quarterly audits. Left yellow box “dbt common”: Analytics Engineer tags model “certified,” opens PR, “PR Check for certified models,” Domain Owners approve, merge to deploy branch. Right yellow box “Certified Stored Proc”: deployment → consumption models tagged certified → “certified Tag Metadata” → stored procedure “Tag-Based Access Control” GRANT/REVOKE SELECT → role CERTIFIED_READ → “Data Consumers” query certified models.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image47.jpg

Meeting in a glass conference room: presenter points at large screen titled “QUARTERLY INSIGHTS & STRATEGY” with numbered horizontal bar chart (rows 01–06). Whiteboard in back titled “CONTENT SHARING WORKFLOW” with hand-drawn flowchart. Team with laptop and tablet—strategy and workflow planning stock imagery.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-5-release-deck__image50.png

Diagram “AUTOMATED CONTAINER IMAGE REMAPPING FOR AIRFLOW.” Airflow logo → MAPPING CONFIG mapping OLD_IMAGE:v1 to NEW_IMAGE:v2 → IMAGE MAPPER PLUGIN (rules, regex match, substitution) rewrites DAG TASK image references → Airflow environment DAG graph on servers. Explains plugin-driven image version swaps without manual DAG edits.

## spicy-mint-3-release-deck__image43.jpg

Decorative photograph of snow-covered mountains, trees, and a winding road under a bright overcast sky. No text or diagram content.

## spicy-mint-3-release-deck__image19.png

Colgate-Palmolive release title slide on a dark teal circuit-board background. Header shows the CP logo and "COLGATE-PALMOLIVE." Main title: "SPICY MINT 3" with subtitle "DATA PLATFORM RELEASE" in teal. Footer text: "Q3 2025." Graphics include mint leaves, a red chili, a laptop with code, a stacked database cylinder, an upward red arrow, and a cloud icon suggesting cloud data movement.

## spicy-mint-5-release-deck__image48.jpg

Team reviews a wall display branded Freshservice: “Data Visualization Support” with modules for ticket volume by category, resolution time trends, real-time metrics (numbers like 34 and 15), and recent support reports. Woman in beige blazer points at metrics; laptop mirrors the dashboard. Some chart labels appear garbled placeholder text.

## spicy-mint-5-release-deck__image52.png

Flat illustration: person on a ladder adjusts a large monitor UI (search bar, tabs, profile/settings/video blocks) with a wrench; another person codes on a laptop. Floating window shows faux code. Orange/teal palette—generic platform customization or developer-support artwork, not a technical diagram.

## spicy-mint-5-release-deck__image33.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image43.png

Support notice: client drivers below listed versions are out of support as of May 1, 2026 per Snowflake Support policy. Bulleted minimum versions: ODBC 3.3.0, SnowSQL 1.2.32, JDBC 3.16.0, Python Connector 3.10.0, Node.JS 1.10.1, .NET 3.1.0, SQLAlchemy 1.5.3, PHP PDO 2.0.3, Kafka 2.2.1, Spark 2.15.0, GoLang 1.9.0, PyCore 0.8.0, CLI 2.2.0 (driver names as blue links).

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-5-release-deck__image49.jpg

Power BI–style screen with top alert banner: warning icon and “Account Alert: Plan Downgrade or Deactivation Required. Please update your subscription settings” plus a purple action button. Below: usage trend area chart (0–10K, Jan 2020–Feb 2021) and partial bar chart; left nav icons. Illustrates subscription downgrade messaging in a BI app.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-5-release-deck__image31.png

Colgate-Palmolive release banner: “CP COLGATE-PALMOLIVE,” “SPICY MINT 5,” “DATA PLATFORM RELEASE,” “Q1 2026.” Dark blue-to-orange circuit-board background with mint leaves, red chili, laptop with code, database-to-cloud upload icon.

## spicy-mint-5-release-deck__image53.jpg

Four executives at a boardroom table facing a large “MARKET GROWTH” analytics wall: combined line/bar trend 2010–2018 with upward arrow, dotted world map with percentage callouts (e.g. 72%, 37%), donut charts (75%, 69%, segmented 23–40%), small bar chart, color legend. Stock BI executive-review scene.

## spicy-mint-5-release-deck__image44.png

GitHub Actions log for DBT Project Evaluator step (sidebar shows green check but run failed). dbt uploads artifacts, runs hooks; “Completed with 4 errors.” Failed tests: is_empty_fct_source_directories_ (structure.yml, 24 results), is_empty_fct_public_models_without_contract_ (governance.yml, 1), is_empty_fct_unused_sources_ (dag.yml, 24), is_empty_fct_model_directories_ (structure.yml, 8). Summary PASS=58 ERROR=4 TOTAL=62; exit code 1.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image24.png

Marketing banner for Colgate-Palmolive "SPICY MINT DATA PLATFORM RELEASE" on a blue tech-themed background with city silhouettes. CP branding at top left; "SPICY MINT" in white and "DATA PLATFORM RELEASE" in yellow. Illustrations mirror the release theme: chili and mint leaves, coding laptop, database stack, circuit lines, upward arrow into a cloud.

[^src-51035c]: Spicy Mint 5 Release Deck.pptx
