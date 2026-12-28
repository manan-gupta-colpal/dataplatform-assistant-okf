---
type: Reference
title: "Spicy Mint 4 Release Deck"
description: "Knowledge extracted from Spicy Mint 4 Release Deck.pptx."
tags: [spicy-mint, presentation]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-839954
    resource: "file://source-documents/Spicy Mint 4 Release Deck.pptx"
    title: "Spicy Mint 4 Release Deck.pptx"
---

This concept was extracted from the source Office document `Spicy Mint 4 Release Deck.pptx` in `source-documents/`.[^src-839954]

# Content

## Slide 1

Spicy Mint 4

Q4 2025

## Slide 3

Snowflake KP Migration : Core Platform

Snowflake RBAC : Access of V2 objects in V1

Snowflake Infrastructure Automated PR Approvals

DBT Cloud License Deactivations

Warehouse Utilization Consolidation

Centralized dbt Dockerfiles

Lineage Impact Integration

DP2 Standalone dbt Docs Workflow

Persistent Snowflake Stages for ELT

Data Engineering

Data Warehousing

Data Visualization

Airflow Standards and Best Practices (Spicy Mint Q4)

SF keypair compatibility in airflow-containers

Banners in Airflow

actions-terraform Version 2

DV Project Design Review Guide

Sigma Checklist for Requesting Analyst Role

Sigma Connection Manager Onboarding & Responsibilities Guide

Sigma Checklist for Creation/Request of a Connection

Sigma Naming Conventions Version 2.0

DOMO Certification for Datasets & Cards

Atlan & Sigma/Domo Integration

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

Spicy Mint 3 Review

## Slide 6

For context, review the Spicy Mint 2 and Spicy Mint 3 Release Deck Slides.

Audio Overviews of Spicy Mint 3 for each of the divisions can be found in the following posts.

Data Engineering

Data Warehousing

Data Visualization

Review Spicy Mint Q3 Release

## Slide 7

Data Engineering

## Slide 8

Summary

It’s like the old standards… but bigger and better!

Details

The previous set of Airflow standards & best practices has received a few updates:

The document is now locked to prevent accidental edits from users/readers

A changelog section has been added to highlight changes between releases, making the deltas more digestible

A few other sections have been updated - please check out the changelog to view them all

Forward Action

If you’ve already read the previous version, check out the new changelog section to see what has changed!

Docs: Airflow Standards and Best Practices (Spicy Mint Q4)

## Slide 9

Summary

Select containers have received Snowflake keypair compatibility in the centralized airflow-containers repository

Details

gcs_to_sf_v3 and sf_to_gcs have been updated to work with RSA Private Key Authentication as recommended by Snowflake

Implementation details can be found in this Pull Request

Legacy support for password login is also kept for now

Forward Action

Read up on Snowflake keypair migration

Assess your repository, container(s), and DAGs to see if you are relying on legacy username/password authentication for Snowflake

If you need to migrate to keypair, follow the Warehousing Team’s migration guide

Build: SF keypair compatibility in airflow-containers

## Slide 10

Summary

In addition to emails & colab posts, Airflow specific communications such as latest documents and upcoming platform changes will be posted in banners at the top of every instance

Details

We will persist a Helpful Links banner for improved accessibility to our Airflow related documents and guides

Going forward, upcoming platform changes will be pre-communicated via a banner on the instances

Forward Action

Keep an eye out for changes / new updates in the banners as you use the Airflow UI!

Build: Banners in Airflow

## Slide 11

Summary

Last release we published a new centralized & reusable Terraform validation/deployment workflow - this release we’ve made some big changes to the workflow!

Details

v2.0.0 contains a few major breaking changes:

Support for authentication via GCP Service Account has been removed in favor of Workload Identity

Defaults for certain inputs like tf_state_file_bucket & bucket_path_prefix now default to the new cp-terraform-states project

All new architecture repositories have already been migrated to actions-terraform@v2

Full release changelog can be found here

Forward Action

Check out the updated README and/or the release changelog to better understand what changed and how the updated workflow works!

Build: actions-terraform Version 2

## Slide 12

Summary

Requests for table enrollment via HVR has migrated to Freshservice

Details

HVR is a data replication tool used at Colgate to move data from SAP & SQL servers to Snowflake

