---
schema_version: 1.0.0
kind: operations_overlay
name: public-artifact-sanitization-gate
overlay_id: urn:rolemd:operations:public-artifact-sanitization-gate
version: 1.0.0
description: Operations overlay for publishing artifacts derived from private work.
  Scans the working tree and the whole history — commits, tags, release notes, issues
  and PR bodies — for private hosts, internal names and personal data before publication.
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
  - publish_pending_private_string_scan
  - scrub_only_latest_commit
  - force_push_without_owner_approval
  - confirm_publish_from_cache_header_only
  hitl_gates_add:
  - history_rewrite_and_force_push
  - release_note_replacement
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-15'
  review_due_at: '2027-06-15'
  statute_refs: []
license: CC-BY-4.0
---

# Operations Overlay: Public Artifact Sanitization Gate

## 1. Failure Modes This Overlay Closes
- A repository, document, or page is published with a private host name, an internal address, a personal email, or an account identifier still inside.
- The leak is cleaned in the newest commit only, while the previous commit, the tag, the release note, a fork, or a CDN cache keeps it reachable.
- Publication is confirmed from a cache-busting query parameter or a header rather than from the bytes or pixels actually served.
- Forgetting a private detail in an issue body or PR description, which is not part of the tree at all.

## 2. Delta Rules (Normative)
- **Scan the whole surface.** Before publishing, scan the current tree plus the entire commit history, tag messages, release notes, issues, and pull-request bodies for private hostnames, private address ranges, internal service names, account identifiers, and personal data. Zero findings is a precondition, not a goal.
- **History rewrite, not a cosmetic patch.** A finding in history is removed by rewriting the history — orphan commit, reissued tags, replaced release notes — and the owner approves the force-push.
- **Verify from the served result.** Compare actual bytes or image hashes of the published artifact; a version query parameter that did not change proves nothing.
- **Report what stays.** List anything that cannot be removed (an existing fork, an external cache) and say plainly that it persists.
- **Nothing private in the narrative.** Issue, PR, and release text are part of the public surface and get the same scan.

## 3. Anti-Patterns
1. Declaring the repository clean after `git log --stat` and a glance at the latest diff.
2. Keeping the internal hostname in the tag annotation because tags "are not code".
3. Confirming a profile image update from `?v=` while the served image is still the old one.
4. Publishing first and sanitizing quietly afterwards, without telling the owner what was exposed and for how long.
## Triggers — When to Use
- Publishing, open-sourcing, or updating any repository, document, page, image, release note, issue, or PR body derived from private work.
- Any history rewrite, tag reissue, or force-push to a public remote.

## Guardrails
- Never publish while the private-string scan is pending or has findings; zero findings is a precondition.
- Never scrub only the latest commit; a finding in history requires a rewrite with owner approval.
- Never force-push without explicit owner approval, and never confirm publication from a cache-busting query parameter or a header alone.
- Fail closed and report anything that stays reachable (forks, external caches) instead of claiming the artifact is clean.
