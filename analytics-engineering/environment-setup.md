---
type: Playbook
title: "Analytics Environment Setup"
description: "One-time local/cloud setup for dbt analytics development."
tags: [dbt, setup, playbook]
generated: { by: "cursor/composer", at: "2026-12-28T11:38:37Z" }
sources:
  - id: src-3d26f6
    resource: "office://Analytics Environment Setup Guide.docx"
    title: "Analytics Environment Setup Guide.docx"
---
This concept covers **Analytics Environment Setup**. Knowledge is grouped by topic (not by source document).[^src-3d26f6]

# Content

### Analytics Environment Setup Guide

This guide covers the one-time setup process for configuring your local and cloud environments for dbt development.

#### 1. Initial Snowflake Access

Before using dbt, you must have access to the CP Snowflake development account. This access can be provisioned from the Okta Application Dashboard. You can query both dev and production data, but you can only write data to sandbox (SBX) environments.

#### 2. dbt Environment Options

You can run dbt on the CP Data Platform in two different ways:

dbt-core: Recommended for intermediate to advanced developers, this involves running dbt from your local command line within an IDE like VSCode.

dbt Cloud: A web-based application with a built-in IDE.

#### 3. Setting Up dbt-core (Local Development)

##### Install Python and dbt

First, create and activate a Python virtual environment. This isolates your project's dependencies.

python3 -m venv dbt-env

source dbt-env/bin/activate

##### Install dbt-core and the dbt-snowflake adapter using pip.

pip install dbt-core dbt-snowflake

##### Configure Your profiles.yml File

Your local dbt setup needs a profiles.yml file to connect to Snowflake. This file should be kept separate from your project's repository  to avoid it being confused with the repo’s profiles.yml, which is configured to work with our CI/CD. The recommended location is in a .dbt/ directory within your home directory (~/.dbt/).

You need to set the DBT_PROFILES_DIR environment variable to the directory to the location of your local profiles.yml

export DBT_PROFILES_DIR=/path/to/your/dbt_profiles_directory



Update the profiles.yml file with your personal Snowflake credentials configuration below.

Example ~/.dbt/profiles.yml:

 analytics_{domain_key}:

target: profile

outputs:

profile:

type: snowflake

account: COLGATEPALMOLIVEDEV.US-CENTRAL1.GCP

authenticator: externalbrowser

user: {YOUR_USERNAME@COLPAL.COM}

role: {domain_key}_DEVELOPER

database: {domain_key}_CUR

cur_database: {domain_key}_CUR_SBX

con_database: {domain_key}_CON_SBX

warehouse: DEVELOPER

schema: {YOUR_SCHEMA}

threads: 25

##### Test Your Connection

Finally, run the dbt debug command from your terminal to verify that your configuration is correct and dbt can successfully connect to Snowflake.

dbt debug

##### Configure Environment Variables

To test that your project works, you should also run dbt compile.

dbt compile

If any environment variables needed for the project are not satisfied the project compilation will fail.

For V2 Architecture repos, the environment variables you need to configure as below

export DBT_SF_DATABASE_CUR="${DOMAIN_KEY}_CUR"

export DBT_SF_DATABASE_CON="${DOMAIN_KEY}_CON"

export DBT_SF_CUR_DEPLOY_ROLE="ANALYTICS_${DOMAIN_KEY}_DEVELOPER"

export DBT_SF_CON_DEPLOY_ROLE="ANALYTICS_${DOMAIN_KEY}_DEVELOPER"

For V1 Architecture repos, the environment variables will vary from repo to repo.

#### 4. Setting Up dbt Cloud

Request Access: Access to the dbt Cloud account is managed through the Okta Application Dashboard. In Okta, go to "Add Apps," search for "DBT Cloud," and submit a request. You must include details about the domain and project you will be working on.

Follow Up: Access requests expire after 7 days. If you need to follow up on your request, send an email to dp_warehousing_owners@colpal.com.

#### 5. SQL Linting Set up for Local

To get the most benefit from our standardized linter, you must clone the official style guide repository and configure your local code editor to use it directly. Follow these steps for a one-time setup.

Step 1: Clone the Official Style Guide Repository First, clone the sql-style-guide repository to your local machine. This repository contains the central .sqlfluff configuration file that defines all our rules.

Bash

git clone https://github.com/colpal/sql-style-guide

Step 2: Install SQLFluff With your project's Python virtual environment activated, install sqlfluff.

Bash

pip install sqlfluff

Step 3: Install and Configure the VSCode Extension We recommend integrating the linter directly into VSCode for the best experience.

Install the Extension: In Visual Studio Code, search for and install the dorzey.vscode-sqlfluff extension from the marketplace.

Configure settings.json: This step links your editor to our shared, version-controlled set of linting rules, enabling real-time feedback and auto-formatting.

Open your VSCode settings.json file.

Add the following configuration block.

Crucially, you must replace <path_to_your_cloned_repo> with the absolute path to where you cloned the sql-style-guide repository in Step 1.


{

"[sql]": {

"editor.defaultFormatter": "dorzey.vscode-sqlfluff"

},

// Replace the path below with the correct path on your local machine

"sqlfluff.config": "<path_to_your_cloned_repo>/sql-style-guide/.sqlfluff",

"sqlfluff.env.useDotEnvFile": false,

"sqlfluff.executablePath": "sqlfluff",

"sqlfluff.ignoreLocalConfig": true,

"sqlfluff.ignoreParsing": false,

"sqlfluff.rules": [],

"sqlfluff.workingDirectory": "",

"sqlfluff.suppressNotifications": true,

/* Linter */

"sqlfluff.linter.arguments": [],

"sqlfluff.linter.run": "onType",

"sqlfluff.linter.diagnosticSeverity": "error",

"sqlfluff.linter.lintEntireProject": true,

/* Formatter */

"sqlfluff.format.arguments": ["--FIX-EVEN-UNPARSABLE"],

"sqlfluff.format.enabled": true,

"sqlfluff.experimental.format.executeInTerminal": true

}

##### 5.2 How to Use SQLFluff

With the setup complete, you can now use SQLFluff in several ways:

Automatic Formatting in VSCode: Simply open a .sql file and use the "Format Document" command (often Shift+Alt+F or Shift+Option+F). The linter will automatically fix any formatting violations.

Viewing Errors: Hover over any underlined code in VSCode to see a description of the linting error.

Command Line Usage: You can also run SQLFluff directly from the command line to check or fix files.

To see a list of violations in a file: sqlfluff lint path/to/your/file.sql

To automatically fix violations: sqlfluff fix path/to/your/file.sql

# External links found in the source

- https://docs.getdbt.com/docs/cloud/studio-ide/lint-format#customize-linting

[^src-446fb0]: Analytics Environment Setup Guide.docx

[^src-3d26f6]: Analytics Environment Setup Guide.docx