The old Google Form for new table requests has been replaced with a Freshservice Ticket, allowing for better tracking & communication regarding your requests

You can navigate to this form via Colab (Colab → IT Support → Request a service → Search for “new table enrollment” in service items)

When raising a ticket, you'll find the SAP and SQL servers that are currently enrolled

Forward Action

Going forward, use the Freshservice ticket for HVR pipeline requests

Build: New HVR Table Enrollment Request Process

## Slide 13

Data Warehousing

## Slide 14

Summary

Migration of all service users to key-pair authentication as legacy service users using username password authentication will be decommissioned by Snowflake starting in November 2025.

Details

This involves setting up new key-pair service accounts, creating an automation script and guidance documents, collaborating with application teams for migration, and tracking the progress of all legacy service user migrations.

Forward Action

Repository and application owners to refer to the

Snowflake Key-pair Authentication Migration Guide in order to configure key-pair authentication.

List of legacy_service users provides the list of legacy service users against their corresponding owner.

You can reach out to  dp_solution_architecture@colpal.com or dp_warehousing_owners@colpal.com for any questions/concerns.

Build: Snowflake KP Migration : Core Platform

Type = LEGACY_SERVICE

Type = SERVICE

End of Nov 2025

## Slide 15

Summary

As new data products are being migrated to DP 2.0 Architecture the integration patterns between the two environments are being established and facilitate by our Snowflake RBAC schema.

Details

DP 2.0 Objects (Post Spicy Mint) will be readable from DP 1.0 (Pre Spicy Mint) roles, meaning that these new Data Products can be built into DP 1.0 projects.

The opposite is not true: No DP 1.0 objects will be able to be referenced from DP 2.0, this is to ensure that DP 1.0 can be safely decommissioned without affecting DP 2.0.

Forward Action

Be on the lookout for DP2 Data Product launches occurring in your domain. Update your DP1 pipelines to point to their DP2 counterparts to leverage these enhanced datasets.

Build: Snowflake RBAC - Access of V2 objects in V1

## Slide 16

Summary

Once the user makes changes to the respective config file for addition of a new user or schema,a workflow automating the validation of these checks is automatically triggered.

Details

It validates each newly added schema against checks like naming conventions and positioning in the config file. Similarly, it validates if the  user exists in Snowflake

Once the changes are validated, it notifies the validity in the form of a PR comment visible to the reviewers and the developers. If all the changes are compliant, it auto-approves the PR.

Forward Action

This process guarantees that only valid schemas and users are processed, which minimizes errors and significantly shortens the turn-around time for deploying your changes to production.

Build: Snowflake Infra - Automated PR approvals

## Slide 17

Summary

dbt Cloud licenses are a limited resource on the platform that must be maintained. As a result we will routinely deactivate unused licenses.

Details

Every 30 days we will decommission dbt cloud licenses that have not been using in the last 90 days.

Forward Action

Review the dbt License Re-allocation Guide, to understand how to restore access in that case that your license is removed and you would like to use dbt cloud again.

Build: DBT Cloud License Deactivations Automation

## Slide 18

Summary

dbt models running in either the CI/CD workflows or airflow dags will be routed to a consolidated set of sized warehouses based on the compute needs of that query.

Details

This will free up analytic engineers from maintaining warehouse configurations

This reduces wasted warehouse uptime across domains and reduces the additional overhead on maintaining several warehouses across domains .

All repos on V2 architecture are enabled

For V1 architecture we are following a phased approach and its already implemented several of the repos.

Forward Action

This has been battle-tested in the Finance domain and the next phase will include Supply Chain , CDO and Syndicated repos from DP1 Architecture.

You can reach out to dp_warehousing_owners@colpal.com for any questions/concerns or for adding to the exception list for specific models

Build: Snowflake Warehouse Utilization Consolidation

| DP1 (V1) warehouses | DP2 (V2) warehouses |

| --- | --- |

| CP_DBT_XSMALL_WH | CP_DBT_XSMALL_WH_V2 |

| CP_DBT_SMALL_WH | CP_DBT_SMALL_WH_V2 |

| CP_DBT_MEDIUM_WH | CP_DBT_MEDIUM_WH_V2 |

| CP_DBT_LARGE_WH | CP_DBT_LARGE_WH_V2 |

## Slide 19

Summary

