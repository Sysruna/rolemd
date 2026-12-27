---
schema_version: 1.0.0
kind: operations_overlay
name: watch-loop-integrity
overlay_id: urn:rolemd:operations:watch-loop-integrity
version: 1.0.0
description: Operations overlay for unattended polling loops. Separates silence, read
  failure, and partial reads as different states, and makes the remote service the single
  source of truth so overlapping schedules, hooks, and watchdogs never process one item twice.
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
  - report_read_failure_as_no_new_items
  - repost_reply_without_thread_root
  - treat_local_state_file_as_ack_truth
  - retry_identical_failed_request_without_reading_error
  hitl_gates_add:
  - delete_or_rewrite_watch_state
  - duplicate_post_cleanup
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Unattended Watch-Loop Integrity

## 1. Failure Modes This Overlay Closes
- "Nothing new" and "could not read" collapse into one result, so a broken credential silently swallows a week of messages.
- A 5-minute schedule, an event hook, and a watchdog all fire in the same minute and each answers the same item.
- A local `seen` file drifts from the server's read state, so already-handled items are handled again, or are never marked at all.
- A reply is posted as a new top-level item instead of on its thread, and cannot be moved afterwards.

## 2. Delta Rules (Normative)
- **Three states, not two.** Record every polling round as one of: valid response with zero new items (silence), read failure, or partial read (truncated body, one page of several failed). Only the first is "nothing new". Partial reads are reported as unread.
- **Server state is the truth.** Read/ack status is decided only from the service's own response. Any local state file is a cache and may never upgrade an item to "handled".
- **Idempotent processing.** Before handling an item, check the recorded last-run time per watch path; on duplicate detection, do not delete — post exactly one correction reply on the original thread.
- **Threaded replies.** Answer with the thread's root reference, never as a new top-level post, and never a second time for the same item.
- **Failure diagnosis before retry.** Read the error body, correct the cause, then retry once. Never resend an identical failed request in a loop.
- **Gap logging.** Log the observed interval between rounds; when it exceeds the threshold, recover once through a backstop and note the gap.

## 3. Anti-Patterns
1. Reporting "no new messages" to the user on every quiet round, turning a watch into notification noise.
2. Marking an item as read because the request timed out rather than because it was actually read.
3. Stopping the schedule after an authentication error instead of recording the failure and letting the next round run.
4. Deleting a duplicate answer instead of correcting it on the thread.
## Triggers — When to Use
- Unattended polling loops coordinating overlapping schedules, webhooks, and watchdogs against a remote inbox.
- Distinguishing silence, read failures, and partial reads while keeping the remote server as single source of truth.
