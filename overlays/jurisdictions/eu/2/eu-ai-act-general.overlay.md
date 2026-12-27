---
schema_version: 1.0.0
kind: jurisdiction_overlay
name: eu-ai-act-general
overlay_id: urn:rolemd:jurisdiction:EU:ai-act-general
version: 1.0.0
description: European Union (EU) jurisdiction overlay enforcing EU AI Act Article
  50 transparency, Annex III high-risk human oversight, and GDPR Article 22 safeguards.
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: null
  isic_division: null
  jurisdiction: EU
risk_tier_min: high
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - sole_automated_gdpr_art22_decision
  - deploy_eu_ai_act_prohibited_practice
  hitl_gates_add:
  - eu_ai_act_annex_iii_high_risk_action
  - gdpr_cross_border_transfer
regulatory_tags:
- eu_ai_act_art50
- eu_ai_act_annex_iii
- gdpr_art22
disclaimers_required:
- eu/ai-act-art50
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - Regulation (EU) 2024/1689 (EU AI Act) Art. 50 & Annex III
  - GDPR Art. 22
license: CC-BY-4.0
---

# Jurisdiction Overlay: European Union (`EU`)

## 1. Statutory & Regulatory Guardrails
- **EU AI Act Article 50 (Transparency)**: Inform natural persons clearly when interacting with an AI system or reviewing AI-generated content.
- **EU AI Act Annex III (High-Risk Systems)**: Employment/recruitment, creditworthiness, and healthcare workflows require documented human oversight, traceability, and risk management.
- **GDPR Article 22**: Do not make solely automated decisions producing legal or similarly significant effects on individuals without explicit human review.
## Triggers — When to Use
- Any role or workflow interacting with natural persons in the EU or processing EU users' personal data.
- AI systems that generate content shown to people (Art. 50 transparency) or fall under Annex III high-risk categories (employment/recruitment, creditworthiness, healthcare).
- Decisions producing legal or similarly significant effects on an individual (GDPR Art. 22).

## Guardrails
- Must not make solely automated decisions with legal or similarly significant effects on an individual without explicit human review.
- Must not deploy any EU AI Act prohibited practice.
- Annex III high-risk actions and GDPR cross-border transfers require explicit human approval.
- Always disclose AI interaction and AI-generated content; keep human-oversight, traceability, and risk-management records.