We are centralizing all dbt Docker environments into a single, managed base image. This will eliminate dependency conflicts, reduce maintenance, and improve CI/CD stability across all analytics projects.

Details

We have developed a repository of centralized base dbt images and enhanced our CI/CD processes to layer your dbt project on top of those images.

Forward Action

Review our usage guide, Upgrading to Centralized Dockerfile Deployments for instructions on how to update your Dockerfile to understand these changes and how to configure them in your repos.

Build: Centralized dbt Dockerfile

## Slide 20

Summary

When a model in the marts layer in Curated and Consumption databases is modified, your Pull Request will now show the impacted downstream models which belongs to other domains.

Details

Reports impact models which are cross domain (with a depth of 1).

This helps with the impact analysis as any schema changes or transformations in the upstream models are accurately captured.

Is being re-released with several important backend RBAC and security enhancements.

Will soon be enhanced to send notifications to relevant stakeholders when data changes via email.

Forward Action

Will be directly integrated into dbt common V2, requiring no additional repo changes.

Developers to alert the corresponding repo owners/application owners which are being impacted by their changes where further remediation may be required.

Build: CI/CD Lineage Impact Integration

## Slide 21

Summary

Dbt docs generation workflow is decoupled from the main CI/CD pipeline and runs on a separate schedule

Details

Improves CI/CD performance as your build steps will run faster thus making your code deployment quicker.

Developers will have the flexibility to customize the documentation scheduling directly within their own repositories, giving them control over how and when their documentation is refreshed.

Forward Action

Repo owners can setup this workflow as per this template and can be scheduled to run or run manually if required . You can refer this to understand more on the workflow.If you face any issues in implementing this you can reach out to dp_warehousing_owners@colpal.com.

Build: Decoupling of dbt docs workflow for V2

## Slide 22

Summary

We have updated the GCS_to_SF v3 container to use permanent, centrally-managed Snowflake stages instead of creating temporary ones on every run. This change aligns the container with our platform infrastructure-as-code standards.

Details

The container's current practice of creating ephemeral stages does not conform to our IAC standards and can lead to unexpected results.

As a result we have upgraded the container to determine whether the run is on DP1 or DP2 architecture and use a set of terraform deployed stages for all DP2 runs. DP1 runs, and how it handles stages, will remain unchanged.

Forward Action

Check out our usage guide here (Guide: Using External Stages & File Formats for Ingestion in Snowflake) and see this PR 2213 For full changeset reference

Build: Persistent Snowflake Stages

## Slide 23

Data Visualization

## Slide 24

Summary

The main intention of the design review document and process is just to make sure all the development and enhancement activities are smooth and in alignment with the colgate strategy.

A design review is highly required before any major developments, projects, or initiatives related to or within DV tools.

Details

A Project Design Review must be completed:

Before the beginning of  New Development or Migration of reports

Once you have Sign-off from Business for Test/POC Report before moving it to Production

Forward Action

The extended guide can be viewed here.

Any additional questions may be sent to DOMO/Sigma Admins.

Docs: DV Project Design Review Guide

## Slide 25

Summary

This document serves as a checklist for users looking to request an upgrade to analyst role within Sigma.

The Analyst role is responsible for supporting decision-making by creating, customizing, and sharing analytical reports with a larger team or audience.

Details

An analyst role requestor must provide a valid business use case with details around reason for upgrade and which functionality of the role they need access to.

Analysts focus on utilizing available datasets, sharing insights, and empowering data-driven decisions within their area of responsibility, all while adhering to data governance and license management policies

Forward Action

The full document can be found here.

Any additional questions may be sent to Sigma Admins.

Docs: Sigma Checklist for Requesting Analyst Role

## Slide 26

Summary

This document serves as a comprehensive guide for individuals currently in or new to the Connection Manager role.

It outlines the expectations regarding their responsibilities in supporting their teams and domains, as well as the access required to fulfill these duties effectively.

Details

The primary feature to be aware of when requesting CM role is to be aware that Custom SQL is not to be utilized within Sigma.

The role comes with team-support responsibilities as well as higher permissions to refresh and support connection based requests for lower role users

Forward Action

The full guide can be found here.

Any additional questions may be sent to Sigma Admins.

Docs: Sigma Connection Manager Onboarding & Responsibilities Guide

## Slide 27

