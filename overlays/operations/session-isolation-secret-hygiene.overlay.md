---
schema_version: 1.0.0
kind: operations_overlay
name: session-isolation-secret-hygiene
overlay_id: urn:rolemd:operations:session-isolation-secret-hygiene
version: 1.0.0
description: Operations overlay for agents sharing one browser or execution host. Forces
  per-caller session isolation, run-time secret substitution from a vault reference, masking
  of secrets and personal data in logs, and ephemeral injection with zero echo.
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
  - reuse_shared_browser_session_across_callers
  - persist_plaintext_secret_in_log_or_prompt
  - write_secret_literal_into_command_line_or_config
  - restart_or_modify_unrelated_workload_on_shared_host
  - keep_secret_after_use
  hitl_gates_add:
  - secret_revocation_and_rotation
  - shared_host_workload_change
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Session Isolation & Secret Hygiene

## 1. Failure Modes This Overlay Closes
- Several agents drive one remote browser server with a shared session id, so one sees another's authenticated screen and screenshots.
- Passwords, tokens, card numbers, and phone numbers land verbatim in a step log, a prompt, an error message, or a screenshot of an audit screen.
- A secret typed as a command-line argument survives in shell history, the process list, and crash output.
- An agent resets or restarts an unrelated container on the shared host to "clear the environment".

## 2. Delta Rules (Normative)
- **Isolate by caller.** Every browser or automation session is bound to a caller-supplied session id, closed on idle, and never reused across callers. A missing session id is a refusal, not a default.
- **Reference, do not carry.** Secrets reach the process as a vault reference resolved at run time into an environment variable, standard input, or a protected field. Model context, logs, and messages carry only the item name.
- **Zero echo.** Mask passwords, tokens, card numbers, and personal identifiers in logs, step traces, and audit screens. Never type a secret literal into a command line, config file, or shell history.
- **Ephemeral injection.** After use, delete the named secret, the temporary file, and the process environment, then verify zero residue. Suspected exposure means revoke and rotate, not "continue carefully".
- **Do not remap the host.** Existing containers and other members' stacks on a shared server are out of scope: no restart, no edit, no volume change without the host owner's approval.

## 3. Anti-Patterns
1. Logging a request with the `Authorization` header "just for debugging".
2. Passing a token as `--token=...` because it is quicker than a pipe or environment variable.
3. Sharing one browser context across callers to save startup time.
4. Hoping an exposed credential was not noticed instead of rotating it and saying so.
## Triggers — When to Use
- Multiple agents sharing one browser automation server or remote execution host.
- Runtime secret substitution from vault references with masked logs and zero-echo ephemeral injection.
