---
type: Playbook
title: "Sigma Report Hosting via Freshservice"
description: "Enterprise Sigma report hosting and access must go through Freshservice catalog (no direct link sharing)."
tags: [sigma, freshservice, visualization]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-a66ff5
    resource: "office://Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---
This concept groups **related** knowledge about Sigma Report Hosting via Freshservice. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-a66ff5]

# Content

### From spicy-mint-6-release-deck-77101f

Summary

Centralized Governance: Establishes Freshservice as the exclusive portal for accessing production-grade Sigma assets, ensuring a “Single Source of Truth” for report discovery.

Tiered Ecosystem: Balances enterprise grade reliability for Domain/Divisional reports with the flexibility of localized, user driven Self-Service analysis.

Security Integration: Hardens the platform by strictly aligning Sigma access with underlying Snowflake Viewer roles and a Zero-Trust “No Link Sharing” policy

Details

Enterprise Reports: High stakes assets hosted in dedicated Domain/Division workspaces. These require mandatory Freshservice registration and receive full Data Platform team support.

Metadata Standards: Every report must including a standardized name, assigned business/technical owners, and a defined Sigma workspace path.

Forward Action

Refer to this document for more information

Ensure all current production reports are registered in the Freshservice Catalog and mapped to the correct Hybrid Workflow.

Inform all business users and stakeholders that Freshservice is now the only authorized entry point for requesting report access.

Note: Violation of the “Link-Only” distribution policy is a breach of platform security standards. Consistency in Freshservice registration is mandatory for platform auditability and support alignment.

Doc: Sigma Report Hosting Via Fresh Service

Question or clarifications: Email sigma_admins@colpal.com

[^src-a66ff5]: Spicy Mint 6 Release Deck.pptx
