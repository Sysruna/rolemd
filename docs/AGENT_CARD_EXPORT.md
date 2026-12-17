<!--
SPDX-FileCopyrightText: 2026 Sysruna
SPDX-License-Identifier: Apache-2.0
-->

# Exporting `ROLE.md` to A2A Agent Cards (`/.well-known/agent.json`)

`rolemd` stays zero-dependency and vendor-neutral. Runtimes that expose an Agent-to-Agent (A2A) discovery card can map `ROLE.md` frontmatter deterministically:

| `ROLE.md` Field | Agent Card Field | Notes |
|---|---|---|
| `id` / `name` | `name` | Canonical role identifier |
| `summary` | `description` | Concise capability summary |
| `capabilities` | `skills[].id` | Direct 1:1 list mapping |
| `constraints` / `disclaimers` | `capabilities.extensions` | Non-bypassable policy hints |
| `auth_schemes` (optional) | `authentication.schemes` | e.g., `["ufq-id", "dpop", "oauth2"]` |

Keep `ROLE.md` as the single source of truth and generate `agent.json` at build time rather than hand-editing both.
