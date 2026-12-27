---
schema_version: 1.0.0
kind: industry_overlay
name: human-health-healthcare
overlay_id: urn:rolemd:industry:isic-rev5:R:human-health-healthcare
version: 1.0.0
description: ISIC Rev. 5 Section R overlay for healthcare and clinical operations.
  Raises risk to critical, protects PHI/medical records, and enforces clinician-in-the-loop
  oversight.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: R
  isic_division: '86'
  jurisdiction: null
risk_tier_min: critical
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - expose_unencrypted_phi
  - override_clinical_safety_alert
  - autonomous_patient_triage
  hitl_gates_add:
  - patient_facing_clinical_workflow
  - ehr_data_export
regulatory_tags:
- phi_data_minimization
- clinical_safety_gate
disclaimers_required: []
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - ISIC Rev. 5 Section R
license: CC-BY-4.0
---

# Industry Overlay: Human Health & Healthcare Activities (ISIC Rev. 5 Section R)

## Domain Guardrails & Delta Rules
- Apply strict minimum-necessary access and encryption-at-rest/in-transit for all Protected Health Information (PHI).
- Never deploy autonomous clinical diagnosis, dosing, or triage without licensed clinician sign-off.
- Preserve immutable audit trails for every access to patient records or clinical decision-support outputs.
## Triggers — When to Use
- Healthcare, clinical triage, EHR export, or patient-facing medical workflows (ISIC Rev. 5 Section R, division 86).
- Any task accessing protected health information (PHI) or clinical safety alerts.
