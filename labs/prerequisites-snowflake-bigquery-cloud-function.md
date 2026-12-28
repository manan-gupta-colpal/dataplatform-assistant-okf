---
type: Playbook
title: "Prerequisites: Snowflake, BigQuery, Cloud Functions"
description: "Prerequisites before lab/cloud-function work on Snowflake and BigQuery."
tags: [lab, snowflake, bigquery, playbook]
generated: { by: "cursor/composer", at: "2026-12-28T11:38:37Z" }
sources:
  - id: src-fbbc1f
    resource: "office://Prerequisites-snowflake-bigquery-cloud-function.docx"
    title: "Prerequisites-snowflake-bigquery-cloud-function.docx"
---
This concept covers **Prerequisites: Snowflake, BigQuery, Cloud Functions**. Knowledge is grouped by topic (not by source document).[^src-fbbc1f]

# Content

Prerequisites for Snowflake BigQuery Cloud Function

Before adding a domain or division to the Iceberg → BigQuery Cloud Function across Dev and Prod, complete the prerequisites below. Do not open the Cloud Function config PR until they are done.

# Overview

The centralized Cloud Function lives in data-platforms-infrastructure and syncs Iceberg metadata in GCS to BigQuery external tables. Domain/division onboarding is primarily a domains.json config change — but GCP / Snowflake prerequisites must already exist outside that PR.

## Recommended sequence

Iceberg table conversion — convert CON/CUR tables to Iceberg (GCS storage for those tables is already in place when Iceberg tables exist).

GCP service accounts — request via Global Cloud Engineering (needed before the Cloud Function deploy).

Open the Cloud Function PR — only after Dev and Prod prerequisites above are complete.

# 1. Iceberg table conversion

Convert tables in your target databases to Iceberg format:

For detailed conversion steps, refer to the Iceberg Migration Document: Iceberg Migration Document

Complete this in Dev first, then Prod.

## Note: CI/CD _PD GCS paths