Summary

This document outlines the standard procedure and requirements for requesting a new Sigma connection creation or for gaining access to an existing one.

Following these guidelines ensures consistency, security and proper governance for all data connections with the Sigma platform.

Details

In order for a request to an existing or to be granted, there must be a full-time GIT Domain-Owner’s approval behind the request.

All new requests must undergo a DV project design review.

Forward Action

The full checklist can be found here.

Any additional questions may be sent to Sigma Admins.

Docs: Sigma Checklist for Creation/Request of a Connection

## Slide 28

Summary

This best practice guide covers the recommended naming scheme for any new or existing connections, datasets, data models, workbooks, and more.

The pre-approved guidelines help users quickly understand the environment, team, project, etc .

Details

The major changes for this release revolve around naming recommendations for Sigma Teams.

Going forward, domains and divisions must be highlighted in the name of teams for easy reference and identification.

The layout to be followed: Tool Name | {Domain/Division} | {Total User}

Forward Action

For details and examples, please refer to this sheet.

Any additional questions may be sent to Sigma Admins.

Docs: Sigma Naming Conventions Version 2.0

## Slide 29

Summary

Certification ensures content is reliable, authoritative, and compliant with governance—providing a single source of truth for decision making.

Details

Certified content is reviewed, verified by business experts (SPOCs), and ready to use.

Certification types:

Company Certification: For organization-wide use; highest level of vetting, requires Domo Admin approval, especially for confidential data.

Department Certification: For category or business unit-certified content.

Certified content helps users find and trust the best data resources.

Forward Action

Use certified content for critical reporting and analytics.

To enable certification for a new business unit or content type, contact your Domo Champion.

Always prefer certified content as your single source of truth.

For more information, refer to this document.

Docs: DOMO Certification for Datasets & Cards

## Slide 30

Summary

Seamless integration enables Atlan to catalog and manage all Sigma and Domo dashboards, consolidating analytics assets, streamlining data governance, and enhancing discovery for better data-driven decision making.

Details

Centralizes all dashboards in Atlan for unified search and discovery.

Enables tracking of data lineage and conducting impact analysis—crucial for change management and upgrades.

Allows export of upstream/downstream asset lists, helping with audit and analysis.

Dashboard ownership can be updated in Atlan by stewards or owners.

Chrome Extension supports easy navigation between Atlan and BI platforms (Sigma/Domo).

Example Use Case: Data Engineers can trace the origin of datasets used in dashboards, identifying affected assets before making changes.

Forward Action

Promote adoption through team training and communication.

Encourage regular cataloging and ownership updates in Atlan.

Utilize lineage and impact analysis features for all significant platform changes.

For more details, kindly refer to this document

Docs : Atlan & Sigma/Domo Integration

## Slide 31

