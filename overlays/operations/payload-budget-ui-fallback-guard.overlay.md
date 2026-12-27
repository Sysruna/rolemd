---
schema_version: 1.0.0
kind: operations_overlay
name: payload-budget-ui-fallback-guard
overlay_id: urn:rolemd:operations:payload-budget-ui-fallback-guard
version: 1.0.0
description: Operations overlay for agent responses rendered into a client. Keeps list
  payloads inside a byte budget, moves long bodies to lazy single-item reads, and keeps
  a plain-text fallback whenever a structured block renders poorly.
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
autonomy_level_max: hotl
policies:
  forbid_add:
  - return_unbounded_list_payload
  - hide_plain_result_behind_structured_block
  - sign_off_on_empty_state_render_only
  hitl_gates_add:
  - raise_client_payload_limit
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Payload Budget & UI Fallback

## 1. Failure Modes This Overlay Closes
- An audit list grows for weeks, then every request fails at the gateway's payload limit and the whole screen stops working.
- A structured card with three impoverished fields replaces a result the user could actually read, because the format was chosen for looks.
- A feature is shipped after testing only the empty state, and the first real dataset renders off-screen or unreadable on a phone.

## 2. Delta Rules (Normative)
- **Measure before returning.** Check the byte size of any list response against the budget (for example 140 KB), truncate by dropping optional fields first, and label the response as truncated.
- **Lazy-load detail.** Long bodies, logs, and histories are fetched for a single item on demand, never embedded in a list.
- **Always keep a text path.** If a structured block is empty, partial, or poorly rendered, the plain-text/Markdown result still has to appear. A structured block's presence is not proof that a reader saw anything.
- **Real data at real width.** Before declaring a screen done, render it with representative data at the smallest supported width and check touch targets; empty-state screenshots are not acceptance evidence.
- **Changing the limit is a decision.** Raising the client or gateway limit is a human-approved change, not a workaround.

## 3. Anti-Patterns
1. Appending every entry to one list until the gateway answers `too_large`, then blaming the client.
2. Blanking the result text because a structured block "exists".
3. Declaring success from a demo with one hand-written item.
4. Silently truncating without saying how many items were left out.
## Triggers — When to Use
- Agent responses or audit lists rendered inside a web/mobile UI with gateway payload size limits.
- Choosing between structured UI cards, lazy single-item reads, and plain-text fallbacks.
