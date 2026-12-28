---
type: Playbook
title: "Upgrading to Centralized Dockerfile Deployments"
description: "Knowledge extracted from Upgrading to Centralized Dockerfile Deployments.docx."
tags: [playbook]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-85c37d
    resource: "file://source-documents/Upgrading to Centralized Dockerfile Deployments.docx"
    title: "Upgrading to Centralized Dockerfile Deployments.docx"
---

This concept was extracted from the source Office document `Upgrading to Centralized Dockerfile Deployments.docx` in `source-documents/`.[^src-85c37d]

# Content

Colgate-Palmolive GIT - Data Platforms Warehousing

DBT Version Upgrade Process

Last Updated : May 20, 2026

## 1. Process Overview

A new process for dbt-core version upgrades is being implemented using the dbt-common release framework, which will concurrently support three dbt-core versions.

Repository owners are required to upgrade their dbt versions twice a year to leverage new features.

Bug fixes and security upgrades will be limited exclusively to the two most recent versions (latest and stable).

The dbt-common framework publishes dbt Docker images installing dbt-core, dbt–snowflake and their dependencies and deploys it to the Artifact Registry.

In ensuring a smooth transition to this framework, we will maintain the following images on launch on this framework in Spicy Mint 6.

Note: In approximately six months, we will transition to maintaining exactly three versions at all times: beta, stable and legacy. This gives teams one year to bring their repo up to a released version, and ensures that teams can fall no more than one version behind.

Phases of the Framework: The framework includes planned beta testing, rollout, and deprecation periods to facilitate smooth transitions.

Beta Testing Phase: This phase is scheduled for 12 weeks and will be conducted in the development (dev) instance with select repos.

Rollout/Cutover Phase: This phase will be conducted over 6 weeks in both the development (dev) and production (prod) instances.

Deprecation Phase: After approximately six months a beta version will be promoted to stable, the old stable version will move to legacy and the legacy version will be removed from the Artifact Registry.

## 2. Steps to be followed by application teams

Steps for Application Repositories

To use the centralized DBT image, your application repository needs to be updated with the following changes:

Modify the Dockerfile:

Update the Dockerfile inside your dbt folder to reference the `dtbt-docker` image as the base image.

Note that DP 1.0 and DP 2.0 implementations reference their own images, dbt-docker-img and dbt-docker-img-v2, respectively.

This eliminates the need to install DBT packages from scratch.

For an In-platform example of a modified Dockerfile see : https://github.com/colpal/analytics-git/blob/feature/upgrade-dockerfile/dbt/Dockerfile

Reference code :

# dbt/Dockerfile

ARG DBT_VERSION_TYPE=1.11

FROM us-east4-docker.pkg.dev/cp-artifact-registry/dbt-common/dbt-docker-img-v2:${DBT_VERSION_TYPE}

ENV DBT_VERSION_TYPE=${DBT_VERSION_TYPE}

RUN echo "${DBT_VERSION_TYPE}"

# Profiles Directory

RUN mkdir .dbt

WORKDIR .dbt

COPY profiles.yml .

# Set environment variables

ARG DBT_RUN_ID=not-set \

DBT_SF_WAREHOUSE=not-set \

DBT_SF_CUR_DEPLOY_ROLE=not-set \

DBT_SF_CON_DEPLOY_ROLE=not-set \

DBT_SF_DATABASE_CUR=not-set \

DBT_SF_DATABASE_CON=not-set \

DBT_SF_DATABASE_CUR_PD=not-set \

DBT_SF_DATABASE_CON_PD=not-set \

DBT_SF_DATABASE_RAW=not-set \

DBT_SF_SCHEMA=not-set \

DBT_ARTIFACTS_DATABASE=not-set \

DBT_ARTIFACTS_SCHEMA=not-set \

DBT_SF_ACCOUNT=not-set \

DBT_SF_REGION=not-set \

DBT_SF_ENV=not-set

