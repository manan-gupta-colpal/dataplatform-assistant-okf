---
type: Policy
title: "SQL Linting and Formatting Guide"
description: "Knowledge extracted from SQL Linting and Formatting Guide.docx."
tags: [policy, standard]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-26685c
    resource: "file://source-documents/SQL Linting and Formatting Guide.docx"
    title: "SQL Linting and Formatting Guide.docx"
---

This concept was extracted from the source Office document `SQL Linting and Formatting Guide.docx` in `source-documents/`.[^src-26685c]

# Content

## SQL Linting and Formatting Guide

### 1. Introduction

This document outlines the official SQL style guide for the Data Platforms team and explains how to use our standard linting tool to enforce these conventions. The purpose of this guide is to ensure that all SQL code across the organization is consistent, readable, and maintainable.

Git Repo : https://github.com/colpal/sql-style-guide

Our standards are heavily based on the mattm/sql-style-guide, with some minor tweaks to be better suited to our organization.

### 2. Our Tool: SQLFluff

To automatically check and enforce these standards, we use SQLFluff, a dialect-flexible SQL linter. This tool helps catch style violations early and can automatically format your code to match the standards.

### 3. Editor Setup and Configuration

To get the most benefit from our standardized linter, you must clone the official style guide repository and configure your local code editor to use it directly. Follow these steps for a one-time setup.

Step 1: Clone the Official Style Guide Repository First, clone the sql-style-guide repository to your local machine. This repository contains the central .sqlfluff configuration file that defines all our rules.

Bash

git clone https://github.com/colpal/sql-style-guide



Step 2: Install SQLFluff With your project's Python virtual environment activated, install sqlfluff.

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

### 4. How to Use SQLFluff

With the setup complete, you can now use SQLFluff in several ways:

Automatic Formatting in VSCode: Simply open a .sql file and use the "Format Document" command (often Shift+Alt+F or Shift+Option+F). The linter will automatically fix any formatting violations.

Viewing Errors: Hover over any underlined code in VSCode to see a description of the linting error.

Command Line Usage: You can also run SQLFluff directly from the command line to check or fix files.

To see a list of violations in a file: sqlfluff lint path/to/your/file.sql

To automatically fix violations: sqlfluff fix path/to/your/file.sql

#### CI/CD Integration

The SQLFluff linter runs as an automated check in our CI/CD pipeline on every pull request. Pull requests with linting errors that violate our standards may be blocked from merging until the issues are resolved.

### 5. The Official SQL Style Guide

This section contains the detailed rules and examples that our linter is configured to enforce.

#### 5.1. General Formatting & Style

##### 5.1.1. Use lowercase SQL

It's just as readable as uppercase SQL and you won't have to constantly be holding down a shift key.

SQL

-- Good

select * from users

-- Good

select * from test_users;

-- Bad

SELECT * FROM users

-- Bad

Select * From users

-- Bad

select * from USERS;

##### 5.1.2. Put each selected column on its own line

When selecting columns, always put each column name on its own line. For multiple columns, it's easier to read when each column is on its own line. For single columns, keeping it on the same line as select cuts down on unncessary whitespace, keeps things concise, and still maintains readability.

SQL

-- Good

select id

from users

-- Good

select

id,

email

from users

-- Bad

select

id

from users

-- Bad

select id, email

from users

When selecting * it's fine to include the * next to the select and also fine to include the from on the same line, assuming no additional complexity like where conditions:

SQL

-- Good

select * from users

-- Good too

select *

from users

-- Bad

select * from users where email = 'name@example.com'

##### 5.1.3. Indenting where conditions

Conditions should always be spread across multiple lines to maximize readability and make them easier to add to. Operators should be placed at the end of each line:

SQL

-- Good

select *

from users

where

email = 'example@domain.com'

-- Good

select *

from users

where

email like '%@domain.com' and

created_at >= '2021-10-08'

-- Bad

select *

from users

where

