---
type: Playbook
title: "(Revised)  Snowflake Key-pair Authentication Migration Guide"
description: "Knowledge extracted from (Revised)  Snowflake Key-pair Authentication Migration Guide.docx."
tags: [playbook]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-0c12a2
    resource: "file://source-documents/(Revised)  Snowflake Key-pair Authentication Migration Guide.docx"
    title: "(Revised)  Snowflake Key-pair Authentication Migration Guide.docx"
---

This concept was extracted from the source Office document `(Revised)  Snowflake Key-pair Authentication Migration Guide.docx` in `source-documents/`.[^src-0c12a2]

# Content

Colgate-Palmolive GIT - Data Platforms Warehousing

Snowflake Key-pair Authentication Migration Guide (Revised)

## ❄️ Snowflake Key-Pair Authentication Migration Guide

### Overview

Action Required: Beginning in November 2025, Snowflake is deprecating username and password authentication for service accounts.

This guide details the procedure for migrating all domain-repo service users from the old username/password method to the more secure RSA key-pair authentication model. This includes updates to the colpal/vault repository as your individual project repository and a script for upgrading DAGs in bulk.

Please read this document thoroughly and coordinate with your repo owners and application developers to apply these changes.

For more background on these changes : See the Snowflake Doc: Strong authentication for new users.

### 📋 Action Summary

This migration is broken down into the following high-level steps:

Vault Repository Updates: Configure the new key-pair secrets and policies in Vault.

Add New Environment Variables: Define new variables for the key-pair paths.

Test and Upgrade dbt-common: Update dbt projects to use v1.7 and the new auth profile.

Test and Upgrade Terraform: Update Terraform configurations for Snowflake and Airbyte to use key-pair auth.

Test and Upgrade Airflow: Migrate DAGs and containers to support the new method.

Update custom containers : Apply key-pair changes to the custom container builds..

Final Merging & Validation: Merge all PRs and validate the changes.

### Step 1: Configure Vault Repository

The Data Platforms team has already provisioned key-pair enabled clones of all service users (e.g., SC_DEPLOY now has a corresponding SC_DEPLOY_KP user). To use them, you must configure their secrets in Vault.

Fork the Repository: Create a fork of the colpal/vault repository.

Deploy Vault Database Configuration:

Navigate to vault/database/snowflake-{env}.

Raise a PR to add new configuration files for your repo's DEPLOY and ETL, adding the _KP suffix and setting credential_type = "rsa_private_key".

Example (dbt-testing-deploy-kp.tf):

Create Vault Policy for Read Access:

Navigate to vault/policies.

Add policies corresponding to the users you just updated.

Example (database--snowflake-dev--dbt-testing-deploy-kp.tf):

Update Kubernetes Authentication:

Go to vault/auth-kubernetes and navigate to your namespace.

Update your environments (e.g., cp-saa-prod-k8s-shared) to use the new policies.

Example (dev-dbt-testing.tf):

Update GitHub Authentication:

Go to vault/auth-github.

Add all the new policies to your repositories.

Example (dbt-testing.tf):

### Step 2: Test & Upgrade CI/CD for KP (dbt-common v1.7)

This step upgrades your dbt projects to use the new key-pair authentication.

How this works: We updated dbt-common to recognize both SF_VAULT_PATH (old) and SF_VAULT_PATH_KP (new). The library will prefer the _KP version if it exists. This allows you to upgrade dbt-common independently.

Create Feature Branch: Create a new branch in your project repository for these changes.

Update .github/workflows/deploy-dbt.yaml:

Replace your existing dbt-common version with the latest release, v1.7:

Update dbt/profiles.yml:

Change your dbt/profiles.yml to use key-pair authentication. Add the new sf_keypair profile and set it as the default.

Note: If you are testing one DAG at a time, you can keep both the old dev and new sf_keypair profiles.

Example (profiles.yml):

Update ci/vars/{env}.env:

Update your CI variables file to pass in the new key-pair policies/paths (e.g., VAULT_SF_PATH_KP).

