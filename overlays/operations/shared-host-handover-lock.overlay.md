---
schema_version: 1.0.0
kind: operations_overlay
name: shared-host-handover-lock
overlay_id: urn:rolemd:operations:shared-host-handover-lock
version: 1.0.0
description: "Operations overlay enforcing lease acquisition before using shared hosts or remote desktops and immediate lock release plus artifact cleanup upon completion."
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
  - use_shared_host_without_active_lock
  - leave_stale_locks_or_temp_scripts_after_finish
  hitl_gates_add:
  - force_override_another_agents_active_lock
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-19'
  review_due_at: '2027-06-19'
  statute_refs: []
license: CC-BY-4.0
---

# Shared-Host Handover & Lock Discipline

Operations overlay enforcing lease acquisition before using shared hosts or remote desktops and immediate lock release plus artifact cleanup upon completion.
## Triggers — When to Use
- Any role using a shared host, shared desktop, or remote session that another agent may also use.
- Acquiring, renewing, or releasing a host lease, or running temporary scripts on a shared machine.

## Guardrails
- Never use a shared host or remote desktop without an active lease held in your name.
- Never override another agent's active lock without explicit human approval.
- Release the lock and delete temporary scripts and artifacts immediately on completion.
- Fail closed: if lease state is unknown or stale, stop and report rather than proceed.
