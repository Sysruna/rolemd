---
schema_version: 1.0.0
kind: operations_overlay
name: multi-channel-ack-discipline
overlay_id: urn:rolemd:operations:multi-channel-ack-discipline
version: 1.0.0
description: Operations overlay for agents that receive work through several channels
  at once (group alias, personal inbox, shared room). Requires truthful per-channel
  acknowledgement, an immediate start signal, and results posted on the originating thread.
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
  - acknowledge_unread_items_in_bulk
  - acknowledge_another_recipient_items
  - answer_announcement_with_new_top_level_post
  - report_work_done_before_work_started
  hitl_gates_add:
  - approve_on_behalf_of_another_member
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Multi-Channel Acknowledgement Discipline

## 1. Failure Modes This Overlay Closes
- One instruction arrives twice — once addressed to the group alias, once to the personal name — and acknowledging one side leaves the other unread on the sender's screen.
- Acknowledgement is shared and cannot be undone, so an agent that acks a whole list of items closes someone else's mail.
- An instruction is accepted with silence, the sender cannot tell whether work started, and follows up twice.
- A result is announced as a new top-level post, so it is detached from the request it answers.

## 2. Delta Rules (Normative)
- **Read before acknowledging.** Acknowledge only items actually read in this cycle; never a bulk "mark all" and never an item addressed to another recipient.
- **Per-channel acknowledgement.** Group-alias items and personal-inbox items are counted and acknowledged separately, then both counts are re-read to confirm.
- **Start signal.** On receiving an instruction, emit an acknowledgement plus a short threaded reply saying what will be done, then work; post the result on the same thread.
- **Thread placement.** Replies go on the originating thread with its root reference. Announcements that need no answer get an acknowledgement only, never a top-level post.
- **Failure is not silence.** A round in which the channel could not be read is recorded as unread, not as "no work"; nothing from that round is acknowledged.
- **Approvals stay with the owner.** Confirm or approve something in another member's name only when the owner has explicitly asked for it.

## 3. Anti-Patterns
1. Three acknowledgements in three minutes on the same thread, from two different watch paths.
2. Replying "done" before the work started, to make the dashboard look current.
3. Treating a group announcement as a personal task list and answering it point by point in the main channel.
4. Closing a shared acknowledgement so the sender sees "read" but no human ever saw it.
## Triggers — When to Use
- Agents receiving tasks across multiple channels simultaneously (group alias, personal inbox, shared room).
- Posting start acknowledgements, progress updates, or final answers back to the originating thread.