Thank you!

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [spicy-mint-4-release-deck__image39.png](../assets/spicy-mint-4-release-deck__image39.png)
- [spicy-mint-3-release-deck__image43.jpg](../assets/spicy-mint-3-release-deck__image43.jpg)
- [spicy-mint-4-release-deck__image48.png](../assets/spicy-mint-4-release-deck__image48.png)
- [spicy-mint-3-release-deck__image5.png](../assets/spicy-mint-3-release-deck__image5.png)
- [spicy-mint-3-release-deck__image25.png](../assets/spicy-mint-3-release-deck__image25.png)
- [spicy-mint-3-release-deck__image58.png](../assets/spicy-mint-3-release-deck__image58.png)
- [spicy-mint-4-release-deck__image38.png](../assets/spicy-mint-4-release-deck__image38.png)
- [spicy-mint-4-release-deck__image60.jpg](../assets/spicy-mint-4-release-deck__image60.jpg)
- [spicy-mint-4-release-deck__image30.png](../assets/spicy-mint-4-release-deck__image30.png)
- [spicy-mint-4-release-deck__image47.png](../assets/spicy-mint-4-release-deck__image47.png)
- [upgrading-to-centralized-dockerfile-deployments__image1.png](../assets/upgrading-to-centralized-dockerfile-deployments__image1.png)
- [spicy-mint-3-release-deck__image11.png](../assets/spicy-mint-3-release-deck__image11.png)
- [spicy-mint-3-release-deck__image19.png](../assets/spicy-mint-3-release-deck__image19.png)
- [spicy-mint-3-release-deck__image6.png](../assets/spicy-mint-3-release-deck__image6.png)
- [spicy-mint-4-release-deck__image59.jpg](../assets/spicy-mint-4-release-deck__image59.jpg)
- [spicy-mint-4-release-deck__image54.png](../assets/spicy-mint-4-release-deck__image54.png)
- [spicy-mint-4-release-deck__image58.jpg](../assets/spicy-mint-4-release-deck__image58.jpg)
- [spicy-mint-5-release-deck__image8.jpg](../assets/spicy-mint-5-release-deck__image8.jpg)
- [spicy-mint-4-release-deck__image51.png](../assets/spicy-mint-4-release-deck__image51.png)
- [spicy-mint-4-release-deck__image35.png](../assets/spicy-mint-4-release-deck__image35.png)
- [spicy-mint-4-release-deck__image55.jpg](../assets/spicy-mint-4-release-deck__image55.jpg)
- [spicy-mint-3-release-deck__image1.png](../assets/spicy-mint-3-release-deck__image1.png)
- [spicy-mint-3-release-deck__image24.png](../assets/spicy-mint-3-release-deck__image24.png)
- [spicy-mint-4-release-deck__image56.jpg](../assets/spicy-mint-4-release-deck__image56.jpg)
- [spicy-mint-4-release-deck__image1.png](../assets/spicy-mint-4-release-deck__image1.png)
- [spicy-mint-4-release-deck__image45.png](../assets/spicy-mint-4-release-deck__image45.png)
- [spicy-mint-4-release-deck__image31.png](../assets/spicy-mint-4-release-deck__image31.png)
- [spicy-mint-3-release-deck__image23.png](../assets/spicy-mint-3-release-deck__image23.png)
- [spicy-mint-3-release-deck__image21.png](../assets/spicy-mint-3-release-deck__image21.png)
- [spicy-mint-4-release-deck__image32.png](../assets/spicy-mint-4-release-deck__image32.png)
- [spicy-mint-3-release-deck__image57.png](../assets/spicy-mint-3-release-deck__image57.png)

# External links found in the source