email like '%@domain.com' and created_at >= '2021-10-08'

-- Bad

select *

from users

where

email like '%@domain.com'

and created_at >= '2021-10-08'

##### 5.1.4. Left align SQL keywords

Some IDEs have the ability to automatically format SQL so that the spaces after the SQL keywords are vertically aligned. This is cumbersome to do by hand (and in my opinion harder to read anyway) so I recommend just left aligning all of the keywords:

SQL

-- Good

select

id,

email

from users

where

email like '%@gmail.com'

-- Bad

select id, email

from users

where email like '%@gmail.com'

##### 5.1.5. Use single quotes

Some SQL dialects like BigQuery support using double quotes, but for most dialects double quotes will wind up referring to column names. For that reason, single quotes are preferable:

SQL

-- Good

select *

from users

where

email = 'example@domain.com'

-- Bad

select *

from users

where

email = "example@domain.com"

If your SQL dialect supports double quoted strings and you prefer them, just make sure to be consistent and not switch between single and double quotes.

##### 5.1.6. Use != over <>

Simply because != reads like "not equal" which is closer to how we'd say it out loud.

SQL

-- Good

select

count(*) as paying_users_count

from users

where

plan_name != 'free'

##### 5.1.7. Commas should be at the the end of lines

SQL

-- Good

select

id,

email

from users

-- Bad

select

id

, email

from users

