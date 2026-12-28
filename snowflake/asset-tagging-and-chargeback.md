---
type: Reference
title: "Snowflake Asset Tagging and Chargeback"
description: "Tagging data assets by domain/division/layer for cost attribution."
tags: [snowflake, tagging, cost]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-a66ff5
    resource: "office://Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---
This concept groups **related** knowledge about Snowflake Asset Tagging and Chargeback. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-a66ff5]

# Content

### From spicy-mint-6-release-deck-77101f

What’s New

We have implemented a systematic metadata tagging framework across our Snowflake environment. This ensures all Databases, Schemas, and Models are automatically associated with standardized metadata upon creation.

Every data asset is now tagged across five key dimensions: Domain (e.g., Supply Chain, Finance), Division (e.g., North America, EMEA), Subdomain, Layer (Staging, Intermediate, Marts), and Database Layer (Curated or Consumption).

Benefits

Granular Cost Attribution: By tagging assets by Domain and Division, we can now generate precise chargeback reports. This allows leadership to see exactly how Snowflake credits are being utilized by specific business units.

Enhanced Data Discovery: Data consumers can now filter the account usage views by Layer or Domain,making it significantly faster to identify the right datasets for their specific analysis.

Improved Governance & Compliance:  The teams can more easily apply data access controls based on the sensitivity and purpose of the data.

What this means for you

You can start leveraging these tags to accelerate data discovery by filtering for Marts or Curated layers and to streamline security by replacing hard-coded logic with dynamic, tag-based Row Access Policies.

Keep on the lookout for tagging enhancements in future releases. We intend to make data product and data source (i.e. tags for consumption and raw data, respectively) available in the platform in a similar fashion.

Build : Metadata Tags in snowflake

Key Contributors: Atul Sharma (KPMG), Tanvi Bhagwat, Sagar Raythatha

[^src-a66ff5]: Spicy Mint 6 Release Deck.pptx
