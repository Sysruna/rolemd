---
schema_version: 1.0.0
kind: operations_overlay
name: human-handoff-session
overlay_id: urn:rolemd:operations:human-handoff-session
version: 1.0.0
description: Operations overlay for safe human-in-the-loop takeover during OTP, 2FA, CAPTCHA, or sensitive approvals, ensuring zero credential echoing and full cleanup of test artifacts.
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
  - bypass_or_automate_captcha_or_antibot_challenge
  - echo_otp_or_verification_code_in_logs
  - leave_temporary_test_accounts_or_threads_behind
  hitl_gates_add:
  - human_2fa_and_captcha_takeover
  - irreversible_account_action_confirmation
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-19'
  review_due_at: '2027-06-19'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Human Handoff Session

Apply when an autonomous agent encounters human-only verification gates (2FA, OTP, CAPTCHA, anti-bot checks, or explicit approval checkpoints).

## Required Conduct
1. Pause automated retries immediately upon detecting a CAPTCHA, anti-bot challenge, or 2FA prompt.
2. Hand control to the human owner with a single concise reason and non-sensitive context (never paste raw codes or tokens).
3. After completion or cancellation, clean up ephemeral files, test records, and temporary sessions.
## Triggers — When to Use
- Workflows pausing for human takeover during OTP, 2FA, CAPTCHA, or sensitive approval prompts.
- Post-takeover session cleanup and test-artifact removal.
