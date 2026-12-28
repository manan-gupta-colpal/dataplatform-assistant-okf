---
type: Playbook
title: "Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use"
description: "Knowledge extracted from Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use.docx."
tags: [archived, playbook]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
status: deprecated
sources:
  - id: src-2cfb6d
    resource: "file://source-documents/Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use.docx"
    title: "Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use.docx"
---

This concept was extracted from the source Office document `Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use.docx` in `source-documents/`.[^src-2cfb6d]

This source is marked archived or superseded in its filename; treat it as historical.

# Content

Prerequisites for Snowflake BigQuery Cloud Function

Before adding a domain or division to the Iceberg → BigQuery Cloud Function across Dev and Prod, complete the prerequisites below. Do not open the Cloud Function config PR until they are done.

# Overview

The centralized Cloud Function lives in data-platforms-infrastructure and syncs Iceberg metadata in GCS to BigQuery external tables. Domain/division onboarding is primarily a domains.json config change — but GCP / Snowflake prerequisites must already exist outside that PR.

## Recommended sequence

GCS trigger buckets — must exist before Iceberg conversion (Snowflake writes Iceberg files to those external volumes).

Iceberg table conversion — convert CON/CUR tables after buckets exist.

GCP service accounts — request via Global Cloud Engineering (needed before the Cloud Function deploy).

Open the Cloud Function PR — only after Dev and Prod prerequisites above are complete.

# 1. GCS trigger buckets

Create (or confirm) the layer buckets before Iceberg conversion.

## Important: PD GCS path behavior (CI/CD)

Iceberg builds through the CI/CD PD blue-green path (sf_deploy_pd_db.py) create tables in the temporary PD database (e.g. GIT_CON_PD). Snowflake hardcodes the PD database name into the GCS path at create time. CI/CD then renames the table into the consumer database (e.g. GIT_CON), but the GCS path stays under the PD root.

Because CI/CD always creates and replaces tables via a _PD database, a CI/CD PD full refresh does not change the GCS base location — it remains the _PD path even when the logical table lives in the consumer database.

GIT example (shorthand: dev-analytics-git-con-git_con_pd / dev-analytics-git-cur-git_cur_pd):

gs://dev-analytics-git-con/GIT_CON_PD/...
gs://dev-analytics-git-cur/GIT_CUR_PD/...

The Cloud Function allowlist includes {NAME}_CON_PD / {NAME}_CUR_PD as well as {NAME}_CON / {NAME}_CUR.

Airflow incremental runs do not rewrite the root path. The GCS base location changes only on a full refresh triggered via Airflow, which bypasses the _PD database workflow used by CI/CD.

Generalize:

gs://dev-analytics-{name}-con/{NAME}_CON_PD/...
gs://dev-analytics-{name}-cur/{NAME}_CUR_PD/...   # domains only

# 2. Iceberg table conversion

After the GCS buckets exist, convert tables in your target databases to Iceberg format:

For detailed conversion steps, refer to the Iceberg Migration Document: Iceberg Migration Document

Complete this in Dev first, then Prod.

# 3. GCP service accounts (for Cloud Function users)

If you want your domain/division to use the Iceberg BQ Cloud Function, you must request the required runtime service accounts and roles.

## What you do

Submit a Fresh service request to Global Cloud Engineering.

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

Reader access on that SA’s trigger bucket (org pattern cp_storage_reader / bucket readers)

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

1. Open a pull request in data-platforms-infrastructure repo.

2. Prefer shipping Dev gcp/development/.../domains.json first, validate, then Prod.

3. Use PR #1714 as the shape of the change (append the lowercase key to domains[] or divisions[]).

4. After merge, confirm the Deploy Iceberg BQ Sync workflow succeeds and historical bootstrap runs.

## Checklist (in order)

☐  GCS buckets exist (Dev)

☐  Iceberg conversion complete (Dev)

☐  Runtime SAs requested/created (Dev) — SR to Global Cloud Engineering → cloudeng-tf PR

☐  GCS buckets exist (Prod)

☐  Iceberg conversion complete (Prod)

☐  Runtime SAs requested/created (Prod)

☐  Open infra Cloud Function PR only after the above

| Scope | What gets deployed |

| --- | --- |

| Domain (e.g. fin) | CON + CUR Cloud Functions |

| Division (e.g. hills) | CON only |

| Env | Buckets required |

| --- | --- |

| Dev | dev-analytics-{name}-con (+ …-cur for domains) |

| Prod | prd-analytics-{name}-con (+ …-cur for domains) |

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

| Dev buckets | dev-analytics-fin-con, dev-analytics-fin-cur |

| Prod buckets | prd-analytics-fin-con, prd-analytics-fin-cur |

| Typical post-PD GCS roots | FIN_CON_PD, FIN_CUR_PD inside those buckets |

# External links found in the source

- https://docs.google.com/document/d/1qPycTQbPfmQ-WdNZWBst0DXVa73LcW-kyHOQVNXWZ18/edit?usp=sharing
- https://github.com/colpal/cloudeng-tf/pull/5592

[^src-2cfb6d]: Prerequisites-snowflake-bigquery-cloud-function_old_don_t_use.docx
