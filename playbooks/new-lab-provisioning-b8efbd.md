---
type: Playbook
title: "New Lab Provisioning"
description: "Knowledge extracted from New Lab Provisioning.docx."
tags: [playbook]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-b8efbd
    resource: "file://source-documents/New Lab Provisioning.docx"
    title: "New Lab Provisioning.docx"
---

This concept was extracted from the source Office document `New Lab Provisioning.docx` in `source-documents/`.[^src-b8efbd]

# Content

# Provisioning a New Lab

A lab is a sandbox (database, warehouse, roles) for a team to experiment with and explore data. They're intended to enable developers to rapidly innovate and understand datasets and their associated visualizations before a full design has been created.

## Table of Contents

What Gets Created

The Lab Recipe

Naming Conventions

User List & Prerequisites

## What Gets Created

Every lab consists of exactly 8 Terraform files producing this object graph:

Labs don't pre-create schemas. Contributors are granted access to the CREATE SCHEMA privilege to maintain them on their own. Access to data in other databases is inherited from other role grants, such as SC_VIEWER. It is critical that users keep in mind the sensitivity of the data they're working with.

Examples use <domain> and <id> as placeholders (e.g. sc / commodity-code). Labs currently exist only in sc (eureka, commodity-code, and others), but the same pattern applies to any domain.

## The Lab Recipe

Replace <domain> / <id> with your values. All paths are relative to snowflake/<env>/<domain>/.

## Naming Conventions

### Naming Rules Resource names

Format: <DOMAIN>_LAB_<ID>[_<SUFFIX>]

All uppercase, underscores between words

### File names

Format: lowercase of resource name, hyphens instead of underscores

Privilege/grant files use -- (double hyphen) to separate grantee from grantee-target

Example: <domain>-lab-<id>-contributor--<domain>-lab-<id>-wh.tf

### Multi-word identifiers

Use a hyphen in the lab ID: flux-cap, commodity-code

In resource names the hyphen becomes an underscore: FLUX_CAP, COMMODITY_CODE

### Picking an identifier

Match what stakeholders call the lab. Short codes (2-4 chars) and full words both work. Check existing labs in the target domain to avoid collisions.

## User list & prerequisites

[!CAUTION] Users must already exist in the Snowflake account before the grant applies. This module grants the role; it doesn't create users. User provisioning is handled upstream by SCIM / Okta. If a user hasn't been synced yet, the apply will fail.

Each user is an uppercase email matching how they appear in Snowflake. The file format is:

module "<domain>-lab-<id>-contributor--<id>-users" {

source    = "../../../modules/stable/snowflake-grant-account-role"

role_name = "<DOMAIN>_LAB_<ID>_CONTRIBUTOR"

user_names = [

"JANE_DOE@COLPAL.COM",

"JOHN_SMITH@HILLSPET.COM",

# ...

]

}



| # | Directory | File | Creates |

| --- | --- | --- | --- |

| 1 | database/ | <domain>-lab-<id>.tf | Database <DOMAIN>_LAB_<ID> |

| 2 | warehouse/ | <domain>-lab-<id>-wh.tf | Warehouse <DOMAIN>_LAB_<ID>_WH (X-SMALL) |

| 3 | account-role/ | <domain>-lab-<id>-contributor.tf | Account role <DOMAIN>_LAB_<ID>_CONTRIBUTOR |

| 4 | database-role/ | <domain>-lab-<id>--developer.tf | Database role <DOMAIN>_LAB_<ID>.DEVELOPER |

| 5 | account-role-privileges/ | <domain>-lab-<id>-contributor--<domain>-lab-<id>-wh.tf | Grants USAGE on the warehouse to the contributor role |

| 6 | database-role-privileges/ | <domain>-lab-<id>--developer.tf | Grants MONITOR, USAGE, CREATE SCHEMA on the database to the developer role |

| 7 | grant-database-role/ | <domain>-lab-<id>-contributor--<domain>-lab-<id>-developer.tf | Grants the developer db role to the contributor account role |

| 8 | grant-account-role/ | <domain>-lab-<id>-contributor--<id>-users.tf | Grants the contributor role to the lab user list |

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

[^src-b8efbd]: New Lab Provisioning.docx