ENV DBT_RUN_ID=$DBT_RUN_ID \

DBT_SF_WAREHOUSE=$DBT_SF_WAREHOUSE \

DBT_SF_CUR_DEPLOY_ROLE=$DBT_SF_CUR_DEPLOY_ROLE \

DBT_SF_CON_DEPLOY_ROLE=$DBT_SF_CON_DEPLOY_ROLE \

DBT_SF_DATABASE_CUR=$DBT_SF_DATABASE_CUR \

DBT_SF_DATABASE_CON=$DBT_SF_DATABASE_CON \

DBT_SF_DATABASE_CUR_PD=$DBT_SF_DATABASE_CUR_PD \

DBT_SF_DATABASE_CON_PD=$DBT_SF_DATABASE_CON_PD \

DBT_SF_DATABASE_RAW=$DBT_SF_DATABASE_RAW \

DBT_SF_SCHEMA=$DBT_SF_SCHEMA \

DBT_ARTIFACTS_DATABASE=$DBT_ARTIFACTS_DATABASE \

DBT_ARTIFACTS_SCHEMA=$DBT_ARTIFACTS_SCHEMA \

DBT_SF_ACCOUNT=$DBT_SF_ACCOUNT \

DBT_SF_REGION=$DBT_SF_REGION \

DBT_SF_ENV=$DBT_SF_ENV \

DBT_DIR=/dbt

# Set working directory

WORKDIR $DBT_DIR

COPY . .

RUN dbt deps

WORKDIR /



Other steps, such as moving relevant DBT project files into the container, will remain the same as the current process.

For guidance and clarifications contact dp_warehousing_owners@colpal.com

After installing the dbt dockerfile to select an image from our artifact registry, without changing the version type (which ensure that the repo retains its original dbt-core version) the application teams will then update the DBT_VERSION_TYPE variable to the new version (e.g., "1.11") within the deploy_dbt.yml workflow in their child repository as seen in the example below.

name: DBT Common

on:

pull_request:

branches:

- master

- develop

types:

- opened

- synchronize

- ready_for_review

- reopened

push:

branches:

- master

- develop

permissions:

id-token: write

contents: read

pull-requests: write

issues: write

jobs:

common_deploy_dbt:

name: Run DBT deployment

uses: colpal/dbt-common/.github/workflows/deploy-dbt.yaml@v2

with:

DBT_VERSION_TYPE: "1.11"

DBT_METRICS_ENABLED: true



Colgate-Palmolive GIT - Data Platforms Warehousing

Upgrading to Centralized Dockerfile Deployments

17th SEP 2025

# OVERVIEW

# In efforts to standardize packages and maintain consistent version management between DBT deployments across repos, we have created a centralized DBT image. The image is built in and deployed from the dbt-common repository.

# Images

The Docker image `dbt-docker-img`  includes dbt-core and dbt snowflake packages, with version control for dev and prod environments.

For Pre-Spicy Mint Architecture (i.e. DP 1 aka V1), the dev and prod environments are mapped to version 1.8.4.

For Post-Spicy Mint Architecture (DP 2.0 aka V2), the dev and prod environments are mapped to version 1.9.0

Future iterations will increment these versions on a bi-annual (twice a year basis) as well as additional tags to allow greater flexibility in testing newer available dbt versions before release.

Steps for Application Repositories

To use the centralized DBT image, your application repository needs to be updated with the following changes:

Modify the Dockerfile:

Update the Dockerfile inside your dbt folder to reference the `dtbt-docker` image as the base image.

Note that DP 1.0 and DP 2.0 implementations reference their own images, dbt-docker-img and dbt-docker-img-v2, respectively.

This eliminates the need to install DBT packages from scratch.

Example of a modified Dockerfile:

# Declare DBT Image Variable

ARG COMMON_DBT_IMG_ENV=dbt_env

# Download Centralized Image

FROM us-east4-docker.pkg.dev/cp-artifact-registry/dbt-common/dbt-docker-img:${COMMON_DBT_IMG_ENV}

