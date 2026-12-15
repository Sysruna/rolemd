# `rolemd` P0 architecture audit — reflected design (`v0.2.0`)

- **Scope of this release:** documentation, JSON Schema contracts and governance only. No runtime behaviour is added or changed: `tools/validator/validate.py` and `tools/compiler/compile_role.py` keep the same commands, and the three CI gates keep the same tests.
- **Companion documents:** [`CLI_SPEC_v0.2.md`](./CLI_SPEC_v0.2.md) (command surface, exit codes, compatibility with today's scripts), [`TOKEN_BUDGET_LINTER.md`](./TOKEN_BUDGET_LINTER.md) (150-line ceiling), [`STALE_OVERLAY_VALIDATION.md`](./STALE_OVERLAY_VALIDATION.md) (`gastown` stale-key failure), [`DIGEST_AND_PINNING.md`](./DIGEST_AND_PINNING.md) (`--emit-digest`, TOCTOU), [`CONTRACTS.md`](./CONTRACTS.md) (shared contracts), [`GOVERNANCE.md`](../GOVERNANCE.md), and the machine-readable manifests in [`spec/v1/digest.schema.json`](../spec/v1/digest.schema.json) and [`spec/v1/export.schema.json`](../spec/v1/export.schema.json).
- **Audit basis:** an internal P0 architecture audit of the role corpus, dated 2026-12-15, restated here in public form so contributors can hold the project to it.

## 1. Coexistence with the `AGENTS.md` / `SKILL.md` ecosystem

`rolemd` does not replace the ecosystems that already exist for agent instructions; it sits underneath them and produces what they consume:

| Standard | What it carries | How `rolemd` relates |
| --- | --- | --- |
| `AGENTS.md` | repository-level coding and contribution rules | an **export target**: a compiled role bundle rendered as plain Markdown |
| `SKILL.md` | reusable task procedures with frontmatter | an **export target**: the same bundle rendered with the compatible frontmatter |
| `ROLE.md` | professional judgment, authority boundaries, jurisdictional guardrails | the **source** of truth |

The exporter is `rolemd export --to agents-md|skill-md`. Two decisions are fixed:

1. **The command name is `rolemd`.** Not `rolem`, not `role-md`, not an alias. A misspelled command is a support ticket and a broken CI cache key; one name removes both.
2. **Frontmatter stripping is the default for `agents-md`.** A runtime that reads an `AGENTS.md` treats a leading `---` block as content or as a parse error, and neither is what the author meant. `--keep-frontmatter` is the explicit escape hatch.

The export is a view of one compiled bundle, never a second source of truth: there is no import path back into `ROLE.md`.

## 2. Token budget: the 150-line ceiling

Source limits exist (`base_role` ≤ 300 lines, overlay ≤ 130), but they bound the inputs, not the output — and the output is what a runtime actually loads into its context. Past the window, the tail is truncated, and the tail is where disclaimers and guardrails live: a bundle that is too long does not degrade gracefully, it loses exactly the safety lines.

So the linter measures the **compiled/exported** artifact against a **150-line ceiling**: warning by default, failure with `--strict`, with an exact counting rule (every emitted line counts for `rolemd` and `agents-md`; the `skill-md` frontmatter is excluded because the runtime parses it as metadata). CI placement is a new Gate 2c, deliberately not switched on before the implementation exists. Details and the "when a bundle is over" edit order are in [`TOKEN_BUDGET_LINTER.md`](./TOKEN_BUDGET_LINTER.md).

## 3. Stale overlay keys fail validation

An overlay is a delta; its members name things in the base role. Rename a permitted action, retire a disclaimer, or rename a role directory, and the overlay's reference dangles — silently. Nothing fails to parse, the merge still looks plausible, and the compiled policy either over-permits (a restriction that no longer matches anything) or fails closed for no traceable reason. That is the **`gastown` pattern**, and it is what happens the first time a base role is cleaned up.

The four reference members (`permit_restrict[]`, `disclaimers_required[]`, `applies_to.role_slugs[]`, `applies_to.isco_majors[]`) are therefore checked against their resolution target and a miss is a **validation failure** (exit code `14`), not a warning, with a message that names the overlay, the line, the base and the nearest existing key. There is no waiver flag. [`STALE_OVERLAY_VALIDATION.md`](./STALE_OVERLAY_VALIDATION.md).

## 4. `rolemd compile --emit-digest` (TOCTOU pinning)

A bundle is compiled at one time and executed at another; in between, the base role can change. The consumer believes it executes what was reviewed. `--emit-digest` closes that gap with an identity the consumer pins:

```json
{"urn":"urn:x-sysruna:role:global/software-developer@1.0.0","sha256":"sha256:…",
 "compiler":{"name":"rolemd","version":"0.2.0"},"inputs":[{"urn":"…","sha256":"sha256:…"}],
 "output":{"format":"rolemd","sha256":"sha256:…","total_lines":143}}
```

- The digest is over the **emitted bytes** (UTF-8, LF, no BOM), so a consumer recomputes it from the file it received.
- `inputs[]` pins every source file, so "did the base change after I reviewed it?" is answerable without trusting the compiler.
- **No timestamps:** re-compiling unchanged inputs yields an identical manifest, so a diff in CI means a real change.
- A digest is a **checksum, not a signature**. Authenticity comes from pinning the digest out of band. [`DIGEST_AND_PINNING.md`](./DIGEST_AND_PINNING.md), schema in [`spec/v1/digest.schema.json`](../spec/v1/digest.schema.json).

## 5. Shared contracts and governance lock

> **v0.2.1 note:** the shared contracts were replaced by the upstream `0.2.1` five-contract set (`identifier`, `schema-pin`, `authzen-decision`, `problem`, `receipt`) with a single `contracts.lock.json`; see [`schemas/contracts/`](../schemas/contracts/) and the `v0.2.1` entry in [`CHANGELOG.md`](../CHANGELOG.md). The paragraph below records the `v0.2.0` state.

The four lightweight contracts — identity (`urn` + `sha256`), JSON Schema Draft 2020-12 with `schema_version` and a pinned raw URL, AuthZEN 1.0 decisions with RFC 9457/6750 errors, and the common receipt envelope — are published in [`schemas/contracts/`](../schemas/contracts/) with a sha256 lock and a CI check. Governance (dual licence plus REUSE/SPDX, `NOTICE`, DCO 1.1, OIDC trusted publishing instead of a long-lived token, a manual release gate, topics and raw-URL index alignment, errata and dispute handling) is in [`GOVERNANCE.md`](../GOVERNANCE.md). The release is tag `v0.2.0`.

## What this release deliberately does not do

- It does not implement `rolemd export`, `--emit-digest`, the linter or the stale-key check. Those are code; they belong to the runtime workstream. This release publishes the specification and the JSON Schema so the implementation has a contract to satisfy.
- It does not change `spec/v1/role.schema.json` or `overlay.schema.json`. Adding the v0.2 behaviours to the frontmatter schema would invalidate the 31 artifacts in the seed corpus, and a corpus-wide migration is a separate, reviewable change.
- It does not switch on a new CI gate that would fail on the current corpus. The DCO check already exists; the contract-digest check is added because it can pass today.