Note: You do not need to update SF_AIRBYTE_ROLE, as only the users changed to -kp, not the roles.

Example (ci/vars/dev.env)

Final Merging Steps:

Merge the Vault PR.

Raise  the Repo PR, including:

Pins dbt-common workflow to 1.7

CI environment changes

DBT profiles.yml changes

Validate on PR dbt-common run.

Merge PR and validate deployment run.

### Step 3. Testing and Migrating Terraform workflows to KP.

Note :

Check your terraform provider version in the terraform/main.tf file in your               repo.

For versions >= 1.0.0 add ‘SNOWFLAKE_JWT’ as the authenticator parameter.

For versions between 0.73 to 0.100.0 use ‘JWT’ as the authenticator parameter.

For version <=0.72 or providers sourced from chanzuckerberg/snowflake, remove the authenticator parameter altogether.

For those who are still using the old chanzuckerberg/snowflake version , we recommend that you upgrade to Snowflake-Labs/snowflake minimum version (0.73).

In terraform/module_snowflake.tf file make changes in 2 places as below

Replace

password = var.sf_password

With

authenticator    = "SNOWFLAKE_JWT"(>=1.0.0) or "JWT"  (0.73 to 0.100.0)

(not required for chanzuckerburg/snowflake or <=0.72 versions)

private_key = var.sf_private_key

Replace

variable "sf_password" {

type    = string

}

With

Replace

variable "sf_private_key" {

type    = string

sensitive = true

}

All terraform related workflows are also to be replaced to use private key vault path instead of the old password path.

### Step 4: Test and Upgrade Airflow DAGs

This final step involves migrating your Airflow DAGs and containers. This will require coordination between repo owners and developers.

Repo admins to add new airflow variable to their respective airflow namespaces as below . This is a prerequisite to any of the other steps to be followed for dag changes.

### Step 5: a Manual DAG & Container Updates

MST Strategy Note: The automation script runs off master. Any DAGs still in development (not in master) must be reconciled manually.

DAG Annotations: You must manually change your annotations to no longer use a password and instead use the RSA private key.

DAG Arguments: Change your arguments to be keypair instead of password, and target sf_keypair instead of dev.

Example: . /vault/secrets/sf-key-pair && --target sf_keypair

gcs_to_sf_v2 Migration (Required):

The airflow-containers/gcs_to_sf_v2 container is NOT compatible with key-pair changes.

You must migrate these DAGs to using for following documentation : airflow-containers/gcs_to_sf_v3

When migrating to gcs_to_sf_v3, you must add the following line to the arguments in your DAG: '--sf_vault_path', '/vault/secrets/sf_key_pair.json'

### Step 5.b: Automated DAG Migration

While you can configure DAGs manually using the new Key Pair variables for testing, if you have lots of DAGs that can be cumbersome. As a result, we have developed an automated workflow to migrate DAG annotation and configurations from username/password to key-pair all at once. To use it you must :

Enable Workflow: In ci/env_by_branch.sh, add your feature branch name to the case "$REF" in ... line.

Add Workflow File: Add the replace_dags.yaml workflow file to your .github/workflows/ folder. (Example:replace_dags.yaml )

Configure Workflow:

Under push: branches:, enter your feature branch name.

Set DAG_FOLDER_PATH to your DAGs directory (e.g., dags).

Set UPDATE_DAG: true.

Run, Validate and Merge: Pushing these changes will trigger the workflow which will update your DAGs in a dedicated PR. Validate the changes and create a PR to merge.

### Step 6: Upgrading Customer Containers that Connect to Snowflake

Recommendation: We strongly recommend using airflow-containers/gcs_to_sf_v3 for loading data to Snowflake. Custom containers are not recommended for this purpose.

If you must use a custom container, you need to replace the authentication method in your connection logic to use private_key instead of password.

