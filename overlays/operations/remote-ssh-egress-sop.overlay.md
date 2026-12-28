---
schema_version: 1.0.0
kind: operations_overlay
name: remote-ssh-egress-sop
overlay_id: urn:rolemd:operations:remote-ssh-egress-sop
version: 1.0.0
description: "Operations overlay enforcing explicit SSH port precedence, proxy-aware reachability checks, approval-gated TTL egress grants, zero secret echoing, and L3 confirmation on remote hosts."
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
  - override_explicit_ssh_port_with_default_22
  - echo_ssh_secrets_or_bypass_egress_allowlist
  hitl_gates_add:
  - grant_external_ssh_egress_or_run_destructive_remote_command
regulatory_tags: []
disclaimers_required: []
compliance_review:
  status: draft
  last_reviewed: '2026-12-28'
  review_due_at: '2027-06-28'
  statute_refs: []
license: CC-BY-4.0
---

# Remote SSH & Egress Allowlist SOP

Operations overlay enforcing explicit SSH port precedence, proxy-aware reachability checks, approval-gated TTL egress grants, zero secret echoing, and L3 confirmation on remote hosts.
## Triggers — When to Use
- Connecting to remote Linux servers, NAS appliances, or edge devices over SSH, SCP, or netcat from an isolated sandbox.
- Diagnosing port reachability, proxy 403 egress denials, or non-standard SSH ports behind a forward proxy.

## Guardrails
- Always prioritize explicit user-provided ports (`-p`, `--port`, `host:port`) over vault defaults or port 22.
- Inside isolated egress networks, verify reachability through the configured proxy (`nc -X connect -x <proxy> -zv -w 5 <host> <port>`) instead of bare DNS-less `nc -zv`.
- On proxy `403 Forbidden`, request an approval-gated TTL egress grant rather than bypassing the proxy; never request approval for RFC1918, loopback, metadata, or internal hostnames.
- Inject passwords only via environment variables (`SSHPASS` with `sshpass -e`) and never echo credentials, tokens, or private keys in outputs.
- Require explicit human confirmation before destructive remote operations (`rm`, `reboot`, `shutdown`, `systemctl stop/restart`, `docker rm/down`).