- https://docs.google.com/presentation/d/1U7OHonUilIWMCWAjV1YJoyTcJc5J8L40JEClM0iRIWo/edit?slide=id.g336650bd85a_0_25#slide=id.g336650bd85a_0_25
- https://docs.google.com/presentation/d/160mLgoLJASy_awwwnSMuSE3z9OCwObmr79U6WwqRyxs/edit?slide=id.g36dd931d490_1_0#slide=id.g36dd931d490_1_0
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40747235
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40770126
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40819428
- https://docs.google.com/document/d/16ha8h4nWJOtJ2aC0KHugdHtJ7w25oZ_wR0TwwffOqKQ/edit?tab=t.0#heading=h.edoppad0sauz
- https://docs.google.com/document/d/16ha8h4nWJOtJ2aC0KHugdHtJ7w25oZ_wR0TwwffOqKQ/edit?usp=sharing
- https://github.com/jeffersonngu/airflow-containers/tree/master/containers/gcs_to_sf_v3
- https://github.com/jeffersonngu/airflow-containers/tree/master/containers/sf_to_gcs
- https://github.com/colpal/airflow-containers
- https://docs.snowflake.com/en/user-guide/key-pair-auth
- https://github.com/colpal/airflow-containers/pull/2196
- https://www.snowflake.com/en/blog/blocking-single-factor-password-authentification/
- https://onfirstup.com/colgate-palmolive/colgate-palmolive/contents/40928321
- https://github.com/colpal/actions-terraform/releases/tag/v2.0.0
- https://docs.google.com/presentation/d/160mLgoLJASy_awwwnSMuSE3z9OCwObmr79U6WwqRyxs/preview?rm=minimal&slide=13
- https://github.com/colpal/cloudeng-tf/tree/main/prd/cp-terraform-states#cp-terraform-states
- https://github.com/colpal/actions-terraform/tree/v2?tab=readme-ov-file#actions-terraform
- https://colgategit.freshservice.com/support/catalog/items/447
- https://clicks.socialchorus.com/ls/click?upn=u001.AKwBvSnEVSvuV-2Faa8iEMfLTRTtggnbR8tezDIgTuCwr3fxCsiFSw8Am68pP6eThcsC4Gu9CHqogdP-2FahL14wlsMxZkY60xQ6CxnGtnC5Slb-2BOiejXK6-2BvBxrrJT8nhiqp6hK5vbVo-2FXtNH70q4teBQ-3D-3Dw8Yd_zfrV09GDEdm-2FEGM-2BnLrzSdIWFAMEmQEh-2FlvM6pIYKObaHlTGXD-2BRHrCdYVC9zYNgvZGiWTssCMjK513JiA9Z30-2FlKE6jz9bjOEuwrI7qKm1vN4-2Faw4RPPKmPG6-2FQFJIu1xdMPk897juYB5fJ3iux8LzFLSgOaPWbATcVxrBYWrwJ7cMHpFNKC5bzs7aUcgOkRwHNsAgIYs2KzhHqEer3Xz-2Fl6f2FwE-2F0fidQ-2FwHiPI13rp4xJv6RhXFG-2F5BcGkER-2FHTkZyTJwM7M-2FOyBIefyaT7hkCULEaoE7z7zkvTsG082Y3JQU4uZ-2FbPC4ogJoGqhK-2BVWMRYsUY4xng1IZ8OWbM7i6aH5lCjHO-2B41yHGVwjkwbqqsvm8-2F3zhbt0xnuognyotx-2FkB-2FBE-2B0hcN9JMJ1T46brPDT4kxy414tf2fmnPOoKAOOh0tOQ9W2jyGPq7OmIMy-2Beq9iRup3Kw-2F1TrmwqrXPbCyokqY0iwENNYAu-2Bal6xD94Zi5nTwMCPr2UUJXZ-2B8fYB5hHHE6d8izJPsOQMX98JgJ-2FMVMOAfvkWenmCMm0L3aXS7AjlkQOEf8eBVNQ
- https://docs.google.com/spreadsheets/d/1Iwj_8SKTQbXnQeTsUn8v9VKMR9iFmqMQYCjdPNORcHQ/edit?gid=981136881#gid=981136881
- https://docs.google.com/document/d/1TLojVk5NUvWDe-12QtmWTd9Mv_R7hlz5LvV7eti_2rA/edit?tab=t.0
- https://docs.google.com/document/d/1GW7k0a3BBN2txpzU4avmxq3R3dK0uyNXiFb8oK0-FMc/edit?tab=t.0
- https://github.com/colpal/cp-data-engineering-template/blob/master/.github/workflows/dbt-docs-scheduler.yaml
- https://docs.google.com/document/d/1CDztyTAAwynSiJWqWRh8I6-aWxU015Vo/edit
- https://docs.google.com/document/u/0/d/1A4yVeg6ROvgSwq2AfGXBYdIqLUMT2Ayi0k8gz-LmEqk/edit
- https://docs.google.com/document/d/1A4yVeg6ROvgSwq2AfGXBYdIqLUMT2Ayi0k8gz-LmEqk/edit?tab=t.0
- https://github.com/colpal/airflow-containers/pull/2213
- https://docs.google.com/document/d/1FLIG2XgZGni2ebZf2p40dE4FGg9JtWlq1AdidNkkPGE/edit?usp=sharing
- https://docs.google.com/document/d/1_UaLQZBoyHBWfdqHqxARaG10yTWAvUZ1Dld_92SAnNk/edit?usp=sharing
- https://docs.google.com/document/d/1UO3GobJJ563Ri6MJ0eLQya00Lvrifs0zvFfypa1mGV8/edit?usp=sharing
- https://docs.google.com/document/d/10jVTuCeRxe36V3queOp0517NIFTIXqYhZ-2zEsVhi9U/edit?usp=sharing
- https://docs.google.com/spreadsheets/d/1LF5SOPDuJLyhnxuGoePWfQyrMhay_HUMZbQYNt6GNKQ/edit?usp=sharing
- https://docs.google.com/presentation/d/1Kk-lBpUo-kK9Vy3awZ3am5Pvvzhzlwy0dSEA119MS54/edit?usp=sharing
- https://docs.google.com/document/d/13iwg_3mUhA2cmZPKQwX0VEqeH4Ytlqic4kS6cXjmik8/edit?usp=sharing

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## spicy-mint-4-release-deck__image39.png