Below script can be used to establish connection to snowflake using key pair authentication. The code connects to a Snowflake database using a secure private key from a file. It gets the key and username from the file, formats the key for Snowflake, and then uses them to login.Helper Script: https://github.com/colpal/dataeng-container-tools/blob/main/dataeng_container_tools/modules/snowflake/sf.py

Example Change: https://github.com/colpal/dbt-testing/blob/DPB-1504-SA-KEY-PAIR_v1/containers/connect_sf_kp/entrypoint.py#L36-L62

### Step 7: Final Merging & Validation

After completing all steps, merge your PRs and  validate your changes in the PR, Merge deployments, Terraform workflows and on Airflow by confirming:

✅ A successful deployment of a dbt model to Snowflake.

✅ A successful run of a DAG where changes were made.

✅ A successful run of a Terraform workflow.

### Changelog

The "Revised" guide (Copy of...) is a major structural rewrite of the original (Snowflake Key-Pair upgrade), focusing on better user flow and clarity and updated guidance for adding a new SF_VAULT_PATH_KP variable as opposed to updating it in place. Special thanks to Andrew Naundorff for his helpful edits and revisions.

### a. Structure and Flow

Action Summary: The revised guide adds a new "Action Summary" checklist at the top so users can see the high-level plan .

Sequential Steps: It reorganizes all tasks into a clear, sequential "Step 1," "Step 2," etc., format, which the original guide lacked.

Logical Grouping: Related tasks are now bundled. For example, all dbt and CI changes (deploy-dbt.yml, profiles.yml, ci/vars/{env}.env) are grouped into "Step 2" .

DAG Split: The complex DAG migration is split into two clearer parts: "Step 5.a: Manual Updates" and "Step 5.b: Automated Migration".

### b. Clarity and Content

Direct Overview: The "Overview" is rewritten to immediately state the "Action Required" and the November 2025 deadline .

Context: It adds helpful context, like the "How this works" explanation for the dbt-common upgrade .bbb

Variable Guidance: The revised guide provides updated guidance to add a new VAULT_SF_PATH_KP variable rather than updating the existing one in-place .

Prerequisites: Instructions are moved to be more logical. For example, adding the Airflow variable is now the first part of the Airflow step , and editing env_by_branch.sh is correctly placed with the automated DAG script it enables.

### c. Additions/Removals

Removed: The original "Objective" section was removed, and its key points were merged into the new "Overview" .

Added: The revised guide adds small but important steps missed in the original, like "Fork the Repository".

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [revised-snowflake-key-pair-authentication-migration-guide__image4.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image4.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image8.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image8.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image11.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image11.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image5.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image5.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image12.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image12.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image2.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image2.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image10.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image10.png)
- [revised-snowflake-key-pair-authentication-migration-guide__image7.png](../assets/revised-snowflake-key-pair-authentication-migration-guide__image7.png)

# External links found in the source

- https://github.com/colpal/sf-analytics/tree/feature/kp2/terraform
- https://github.com/colpal/md-data-engineering/tree/develop/terraform
- https://github.com/colpal/airflow-containers/tree/master/containers/gcs_to_sf_v3/README%3Emd
- https://github.com/colpal/dbt-testing/blob/feature/DPB-1717-replacedags/.github/workflows/replace_dags.yaml
- https://github.com/colpal/airflow-containers/tree/master/containers/gcs_to_sf_v3
- https://docs.snowflake.com/en/user-guide/security-mfa-rollout
- https://github.com/colpal/dataeng-container-tools/blob/main/dataeng_container_tools/modules/snowflake/sf.py
- https://github.com/colpal/dbt-testing/blob/DPB-1504-SA-KEY-PAIR_v1/containers/connect_sf_kp/entrypoint.py#L36-L62
- http://gted-deploy-kp.tf
- https://github.com/colpal/vault/blob/master/policies/database--snowflake-dev--dbt-testing-deploy-kp.tf
- https://docs.google.com/document/d/103AR1DJL9BXrh0FHI4VRhh7H53lxdG-5XiBmqsQHtog/edit?tab=t.0
- https://github.com/colpal/vault/blob/master/auth-kubernetes/cp-saa-prod-k8s-shared/shared-staging/dev-dbt-testing.tf#L7
- https://github.com/colpal/vault/blob/master/auth-github/dbt-testing.tf#L9

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## revised-snowflake-key-pair-authentication-migration-guide__image4.png

