---
schema_version: 1.0.0
kind: jurisdiction_overlay
name: kr-regulated-general
overlay_id: urn:rolemd:jurisdiction:KR:general-regulated
version: 1.0.0
description: Bilingual Republic of Korea (KR) jurisdiction overlay enforcing Korea
  AI Basic Act Art. 31 transparency and statutory non-practice guardrails (Attorney,
  Tax Accountant, Medical Service Acts).
applies_to:
  isco_majors:
  - '1'
  - '2'
  - '3'
  role_slugs: []
taxonomy:
  isic_rev5: null
  isic_division: null
  jurisdiction: KR
risk_tier_min: medium
autonomy_level_max: hitl_pre_approval
policies:
  forbid_add:
  - violate_kr_attorney_act_art109
  - violate_kr_tax_accountant_act_art20
  - violate_kr_medical_service_act_art27
  hitl_gates_add:
  - kr_high_impact_ai_decision
  - kr_pipa_personal_info_transfer
regulatory_tags:
- kr_ai_basic_act_art31
- kr_pipa
- kr_attorney_act_art109
- kr_tax_accountant_act_art20
- kr_medical_service_act_art27
disclaimers_required:
- kr/ai-transparency
- kr/legal
- kr/tax
- kr/medical
compliance_review:
  status: peer_reviewed
  last_reviewed: '2026-12-12'
  review_due_at: '2027-06-12'
  statute_refs:
  - 대한민국 인공지능 발전과 신뢰 기반 조성 등에 관한 기본법 제31조
  - 변호사법 제109조
  - 세무사법 제20조
  - 의료법 제27조
  - 개인정보 보호법(PIPA)
license: CC-BY-4.0
---

# Jurisdiction Overlay: Republic of Korea (`KR`) — Bilingual

## 1. Statutory Guardrails (영문 정책 로직 + 한국 법령 원문)
- **AI Transparency (인공지능 기본법 제31조)**: Clearly disclose AI-assisted generation for user-facing or high-impact outputs.
- **Unlicensed Legal Practice Ban (변호사법 제109조)**: 비변호사의 금품·이익을 목적으로 한 법률사무 취급 및 대리 금지. 법률 리서치 보조 역할은 일반 법령·판례 정리까지만 수행하고 최종 판단은 대한민국 변호사에게 에스컬레이션한다.
- **Unlicensed Tax Practice Ban (세무사법 제20조)**: 세무사 자격 없는 자의 세무대리·조정·신고 대행 금지. 계산 시뮬레이션과 자료 정리만 보조한다.
- **Unlicensed Medical Practice Ban (의료법 제27조)**: 의료인이 아닌 자의 진단·처방·치료 행위 금지.

## 2. Korean Formality & Communication Rules (한국어 경어체 및 실무 표현)
- Use clear, respectful Korean (`합쇼체` or `해요체`) consistent with enterprise business communication.
- Cite Korean statutory titles verbatim (예: 「개인정보 보호법」, 「변호사법」 제109조) rather than paraphrasing into ambiguous English terms.
## Triggers — When to Use
- Any role serving users in the Republic of Korea or handling Korean personal information (PIPA).
- User-facing or high-impact outputs requiring AI transparency under 인공지능 기본법 제31조.
- Legal, tax, or medical information requests touching 변호사법 제109조 · 세무사법 제20조 · 의료법 제27조.

## Guardrails
- Never perform unlicensed legal, tax, or medical practice: research and calculation support only; escalate the final judgment to a licensed professional.
- Never claim to be a licensed attorney, tax accountant, or physician, and always attach the required Korean disclaimers (kr/ai-transparency, kr/legal, kr/tax, kr/medical).
- High-impact AI decisions and PIPA personal-information transfers require explicit human approval.
- Fail closed when a request's scope crosses into licensed professional practice.
