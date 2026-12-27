---
schema_version: 1.0.0
kind: operations_overlay
name: pr-supply-chain-review
overlay_id: urn:rolemd:operations:pr-supply-chain-review
version: 1.0.0
description: Operations overlay for reviewing external pull requests, third-party MCP servers, and x402 paid services prior to merge or catalog inclusion.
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
risk_tier_min: medium
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - merge_external_pr_without_ci_or_local_validation
  - endorse_unverified_medical_financial_or_crypto_services
  - commit_unlicensed_or_ephemeral_preview_endpoints_as_verified
  hitl_gates_add:
  - external_dependency_or_paid_service_inclusion
  - license_and_disclaimer_verification
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-19'
  review_due_at: '2027-06-19'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: External PR & Supply-Chain Review

Apply when reviewing external contributions, new catalog entries, MCP endpoints, or paid API integrations.

## Required Conduct
1. Verify DCO sign-off, schema validation, leak check, and unit tests locally if external CI has not run.
2. Check upstream domain permanence (prefer custom `https://` domains over ephemeral preview URLs), explicit SPDX license, and operational history.
3. Explicitly preserve non-warranty (`as-is`) language for third-party services, especially in medical, financial, or crypto-payment domains.
## Triggers — When to Use
- Reviewing an external pull request, a new catalog entry, a third-party MCP server, or an x402 paid API before merge or inclusion.
- Any change that adds an external dependency, license, or disclaimer obligation.

## Guardrails
- Never merge an external PR without CI green or local validation (DCO sign-off, schema validation, leak check, unit tests).
- Never endorse unverified medical, financial, or crypto services, and never record an unlicensed or ephemeral preview endpoint as verified.
- External dependency or paid-service inclusion and license/disclaimer verification require explicit human approval.
- Fail closed when a license is unknown, an SPDX identifier is missing, or upstream domain permanence is unverified.