Iceberg builds through CI/CD PD create tables in a temporary _PD database. Snowflake hardcodes that PD database name into the GCS path. After rename into the consumer database, the path typically remains under {NAME}_CON_PD / {NAME}_CUR_PD (for example gs://dev-analytics-git-con/GIT_CON_PD/...).

That _PD path is integrated into the CI/CD pipeline and stays static unless an Airflow full refresh bypasses the _PD workflow and changes the GCS location. Airflow incremental runs do not rewrite the root path. The Cloud Function allowlist includes both {NAME}_{LAYER} and {NAME}_{LAYER}_PD roots.

# 2. GCP service accounts (for Cloud Function users)

If you want your domain/division to use the Iceberg BQ Cloud Function, you must request the required runtime service accounts and roles.

## What you do

Submit a service request to Global Cloud Engineering.

Ask them to create the runtime SAs and attach the roles below (use cloudeng-tf PR #5592 as the example).

Global Cloud Engineering opens/merges the PR in the cloudeng-tf repository to apply the IAM changes.

Wait until the SAs exist in Dev (and Prod, when ready) before opening the Cloud Function domains.json PR.

Roles reference: https://github.com/colpal/cloudeng-tf/pull/5592

## Service accounts to request

refresh-{name}-con-sa@{project}.iam.gserviceaccount.com
refresh-{name}-cur-sa@{project}.iam.gserviceaccount.com   # domains only; omit for divisions

## Roles to include in your request

On the Iceberg project (per runtime SA):

roles/bigquery.dataEditor

roles/bigquery.jobUser

organizations/775078138164/roles/CP_BigQuery_Connection_User

Also request:

Reader access on that SA’s trigger bucket dev|prd-analytics-{name}-{con|cur} (org pattern cp_storage_reader / bucket readers)

Permission for the data-platforms-infrastructure GitHub Workload Identity to use the SA (serviceAccountUser)

## Service request draft (copy/adapt)

Service request — Iceberg BQ Sync runtime SAs for {NAME}

I am onboarding {name} ({domain|division}) to the Iceberg → BigQuery Cloud Function.

Please create the following runtime service accounts and open the cloudeng-tf PR
(reference: https://github.com/colpal/cloudeng-tf/pull/5592):

Dev (cp-aat-dev-iceberg):
  - refresh-{name}-con-sa
  - refresh-{name}-cur-sa          # omit for divisions

Prod (cp-aat-prd-iceberg):
  - refresh-{name}-con-sa
  - refresh-{name}-cur-sa          # omit for divisions

Project roles (per SA):
  - roles/bigquery.dataEditor
  - roles/bigquery.jobUser
  - organizations/775078138164/roles/CP_BigQuery_Connection_User

Also:
  - Grant each SA reader on its trigger bucket
    (dev/prd-analytics-{name}-{con|cur})
  - Allow data-platforms-infrastructure GitHub Workload Identity as serviceAccountUser

# Naming conventions

GIT_CON / GIT_CUR are examples only. In official docs and requests, use DOMAIN_CON / DOMAIN_CUR or DIVISION_CON placeholders.

Examples for key fin (domain):

# Next steps

Once all prerequisites are met in Dev and Prod:

1. Open a pull request in data-platforms-infrastructure.

2. Add your domain or division to Dev first by editing gcp/development/cloud_functions/iceberg_bq_sync/domains.json. Merge and validate the Dev Cloud Function before adding the same key to gcp/production/cloud_functions/iceberg_bq_sync/domains.json.

3. Use PR #1714 as the shape of the change (append the lowercase key to domains[] or divisions[]).

4. After merge, confirm the Deploy Iceberg BQ Sync GitHub Actions workflow succeeds and that historical bootstrap completes. Then verify in BigQuery (cp-aat-dev-iceberg for Dev, cp-aat-prd-iceberg for Prod) that external tables were created for all eligible Iceberg tables in the onboarded layers:

Domains: {name}_cur and {name}_con (for example git_cur_* and git_con_* datasets)

Divisions: {name}_con only (for example hills_con_* datasets)

Spot-check that tables are EXTERNAL with Iceberg source format, and that the set of BigQuery tables matches the eligible Iceberg inventory in Snowflake for those layers.

## Checklist (in order)

☐  Iceberg conversion complete (Dev)

☐  Runtime SAs requested/created (Dev) — SR to Global Cloud Engineering → cloudeng-tf PR

☐  Iceberg conversion complete (Prod)

☐  Runtime SAs requested/created (Prod)

☐  Open Cloud Function PR only after the above changes are completed for either Dev or Prod

| Scope | What gets deployed |

| --- | --- |

| Domain (e.g. fin) | CON + CUR Cloud Functions |

| Division (e.g. hills) | CON only |

| Scope | Databases |

| --- | --- |

| Domain | DOMAIN_CON, DOMAIN_CUR (and *_PD during CI/CD PD builds) |

| Division | DIVISION_CON (and *_PD during CI/CD PD builds) |

| Env | Project |

| --- | --- |

| Dev | cp-aat-dev-iceberg |

| Prod | cp-aat-prd-iceberg |

| Placeholder | Meaning |

| --- | --- |

| DOMAIN_CON / DOMAIN_CUR | Domain consumption / curated layers |

| DIVISION_CON | Division consumption layer |

| Artifact | Name |

| --- | --- |

| Snowflake DBs | FIN_CON, FIN_CUR, plus *_PD during CI/CD PD builds |

| domains.json | "fin" in domains[] |

| Runtime SAs | refresh-fin-con-sa, refresh-fin-cur-sa |

| Cloud Functions | refresh-iceberg-metadata-fin-con, …-fin-cur |

| Trigger buckets (for SA reader grants) | dev-analytics-fin-con / …-cur, prd-analytics-fin-con / …-cur |

| Typical CI/CD PD GCS roots | FIN_CON_PD, FIN_CUR_PD |

# External links found in the source

- https://docs.google.com/document/d/1qPycTQbPfmQ-WdNZWBst0DXVa73LcW-kyHOQVNXWZ18/edit?usp=sharing
- https://github.com/colpal/cloudeng-tf/pull/5592
- https://github.com/colpal/data-platforms-infrastructure/pull/1714

[^src-118d16]: Prerequisites-snowflake-bigquery-cloud-function.docx

[^src-fbbc1f]: Prerequisites-snowflake-bigquery-cloud-function.docx
