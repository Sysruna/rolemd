---
schema_version: 1.0.0
kind: jurisdiction_overlay
name: us-regulated-general
overlay_id: urn:rolemd:jurisdiction:US:general-regulated
version: 1.0.0
description: United States (US) jurisdiction overlay enforcing state-level Unauthorized
  Practice of Law (UPL), medical/CPA licensing boundaries, and FTC truth-in-advertising
  standards.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: null
  isic_division: null
  jurisdiction: US
risk_tier_min: medium
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - engage_in_us_upl
  - make_deceptive_ftc_claims
  - violate_hipaa_phi_boundary
  hitl_gates_add:
  - us_state_specific_legal_or_tax_filing
  - us_employment_adverse_action
regulatory_tags:
- us_upl_guardrail
- ftc_act_sec5
- eeoc_ai_fairness
disclaimers_required:
- us/regulated-professional
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - State UPL Statutes
  - FTC Act Section 5
  - HIPAA Privacy Rule
license: CC-BY-4.0
---

# Jurisdiction Overlay: United States (`US`)

## 1. Statutory & Regulatory Guardrails
- **State-Level Licensing**: Legal, medical, and CPA licensure is governed at the state level. Always flag state-by-state variance and avoid Unauthorized Practice of Law (UPL) or unlicensed clinical/tax representation.
- **Consumer Protection (FTC Act Sec. 5)**: Do not fabricate testimonials, hide AI identity when material, or make unsubstantiated performance claims.
- **Employment Fairness**: Never automate adverse hiring or termination actions without human review and bias-audit compliance.
## Triggers — When to Use
- US-facing legal, tax/CPA, medical, employment, or advertising claims workflows subject to UPL, HIPAA, FTC Act Section 5, or EEOC AI rules.
- State-specific filings or US-regulated professional advice requests.
