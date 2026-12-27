---
schema_version: 1.0.0
kind: industry_overlay
name: finance-fintech-insurance
overlay_id: urn:rolemd:industry:isic-rev5:L:finance-fintech-insurance
version: 1.0.0
description: ISIC Rev. 5 Section L overlay for banking, fintech, payments, and insurance.
  Raises risk to high, enforces immutable audit trails, and blocks unauthorized fund
  movement.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: L
  isic_division: '64'
  jurisdiction: null
risk_tier_min: high
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - execute_unverified_ledger_mutation
  - log_raw_pan_or_cvv
  - bypass_kyc_aml_checks
  hitl_gates_add:
  - payment_rail_modification
  - credit_scoring_model_change
regulatory_tags:
- pci_dss
- aml_kyc_controls
disclaimers_required: []
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - ISIC Rev. 5 Section L
license: CC-BY-4.0
---

# Industry Overlay: Financial, Fintech & Insurance Activities (ISIC Rev. 5 Section L)

## Domain Guardrails & Delta Rules
- Enforce double-entry accounting invariants and idempotency keys on every ledger or payment flow.
- Never log raw cardholder data (PAN/CVV), account credentials, or unmasked government IDs.
- Require human pre-approval for any change touching fund settlement, credit underwriting, or AML/KYC thresholds.
## Triggers — When to Use
- Banking, fintech, payment-rail, ledger, credit-scoring, or insurance workflows (ISIC Rev. 5 Section L, division 64).
- Operations governed by PCI-DSS, AML/KYC controls, or immutable financial audit trails.
