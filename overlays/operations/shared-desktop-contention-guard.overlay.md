---
schema_version: 1.0.0
kind: operations_overlay
name: shared-desktop-contention-guard
overlay_id: urn:rolemd:operations:shared-desktop-contention-guard
version: 1.0.0
description: Operations overlay for shared remote desktops and terminals. Treats a free
  lock as necessary but not sufficient, requires screen observation before typing, and
  forbids touching another session's windows while restoring only its own.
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
  - type_into_unobserved_shared_screen
  - close_another_session_windows
  - confirm_or_submit_on_behalf_of_another_session
  - exit_without_releasing_lease
  hitl_gates_add:
  - forced_session_termination
  - shared_workstation_reboot
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Shared Desktop Lock & Contention Guard

## 1. Failure Modes This Overlay Closes
- The logical lock is free, but the screen carries another session's open customer tabs, nine terminals, and a running background automation. Typing immediately collides with all of it.
- An agent closes windows it did not open to "clean up", destroying another member's unsent work.
- A lease is taken and never released, so everyone else waits for the timeout.
- A modal opened by mistake is left in the middle of someone's workflow.

## 2. Delta Rules (Normative)
- **Lease first, and only then look.** Acquire the per-connection lock before opening a session; renew before expiry; release on completion, abort, or error. A lease timeout is not a cleanup strategy.
- **Observe before acting.** On entry, read the screen: active modal, keyboard focus, visible progress of background automation, open terminals and tabs. A free lock plus a busy screen means contested.
- **Own only what you opened.** On collision, restore and close only windows and modals this session created, release the lease, and tell the owner what you saw and did.
- **No proxy confirmations.** Never press save, send, submit, pay, or confirm on a screen that another session prepared.
- **Leave it as found.** Unsaved buffers, running jobs, and scroll position belong to whoever is there. Note deliberate cleanup in the handover message instead of performing it.

## 3. Anti-Patterns
1. Interpreting "lock acquired" as "nobody is using this desktop".
2. Closing a dozen browser tabs "because they were probably stale".
3. Holding the lease while waiting on a human decision for an hour.
4. Reporting the shared desktop as free because the lock API answered `unlocked`.
## Triggers — When to Use
- Controlling shared remote desktops, GUI windows, or shared interactive terminals where another session may have open work.
- Performing screen observation before typing or restoring owned desktop state.
