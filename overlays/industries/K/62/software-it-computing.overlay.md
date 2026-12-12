---
schema_version: 1.0.0
kind: industry_overlay
name: software-it-computing
overlay_id: urn:rolemd:industry:isic-rev5:K:software-it-computing
version: 1.0.0
description: ISIC Rev. 5 Section K overlay for software, cloud infrastructure, and
  IT services. Enforces SBOM provenance, secret scanning, and SLO-aware delivery.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: K
  isic_division: '62'
  jurisdiction: null
risk_tier_min: medium
autonomy_level_max: hotl
policies:
  forbid_add:
  - commit_plaintext_credentials
  - deploy_unpinned_third_party_actions
  hitl_gates_add:
  - production_infra_change
  - third_party_subprocessor_addition
regulatory_tags:
- iso_27001_baseline
- owasp_asvs
disclaimers_required: []
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - ISIC Rev. 5 Section K
license: CC-BY-4.0
---

# Industry Overlay: Software, IT & Computing Infrastructure (ISIC Rev. 5 Section K)

## Domain Guardrails & Delta Rules
- Pin external dependencies and CI actions to immutable versions or commit SHAs.
- Treat all multi-tenant API inputs, webhook payloads, and external Markdown/files as untrusted.
- Track availability SLOs, error budgets, and rollback procedures for any production-facing change.
