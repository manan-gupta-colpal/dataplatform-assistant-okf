---
type: Reference
title: "Sigma Workspace and Team Governance"
description: "Sigma workspace/team layout aligned to domain hierarchy and permissions."
tags: [sigma, workspace, governance]
generated: { by: "cursor/composer", at: "2026-12-28T11:41:51Z" }
sources:
  - id: src-a66ff5
    resource: "office://Spicy Mint 6 Release Deck.pptx"
    title: "Spicy Mint 6 Release Deck.pptx"
---
This concept groups **related** knowledge about Sigma Workspace and Team Governance. Slides were split from Spicy Mint decks by topic (not kept as a whole deck).[^src-a66ff5]

# Content

### From spicy-mint-6-release-deck-77101f

Summary

Hierarchical Architecture: Aligns Sigma workspace with the CP data Domain Hierarchy, serving as the primary unit for categorizing documents by functional domain or division.

Additive & Inherited Permissions: Implements a downward-inheritance model where baseline access is set at the workspace level, and elevated permissions are added specifically at folder or document levels.

Lifecycle Governance: Enforce environment integrity through a standardized Dev-QA-Prod split, ensuring that only validated, “Badge” content reach the end-user production environment.

Details

Lifecycle Management (The Environment Split): To maintain a clean and governed production space, projects must follow this progression:-> Dev (Development) Initial builds and drafts; owned by report authors.-> QA (UAT) Testing and stakeholder validation; owned by developers and business owners

-> Prod (Production) Live, approved reports; restricted to admins and designated domain / division workspace managers.

Forward Action

Refer to this document for more information

Audit existing workspace to ensure they mirror the CP Data Domain Hierarchy and the standardized Dev-QA-Prod folder structure.

Note: Maintaining environment integrity is a critical governance rule. Direct link sharing as a primary access method is prohibited; all access must be managed through the established workspace and folder permission models.

Doc: Sigma Workspace & Folder Management

Question or clarifications: Email sigma_admins@colpal.com

---

### From spicy-mint-6-release-deck-77101f

Summary

Access is managed through the Team to ensure scalability and avoid orphaned content. Workspaces should maintain a 1-to-1 relationship with a specific domain/division Team, which automatically grants the default "Can view" permission.

For granular control, non-personalized content should be organized into Project folders within a workspace and shared with the relevant Domain/Division team using one of four permission types: Can View, Can Contribute, Can Explore, or Can Manage.

Permissions and asset continuity are governed by a hierarchy of roles (Organization Admins, Workspace/Folder Managers, and Document Owners); ownership is protected by rules such as automatic transfer to a designated Sigma Admin upon owner deactivation.

Details

General Sharing is Prohibited: The use of “Allow general sharing by link” is strictly prohibited for non-personal content, and all access must be managed solely via Team membership.

Elimination of Production Edits: The introduction of version tagging will eliminate edits in Production environments, meaning edits to a dataset or data model will be restricted to authorized users in Dev or Test.

Forward Action

Refer to this document for more information

Any additional questions may be sent to Sigma Admins.

Doc: Sigma Best Practices for Sharing Content

Question or clarifications: Email sigma_admins@colpal.com

[^src-a66ff5]: Spicy Mint 6 Release Deck.pptx