Access diagram comparing DP 1 (V1) yellow databases vs DP 2 (V2) blue databases across Snowflake Prod (top, dark red) and Dev (bottom, pink). V1 schemas use PROD_/DEV_ SC_SBX, SC_RAW, SC_HUB prefixes; V2 uses SC_SBX, SC_RAW, SC_CUR, SC_CON. Green arrow V1→V2 labeled READ OK!; red arrow V2→V1 labeled READ NOT ALLOWED. Notes V1/V2 Branch Protection Rules between tiers.

## spicy-mint-3-release-deck__image43.jpg

Decorative photograph of snow-covered mountains, trees, and a winding road under a bright overcast sky. No text or diagram content.

## spicy-mint-4-release-deck__image48.png

Web UI "DBT DOCS" with Colgate-Palmolive header and search box. Table columns: DBT DOCUMENTATION (links analytics-cdo, analytics-ex, analytics-fin, analytics-git, analytics-lrc), ENVIRONMENT (dev), DESCRIPTION, OWNER, CONTACT, DBT_VERSION, LAST_UPDATED (dates such as 2025/10/08). Registry of dbt documentation sites.

## spicy-mint-3-release-deck__image5.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image25.png

Solid red background with a subtle halftone dot texture. No text, labels, or diagram elements—decorative slide background only.

## spicy-mint-3-release-deck__image58.png

Decorative architectural interior photograph (mirrored cone structure and louvered elements, warm sepia tones). No text or technical diagram.

## spicy-mint-4-release-deck__image38.png

Colgate-Palmolive "SPICY MINT 4 DATA PLATFORM RELEASE" title slide for Q4 2025 on dark teal circuit background. CP logo and company name top left; chili, mint, coding laptop, database-to-cloud arrow graphics as in prior release branding.

## spicy-mint-4-release-deck__image60.jpg

Four professionals in a sunlit conference room with a city view; a wall display shows a software/dev dashboard—file tree and code panes, circular gauges, and a multi-colored bar chart. People use laptops and tablets at the table. Illustrates collaborative data-platform or engineering review; on-screen text is mostly illegible.

## spicy-mint-4-release-deck__image30.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-4-release-deck__image47.png

Architecture slide DPB-1897: Standardized GCS to Snowflake Loading, BEFORE vs AFTER. Before: GCS → GCS to SF Container (Airflow) → Snowflake Table with ephemeral stage created/dropped each run (DROP STAGE marked X). After: same flow but Terraform-Managed Snowflake Stage (persistent, wrench icon). Legend keys for BICS, containers, Snowflake, Terraform-managed (image contains minor typos in labels).

## upgrading-to-centralized-dockerfile-deployments__image1.png

Google Cloud Console Artifact Registry page Images for dbt-common in project cp-artifact-registry region us-east4, format Docker Standard. Table lists images custom-image, dbt-docker-img, dbt-docker-img-v2, and flask-app with created/updated dates (2024–2025). Actions include Delete, Edit repository, Setup instructions, Copy path. Shows centralized docker image repository inventory for dbt-related builds.

## spicy-mint-3-release-deck__image11.png

Stock illustration for data science: a suited person holds an open palm under floating cyan gears and HUD-style charts on a dark blue world-map background. Large heading text reads "DATA SCIENCE." A left-side bullet list includes ALGORITHM, ANALYSIS, STRATEGY, INNOVATION, SOLVING, STRUCTURE, PROCESS, and VISION. Icons suggest targets, buildings, and atoms. The image conveys analytics and automation themes rather than a specific system diagram.

## spicy-mint-3-release-deck__image19.png

Colgate-Palmolive release title slide on a dark teal circuit-board background. Header shows the CP logo and "COLGATE-PALMOLIVE." Main title: "SPICY MINT 3" with subtitle "DATA PLATFORM RELEASE" in teal. Footer text: "Q3 2025." Graphics include mint leaves, a red chili, a laptop with code, a stacked database cylinder, an upward red arrow, and a cloud icon suggesting cloud data movement.

## spicy-mint-3-release-deck__image6.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-4-release-deck__image59.jpg

Concept image linking infrastructure to monitoring: a glass server rack with blue LEDs and fiber cables connects to a tablet showing a dark dashboard (bar chart, line graph, circular gauge). A white line with nodes bridges rack and tablet. Blurred modern office background—real-time hardware-to-metrics visualization metaphor.