ENV COMMON_DBT_IMG_ENV=${COMMON_DBT_IMG_ENV}

RUN echo "${COMMON_DBT_IMG_ENV}"

RUN mkdir .dbt

WORKDIR .dbt

COPY profiles.yml .

# Set environment variables

ARG DBT_RUN_ID=not-set

ENV DBT_RUN_ID=$DBT_RUN_ID

ARG DBT_ARTIFACTS_DATABASE

ENV DBT_ARTIFACTS_DATABASE=$DBT_ARTIFACTS_DATABASE

ARG DBT_ARTIFACTS_SCHEMA

ENV DBT_ARTIFACTS_SCHEMA=$DBT_ARTIFACTS_SCHEMA

ENV DBT_DIR /dbt

# Set working directory

WORKDIR $DBT_DIR

COPY . .

RUN dbt deps

WORKDIR /



Other steps, such as moving relevant DBT project files into the container, will remain the same as the current process.

For guidance and clarifications contact dp_warehousing_owners@colpal.com

May 20, 2026

Deprecate v1 Usage Guide

Add v2 Usage Guide

Introduces legacy2 tag.

Update tagging framework with dbt versions as of date : stable 1.10 → 1.11, beta 1.11 → 1.12.

Add framework rollout note: legacy2 is temporary to support migration of v1 repos, will not be maintained going forward.

Adds Dockerfile change guidance to “Steps to be followed by the Application Team” section

Add in-line reference code, add link to Prod GIT example

| Channel | Purpose | Example pin for versions as of : May 20, 2026 |

| --- | --- | --- |

| legacy2 | Versions supported for V1 Architecture | <1.9 |

| legacy | Previous supported version; deprecated on next promotion | 1.9 |

| stable | Current recommended production version | 1.10 |

| beta | Next candidate version under validation | 1.12 |

|  |  |  |

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [upgrading-to-centralized-dockerfile-deployments__image1.png](../assets/upgrading-to-centralized-dockerfile-deployments__image1.png)
- [upgrading-to-centralized-dockerfile-deployments__image6.png](../assets/upgrading-to-centralized-dockerfile-deployments__image6.png)
- [upgrading-to-centralized-dockerfile-deployments__image5.png](../assets/upgrading-to-centralized-dockerfile-deployments__image5.png)

# External links found in the source

- https://github.com/colpal/analytics-git/blob/feature/upgrade-dockerfile/dbt/Dockerfile

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## upgrading-to-centralized-dockerfile-deployments__image1.png

Google Cloud Console Artifact Registry page Images for dbt-common in project cp-artifact-registry region us-east4, format Docker Standard. Table lists images custom-image, dbt-docker-img, dbt-docker-img-v2, and flask-app with created/updated dates (2024–2025). Actions include Delete, Edit repository, Setup instructions, Copy path. Shows centralized docker image repository inventory for dbt-related builds.

## upgrading-to-centralized-dockerfile-deployments__image6.png

GCP Artifact Registry Digests for dbt-docker-img (v1 line), Versions tab. Digests include tags 1.8.4 and dev on e94d07dd71ba, prod on fa992c621f2f, and commit-hash tag on 4df9f03dd4cc; sizes about 303.7–303.8 MB; dates show Aug 2025 create and recent update 8 days ago. Documents legacy image tagging before or alongside migration to centralized Dockerfile deployments.

## upgrading-to-centralized-dockerfile-deployments__image5.png

GCP Artifact Registry Digests for dbt-docker-img-v2, Versions tab, Hide OCI alternative artifacts enabled. Table rows show digest hashes, tags including 1.9.0 and dev on one digest, prod on another, plus untagged and hash-only tags; virtual size about 292.4 MB; created/updated Aug 2025. Used to compare semver and environment tags on the v2 dbt image line.

[^src-85c37d]: Upgrading to Centralized Dockerfile Deployments.docx
