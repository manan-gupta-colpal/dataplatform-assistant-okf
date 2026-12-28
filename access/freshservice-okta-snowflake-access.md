---
type: Playbook
title: "Freshservice–Okta Snowflake Access"
description: "Request Snowflake Viewer/Developer/Admin via Freshservice; approval triggers Okta push-group sync."
tags: [freshservice, okta, snowflake, access]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-a66ff5
    resource: "office://Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---
This concept groups **related** knowledge about Freshservice–Okta Snowflake Access. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-a66ff5]

# Related concepts

- [Data Platform Access and Roles](platform-access-and-roles.md)
- [Okta SCIM and Group Mapping](okta-scim-and-groups.md)

# Content

### From spicy-mint-6-release-deck-77101f

What’s New

Access management will  be streamlined  by replacing manual PRs with a seamless Freshservice request form for Viewer, Developer and Admin roles in Snowflake V2 Architecture.

Approved requests now trigger instant Okta push-group synchronization with Snowflake Roles, accelerating onboarding and eliminating administrative bottlenecks.

Benefits

Streamlined  access management: routing access requests to domain-specific approvers reduces friction and bottlenecks by eliminating the handoffs between domain and data platform teams in the process of routine data access requests.

Domain Level Automonomy for requests: Gives domains leader authority to approve and provision access to their domain without intervention from Data Platforms, empower domain leaders and saving coordination times and shortening time to platform onboarding.

What this means for you

Access to the V2 Platform can be requested via our new V2 Access Form on Fresh Service.

Find the form and detailed guidance on the end to end process in  our V2 Role Access Usage Guide

The Platform Team are default approvers for all domains. As explained in the Usage Guide, Domain leads are encouraged to add their desired delegates to this sheet to enroll routing of Developer and Viewer request to them as opposed to the Platforms Team.

Docs : Freshservice-okta Usage Guide

Key Contributors: Rohit Desai, Manan Gupta

[^src-a66ff5]: Spicy Mint 6 Release Deck.pptx
