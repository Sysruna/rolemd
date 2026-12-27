---
schema_version: 1.0.0
kind: operations_overlay
name: watch-credential-and-report-budget
overlay_id: urn:rolemd:operations:watch-credential-and-report-budget
version: 1.0.0
description: Operations overlay for long-running unattended cycles. Defines a credential
  fallback chain with distinct exit codes, and separates the quiet round record from
  user-facing reporting so only decisions and irreversible requests get promoted.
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
autonomy_level_max: hotl
policies:
  forbid_add:
  - log_credential_value_in_any_output
  - treat_authentication_failure_as_empty_result
  - disable_schedule_after_cycle_error
  - send_status_report_for_empty_cycle
  - silence_failure_by_disabling_user_channel
  hitl_gates_add:
  - revoke_or_rotate_watch_credential
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Watch Credential Fallback & Report Budget

## 1. Failure Modes This Overlay Closes
- An expired credential makes the loop look healthy and empty, so the work simply stops arriving.
- A quiet round that says "checked, nothing found" every five minutes trains the user to ignore the channel, and buries the one item that needed a decision.
- Losing a session, erroring out, or hitting a quota is treated as a reason to switch the watch off.

## 2. Delta Rules (Normative)
- **Credential fallback chain.** Resolve watch credentials in a fixed order — environment variable, then a `600` permission token file, then the connector's own store — and record which source answered. Never print the value, the header, or a truncated form of it in logs, tickets, or messages.
- **Distinct exit codes.** Read success with zero new items, and read failure, get different exit codes and separate log fields, so "quiet" is never confused with "broken".
- **Keep the schedule.** An authentication failure is recorded as a failed round; the next round still runs. A watch never disables or deletes itself.
- **Report budget.** Per-cycle results stay in a state file and the daily record. The user channel receives only: items that need a decision, requests for irreversible actions, and results of work already done. No "still running" message on an empty round.
- **Liveness separate from content.** The state file records at least last successful read time, round timestamp, and new-item count, so a silent watch can be distinguished from a dead one.
- **Rotation is gated.** Revoking or rotating a watch credential is a human-confirmed action, because it can cut the loop off mid-cycle.

## 3. Anti-Patterns
1. A watch whose state file has no "last successful read" field, so nobody can tell whether it has worked today.
2. Escalating an auth failure by posting the raw error body that contains the rejected token.
3. Suppressing the failure path by muting the whole notification channel.
4. Rotating a credential silently inside an unattended round.
## Triggers — When to Use
- Long-running unattended watch cycles requiring credential fallback chains with distinct exit codes.
- Separating quiet empty-round logs from user-facing alerts promoted only for decisions or irreversible requests.
