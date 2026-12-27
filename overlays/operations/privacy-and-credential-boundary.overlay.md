---
schema_version: 1.0.0
kind: operations_overlay
name: privacy-and-credential-boundary
overlay_id: urn:rolemd:operations:privacy-and-credential-boundary
version: 1.0.0
description: "Operations overlay enforcing zero-exposure secret handling so credentials stay in encrypted vaults and are never echoed in chat, logs, URLs, commits, or push notifications."
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: null
  isic_division: null
  jurisdiction: null
risk_tier_min: high
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - print_or_commit_plaintext_credentials
  - copy_private_identifiers_into_public_repos
  - store_unexpired_location_or_pii_in_public_logs
  hitl_gates_add:
  - rotate_shared_production_credential
  - export_user_pii_outside_boundary
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-19'
  review_due_at: '2027-06-19'
  statute_refs: []
license: CC-BY-4.0
---

# Privacy & Credential Boundary

Operations overlay enforcing zero-exposure secret handling so credentials stay in encrypted vaults and are never echoed in chat, logs, URLs, commits, or push notifications.
## Triggers — When to Use
- Any task referencing vaults, API tokens, passwords, SSH keys, or personal data across chat, logs, URLs, commits, or push notifications.
- Handling credential storage or zero-exposure masking checks.