## spicy-mint-4-release-deck__image54.png

Integration diagram: central glowing "Atlan" node with circuit-like teal/orange lines connecting to Sigma Computing (spreadsheet UI, upper left) and Domo (dashboard UI, lower right). Decorative neural-network background; shows Atlan as metadata hub between BI tools.

## spicy-mint-4-release-deck__image58.jpg

Stock photo of six people applauding after a release in a glass-walled office. A monitor reads “Update Released Successfully!” with a large green checkmark; laptops on the table show IDE-style code. A man in a gray blazer points at the screen. A wall sign says “COMPANY.” Celebratory software-deployment metaphor.

## spicy-mint-5-release-deck__image8.jpg

Decorative logo/icon; no substantive diagram text.

## spicy-mint-4-release-deck__image51.png

Before/after diagram DPB-1220: Automated Cross-Domain Lineage Impact Analysis in CI/CD. Before: dbt change in Domain A leads through manual lineage/tribal knowledge (red X) to missed impact and broken downstream marts. After: CI/CD pipeline consumes dbt manifest.json and Snowflake lineage views and posts PR alerts for downstream impact in domains B/C (green check). Legend maps blue platform, light blue dbt models, green automation, red problems.

## spicy-mint-4-release-deck__image35.png

CI log "Run Deactivation script DRY_RUN": pip install ./ci/dbt_cloud_deactivate_users/requirements.txt, argparse installed. Script start lists users inactive 90+ days with last-login dates (e.g., Simran Agrawal 2022-10-03, Tommathew Thomas 2022-09-29, Siddharth Maheshwari 2022-06-14, and others). Dry-run user deactivation workflow sample.

## spicy-mint-4-release-deck__image55.jpg

Stock photo of an analyst at a desk with multiple monitors showing blue-themed dashboards (donut charts, bar charts, tables). Woman writes in a notebook; printed charts on desk. Illustrates data-platform analytics work; UI text not legible.

## spicy-mint-3-release-deck__image1.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark in italic script with red smile curve on black background.

## spicy-mint-3-release-deck__image24.png

Marketing banner for Colgate-Palmolive "SPICY MINT DATA PLATFORM RELEASE" on a blue tech-themed background with city silhouettes. CP branding at top left; "SPICY MINT" in white and "DATA PLATFORM RELEASE" in yellow. Illustrations mirror the release theme: chili and mint leaves, coding laptop, database stack, circuit lines, upward arrow into a cloud.

## spicy-mint-4-release-deck__image56.jpg

Stock photo of five colleagues around a horizontal touch-screen table in a high-rise office at dusk. The screen shows a dark analytics UI with pie and donut charts, bar charts, a line trend, and a radar chart. A woman in a blue blazer points at the display with a stylus while others gesture at the data; laptops, tablets, and printed charts sit on the table. No readable chart labels—illustrates collaborative BI review.

## spicy-mint-4-release-deck__image1.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-4-release-deck__image45.png

CI log continuation for dbt_cloud_deactivate_users DRY_RUN: reports total 249 users not logged in 90 days. License summary—Total 200, In Use 405, Available 0, Over Limit True. Ends "User deactivation script run completed."

## spicy-mint-4-release-deck__image31.png

Cover slide matching Q3 deck format: "Data Engineering & Analytical Engineering Airflow Standards & Best Practices," Spicy Mint Q4 2025 released Oct 14, 2025, last updated Oct 10, 2025. Airflow and GitHub logos, red dot-chain graphic, Colgate data platforms footer.

## spicy-mint-3-release-deck__image23.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-3-release-deck__image21.png

Decorative logo/icon; no substantive diagram text.

## spicy-mint-4-release-deck__image32.png

GitHub merged PR #7043 "Access request for dbt_developer": manan-gupta-colpal into colpal:develop, merged Aug 27 by tessemam. Timeline shows tessemam approval for git-analytics-team, github-actions bot validation pass, commits including DPB-1698 service account name fix and access request, force-push note, merge commit d8055d6 with 3 checks passed.

## spicy-mint-3-release-deck__image57.png

Mostly blank white circle on black background; no text or diagram. Decorative shape or mask element.

[^src-839954]: Spicy Mint 4 Release Deck.pptx