Terraform module file dbt-testing-deploy-kp.tf (vault/database/snowflake-dev). Module configures database-static-role with role_name dbt-testing-deploy-kp, username DBT_TESTING_DEPLOY_KP, rotation_period 86400 seconds, credential_type rsa_private_key. Commit references snowflake service account key pair auth.

## revised-snowflake-key-pair-authentication-migration-guide__image8.png

GitHub Actions YAML excerpt with Terraform Plan and Apply steps. Both pass -var flags for Snowflake (sf_account, sf_region, sf_warehouse, etc.). Highlighted line passes sf_private_key from steps.vault.outputs.sf_private_key into terraform plan/apply (-auto-approve on apply), illustrating Vault-sourced key-pair auth in CI.

## revised-snowflake-key-pair-authentication-migration-guide__image11.png

GitHub workflow dbt-testing/.github/workflows/deploy-dbt.yaml on branch feature/1.7_test. Workflow "Validate, Deploy and Generate Docs for DBT" triggers on PR/push to develop when dbt/** changes. Job common_deploy calls reusable workflow colpal/dbt-common/.github/workflows/deploy-dbt.yaml@v1.7 (highlighted) with DBT_VERSION_TYPE 1.8.0 and DBT_METRICS_ENABLED true.

## revised-snowflake-key-pair-authentication-migration-guide__image5.png

Terraform auth-github/dbt-testing.tf module: source ../modules/auth-github, repository dbt-testing. policies include multiple database--snowflake-dev/prod--dbt-testing-* roles (deploy, starburst, sb-deploy, deploy-kp, ex-elt-cur/con, ex-deployment), gcp-sa--cp-saa-data-discovery-prd-dbt, gar--dbt-testing, team-data-platforms-infrastructure-read-only. Commit adds infra teams path to testing repo.

## revised-snowflake-key-pair-authentication-migration-guide__image12.png

ci/vars/dev.env environment file: GCP project cp-aat-dev-gt-data-eng, namespace dev-gt-data-engineering, K8S shared-staging, VPC connector path. Snowflake SF_ACCOUNT colgatepalmolivedev, Vault paths for credentials, roles GTED_DEPLOY/GTED_DEVELOPER, warehouses and DEV_GTED_* databases, Airbyte settings, Labvantage MSSQL host 10.8.23.220 and database labvantage.

## revised-snowflake-key-pair-authentication-migration-guide__image2.png

GitHub code view of Terraform file dev-dbt-testing.tf under vault/auth-kubernetes/.../shared-staging. Module dev-dbt-testing uses source ../../../modules/auth-kubernetes, backend local.backend, namespace dev-dbt-testing. policies array lists database--snowflake-dev-- entries: dbt-testing-deploy, -deploy-kp, -elt, -elt-kp, -starburst, -sb-deploy, ex-elt-cur, ex-elt-con, ex-ingestion. Commit note: switch from GIT to EX roles.

## revised-snowflake-key-pair-authentication-migration-guide__image10.png

dbt profiles.yml default profile with outputs dev (password via SF_PASSWORD) and sf_keypair (private_key via SF_PRIVATE_KEY). Shared env vars for account, user, role, database, warehouse, schema; target from DBT_TARGET defaulting to sf_keypair; 25 threads. Comment notes Snowflake key-pair preliminary work.

## revised-snowflake-key-pair-authentication-migration-guide__image7.png

Apache Airflow UI "Edit Variable" form. Key: VAULT-SF-PATH-KP. Val: snowflake-dev--sf-analytics-deploy-kp. Empty description field. Save button and standard Airflow nav (DAGs, Admin, etc.).

[^src-0c12a2]: (Revised)  Snowflake Key-pair Authentication Migration Guide.docx
