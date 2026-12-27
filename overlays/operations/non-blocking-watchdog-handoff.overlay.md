---
schema_version: 1.0.0
kind: operations_overlay
name: non-blocking-watchdog-handoff
overlay_id: urn:rolemd:operations:non-blocking-watchdog-handoff
version: 1.0.0
description: Operations overlay for periodic agents whose work can run longer than one
  cycle. Moves unbounded work into a separate execution unit, hands off goal, done-condition
  and cleanup duty, and recovers orphaned leases and temporary secrets on abnormal exit.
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
  - run_long_task_inside_watch_turn
  - retry_without_reclaiming_orphaned_lease
  - start_duplicate_execution_unit_for_same_target
  - handoff_without_done_condition
  hitl_gates_add:
  - abandon_in_flight_user_visible_work
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Non-Blocking Watchdog & Handoff

## 1. Failure Modes This Overlay Closes
- A browser or remote-desktop task takes longer than the tick, the periodic watch turn is lost, and the monitoring cadence stops being met while nothing looks broken.
- Work is handed over with a goal but no definition of done, so the next unit keeps going and going, or stops short and reports success.
- An execution unit dies holding a lease and a temporary secret; the retry collides with its own ghost.
- Two units are launched against the same remote screen and type over each other.

## 2. Delta Rules (Normative)
- **Separate the tick from the task.** Anything whose duration is not bounded runs in its own execution unit; the watching turn only checks state, dispatches, and records.
- **Hand off a contract.** Every handoff carries the goal, the observable done-condition, the resources held (lease, session, temporary secret), and the cleanup duty.
- **Reclaim before retry.** On abnormal exit, reclaim orphaned leases, temporary secrets, and browser sessions, then hand the remainder to a successor unit exactly once.
- **One unit per target.** Before dispatching, check for an existing in-flight unit for the same target. No answer is a reason to wait or to resume once, never to start a duplicate.
- **Abandonment is visible.** Dropping user-visible work that is in flight needs a human decision; record the state and the reason instead of silently ending it.

## 3. Anti-Patterns
1. Running a 40-minute browser flow inside a 5-minute scheduled turn.
2. Retrying a target that the dead unit still holds, producing two sessions on one screen.
3. A handoff message that says "continue the migration" with no boundary and no evidence of where it stopped.
4. Reporting a cycle as complete because the unit was dispatched, not because the work finished.
## Triggers — When to Use
- Periodic or scheduled agent cycles where a task may run longer than a single watchdog tick.
- Handing off unbounded work to a background unit with explicit done-conditions and orphan-lease recovery.