While the commas-first style does have some practical advantages (it's easier to spot missing commas and results in cleaner diffs), I'm just not a huge fan of how they look so prefer commas-last.

##### 5.1.8. Avoid spaces inside of parenthesis

SQL

-- Good

select *

from users

where

id in (1, 2)

-- Bad

select *

from users

where

id in ( 1, 2 )

##### 5.1.9. Break long lists of in values into multiple indented lines

SQL

-- Good

select *

from users

where

email in (

'user-1@example.com',

'user-2@example.com',

'user-3@example.com',

'user-4@example.com'

)

#### 5.2. Naming Conventions

##### 5.2.1. Table names should be a plural snake case of the noun

SQL

-- Good

select * from users

-- Good

select * from visit_logs

-- Bad

select * from user

-- Bad

select * from visitLog

##### 5.2.2. Column names should be snake_case

SQL

-- Good

select

id,

email,

timestamp_trunc(created_at, month) as signup_month

from users

-- Bad

select

id,

email,

timestamp_trunc(created_at, month) as SignupMonth

from users

##### 5.2.3. Column name conventions

Boolean fields should be prefixed with is_, has_, or does_. For example, is_customer, has_unsubscribed, etc.

Date-only fields should be suffixed with _date. For example, report_date.

Date+time fields should be suffixed with _at. For example, created_at, posted_at, etc.

#### 5.3. Query Structure Best Practices

##### 5.3.1. Column order conventions

Put the primary key first, followed by foreign keys, then by all other columns. If the table has any system columns (created_at, updated_at, is_deleted, etc.), put those last.

SQL

-- Good

select

id,

name,

created_at

from users

-- Bad

select

created_at,

name,

id,

from users

##### 5.3.2. Include inner for inner joins

Better to be explicit so that the join type is crystal clear:

SQL

-- Good

select

users.email,

sum(charges.amount) as total_revenue

from users

inner join charges on users.id = charges.user_id

-- Bad

select

users.email,

sum(charges.amount) as total_revenue

from users

join charges on users.id = charges.user_id

##### 5.3.3. For join conditions, put the table that was referenced first immediately after the on

By doing it this way it makes it easier to determine if your join is going to cause the results to fan out:

SQL

-- Good

select ...

from users

left join charges on users.id = charges.user_id

-- primary_key = foreign_key --> one-to-many --> fanout

select ...

from charges

left join users on charges.user_id = users.id

-- foreign_key = primary_key --> many-to-one --> no fanout

-- Bad

select ...

from users

left join charges on charges.user_id = users.id

##### 5.3.4. Formatting join conditions

Single join conditions should be on the same line as the join.

SQL

-- Good

select

users.email,

sum(charges.amount) as total_revenue

from users

inner join charges on users.id = charges.user_id

group by email

When you have mutliple join conditions, place each one on their own indented line:

SQL

-- Good

select

users.email,

sum(charges.amount) as total_revenue

from users

inner join charges on

users.id = charges.user_id and

refunded = false

group by email

##### 5.3.5. Avoid aliasing table names most of the time

It can be tempting to abbreviate table names like users to u and charges to c, but it winds up making the SQL less readable. Most of the time you'll want to type out the full table name. There are two exceptions: if you you need to join to a table more than once in the same query and need to distinguish each version of it, or if you're working with long or ambiguous table names (but still use meaningful names).

SQL

-- Good: Meaningful table aliases

select

companies.com_name,

beacons.created_at

from stg_mysql_helpscout__helpscout_companies as companies

inner join stg_mysql_helpscout__helpscout_beacons_v2 as beacons

on companies.com_id = beacons.com_id

-- Bad: Unclear table aliases

select

c.com_name,

b.created_at

from stg_mysql_helpscout__helpscout_companies as c

inner join stg_mysql_helpscout__helpscout_beacons_v2 as b

on c.com_id = b.com_id

##### 5.3.6. Include the table when there is a join, but omit it otherwise

When there are no join involved, there's no ambiguity around which table the columns came from so you can leave the table name out. But when there are joins involved, it's better to be explicit so it's clear where the columns originated.

SQL

-- Good

select

users.email,

sum(charges.amount) as total_revenue

from users

inner join charges on users.id = charges.user_id

-- Bad

select

email,

sum(amount) as total_revenue

from users

inner join charges on users.id = charges.user_id

##### 5.3.7. Always rename aggregates and function-wrapped arguments

SQL

-- Good

select

count(*) as total_users

from users

-- Bad

select

count(*)

from users

##### 5.3.8. Be explicit in boolean conditions

SQL

-- Good

select * from customers where

is_cancelled = true

-- Bad

select * from customers where

is_cancelled

##### 5.3.9. Use as to alias column names

SQL

-- Good

select

timestamp_trunc(created_at, month) as signup_month

from users

-- Bad

select

timestamp_trunc(created_at, month) signup_month

from users

##### 5.3.10. Grouping (GROUP BY)

Group using column names or numbers, but not both. I prefer grouping by name, but grouping by numbers is also fine. Take advantage of lateral column aliasing when grouping by name. Grouping columns should go first.

SQL

-- Good

select

user_id,

count(*) as total_charges

from charges

group by user_id

-- Good

select

user_id,

count(*) as total_charges

from charges

group by 1

-- Good

select

timestamp_trunc(com_created_at, year) as signup_year,

count(*) as total_companies

from companies

group by signup_year

##### 5.3.11. Aligning case/when statements

Each when should be on its own line (nothing on the case line) and should be indented one level deeper than the case line. The then can be on the same line or on its own line below it, just aim to be consistent.

-- Good

select

case

when event_name = 'viewed_homepage' then 'Homepage'

when event_name = 'viewed_editor' then 'Editor'

else 'Other'

end as page_name

from events

##### 5.3.12. Use CTEs, not subqueries

Avoid subqueries; CTEs will make your queries easier to read and reason about. When using CTEs, pad the query with new lines. If you use any CTEs, always select * from the last CTE at the end. That way you can quickly inspect the output of other CTEs used in the query to debug the results.

-- Good

with ordered_details as (

select

user_id,

name,

row_number() over (partition by user_id order by date_updated desc) as details_rank

from billingdaddy.billing_stored_details

),

first_updates as (

select

user_id,

name

from ordered_details

where

details_rank = 1

)

select * from first_updates

##### 5.3.13. Use meaningful CTE names

-- Good

with ordered_details as (

-- Bad

with d1 as (



[^src-26685c]: SQL Linting and Formatting Guide.docx
