<p align="center">
  <img src="./assets/banner.svg" alt="rolemd — Open ROLE.md Specification & Deterministic Guardrail Compiler" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/Sysruna/rolemd/actions/workflows/ci.yml"><img src="https://github.com/Sysruna/rolemd/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://github.com/Sysruna/rolemd/actions/workflows/contracts.yml"><img src="https://github.com/Sysruna/rolemd/actions/workflows/contracts.yml/badge.svg" alt="Contracts" /></a>
  <a href="https://github.com/Sysruna/rolemd/releases/tag/v1.3.0"><img src="https://img.shields.io/badge/Release-v1.3.0-6366f1?style=flat-square" alt="Release v1.3.0" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/Code-Apache_2.0-3b82f6?style=flat-square" alt="Apache-2.0" /></a>
  <a href="./LICENSE-CONTENT"><img src="https://img.shields.io/badge/Roles%20%26%20Docs-CC--BY--4.0-10b981?style=flat-square" alt="CC-BY-4.0" /></a>
  <a href="./llms.txt"><img src="https://img.shields.io/badge/AI%20Index-llms.txt-22d3ee?style=flat-square" alt="llms.txt" /></a>
</p>

# rolemd — Open Role Specification (`ROLE.md`)

[Korean (`README.ko.md`)](./README.ko.md) · [Agent Spec (`llms.txt`)](./llms.txt) · [Full Context (`llms-full.txt`)](./llms-full.txt) · [Showcase](https://www.sysruna.com/oss/rolemd)

**Standardized, compilable occupational roles and jurisdictional guardrails for AI agents — anchored to ISCO-08 and ISIC Rev. 5.**

While the agentic ecosystem already standardizes tool calls (`MCP`), coding conventions (`AGENTS.md`), and task procedures (`SKILL.md`), there has been no neutral specification for **professional judgment, authority ceilings, and legal compliance**. `rolemd` compiles base professions with industry, country, and operations overlays into a token-budgeted bundle whose safety constraints can **only tighten**.

### Why `rolemd` vs. Ad-Hoc System Prompts?

| Without `rolemd` | With `rolemd` (`ROLE.md`) |
| :--- | :--- |
| Prompts mix persona fluff with critical prohibitions | **Dual-layer format**: strict YAML policy frontmatter + structured judgment Markdown |
| Overlays accidentally relax risk or autonomy limits | **Monotonic security merge**: `max(risk_tier)`, `min(autonomy)`, `intersection(permit)`, `union(forbid)` |
| Prompts bloat past context budgets & drift undetected | **150-line token ceiling**, stale-key failure, and SHA-256 `urn` digest pinning (`--emit-digest`) |
| Tied to a single framework | **Exports cleanly** to `SKILL.md` and `AGENTS.md` (frontmatter stripped by default) |

### Architecture: Orthogonal Monotonic Composition

```mermaid
flowchart LR
  B["Base Role
(ISCO-08 / roles/global)"] --> M["Monotonic Merge Compiler
(tools/compiler/compile_role.py)"]
  I["Industry Overlay
(ISIC Rev. 5)"] --> M
  J["Jurisdiction Overlay
(KR · US · EU Statutes)"] --> M
  O["Operations Overlays
(Desktop · Secret · Watch)"] --> M
  M --> OUT["Compiled ROLE.md / SKILL.md
(<=150 Lines + SHA-256 URN)"]
```

- **Current release:** [`v1.3.0`](https://github.com/Sysruna/rolemd/releases/tag/v1.3.0) — 49 artifacts (24 base roles across `1-managers`/`2-professionals`/`3-technicians`, 4 industries, 3 jurisdictions, 12 operations overlays — **19/19 overlays at 100/100 lint score** — and 6 disclaimers), dual licence with REUSE/SPDX mapping, shared contracts `0.2.2`, weekly triage, token-budget linter, and [machine-readable `llms.txt`](./llms.txt). (Contract specs below remain pinned to [`v0.2.2`](https://github.com/Sysruna/rolemd/releases/tag/v0.2.2).)

## Key Design Principles

1. **Dual-Layer Format (`ROLE.md`)**: Strict YAML frontmatter (normative, machine-enforced truth) + 6 standardized Markdown sections (human- and LLM-readable judgment heuristics, SOPs, and anti-patterns). Compatible with `SKILL.md` (`name`, `description`, folder structure).
2. **Orthogonal Composition (Hub-and-Spoke)**:
   - `roles/global/{major}-{slug}/{isco_4digit}/{role-slug}/ROLE.md` — 100% English canonical base roles (ISCO-08 sharded for 50k+ file scalability).
   - `overlays/industries/{isic_section}/{isic_div}/{slug}.overlay.md` — ISIC Rev. 5 industry domain deltas.
   - `overlays/jurisdictions/{iso}/{isco_major}/{slug}.overlay.md` — Bilingual jurisdiction overlays (English policy logic + native statutory terms & disclaimers).
   - `overlays/operations/{slug}.overlay.md` — Organisation-neutral operations rule packs (unattended watch loops, shared sessions and desktops, secret hygiene, publication gates). Layer on any role, after industry and jurisdiction.
3. **Monotonic Security Merge**: Combining `base_role + industry_overlay + jurisdiction_overlay` can **never weaken** safety:
   - `risk_tier` = `max` (`low < medium < high < critical`)
   - `autonomy_level` = `min` (`autonomous > hotl > hitl_pre_approval > prohibited_direct_practice`)
   - `policies.forbid`, `policies.hitl_gates`, `disclaimers_required` = `union` (append-only)
   - `policies.permit` = `intersection` minus `forbid`
4. **Zero-Trust Supply Chain**: Every PR passes hidden-character/Unicode Tag (`U+E0000-U+E007F`), BiDi, HTML comment, and external Markdown image blocking, JSON Schema validation, monotonic merge checks, and native GitHub Actions DCO (`git commit -s`).
5. **Dual License**: Code, schemas, and tooling are **Apache-2.0** ([LICENSE](LICENSE)); role and overlay Markdown content is **CC-BY-4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)). Licence texts live in [`LICENSES/`](LICENSES/), the per-path mapping in [`.reuse/dep5`](.reuse/dep5) (REUSE), and the attributions in [`NOTICE`](NOTICE).
6. **Portable output (`v0.2`)**: one compiled bundle, two ecosystem exports (`rolemd export --to agents-md|skill-md`, frontmatter stripped by default), a **150-line token-budget ceiling** on the compiled output, **stale overlay keys are a validation failure**, and `rolemd compile --emit-digest` pins a bundle by `urn` + `sha256` so a consumer can close the TOCTOU gap between review and execution.

## Catalog (v1.3.0, 49 Artifacts — originally seeded at v0.2.0 with 31)

- **24 Base Roles** covering all 5 organizational layers (`1-managers: 5`, `2-professionals: 15`, `3-technicians: 4`) covering all (`executive`, `department`, `practitioner`, `specialist`, `oversight`) and all 4 risk tiers (`low`, `medium`, `high`, `critical`).
- **4 Industry Overlays** (ISIC Rev. 5): Section `G`/Division `47` (Retail store operations, POS & procurement), Section `K` (Software/IT/Computing), Section `L` (Finance/Fintech/Insurance), Section `R` (Human Health/Healthcare).
- **3 Jurisdiction Overlays**: `KR` (South Korea), `US` (United States), `EU` (European Union).
- **12 Operations Overlays** (`overlays/operations/`, organisation-neutral — 19/19 overlays score `100/100` on linter): watch-loop integrity, watch credential fallback & report budget, multi-channel acknowledgement discipline, shared desktop contention guard, non-blocking watchdog & handoff, session isolation & secret hygiene, public artifact sanitization gate, payload budget & UI fallback.

### What `v0.2.2` changes

A **closing patch** for the shared contracts and the packaging metadata. **No runtime code, role or overlay content changes:** `tools/validator/validate.py`, `tools/compiler/compile_role.py` and `tools/api/server.py` are the same files, and the 31 seed artifacts are untouched.

- **Shared contracts `0.2.2`** in `schemas/contracts/`: `identifier`, `schema-pin`, `authzen-decision`, `problem` and `receipt`, byte-identical to the sibling projects and pinned by `contracts.lock.json`. `identifier` gains the `agent`, `owner` and `adapter` kinds (14 in total) and allows a dotted reverse-domain namespace (`com.stripe`), and `receipt` pins `receipt_version: "0.2.2"`.
- **`pyproject.toml`** — `disclaimers/*.md` (EU, KR and US statutory and AI-transparency notices) are declared as package data, so a wheel or sdist carries the notices a compiled bundle injects; the distribution version is `0.2.2`.
- **`README.md`** — the ecosystem list states what `vroker` and `syncdok` are, and every version, release and contract reference points at `0.2.2`.
- **Deferred to `v0.3.0`:** the compiler's disclaimer loader (`REPO_ROOT / "disclaimers"`) becomes an `importlib.resources` read so an installed package resolves the same files. That is runtime code and belongs to the `v0.3.0` workstream; see [`docs/BACKLOG_v0.3.0.md`](docs/BACKLOG_v0.3.0.md).

### v0.2.0 additions

Documentation, schema and governance only — no runtime change:

| Artifact | Path | What it adds |
| --- | --- | --- |
| Audit reflection | `docs/P0_AUDIT_v0.2.0.md` | the four `v0.2` design decisions in one page, with links |
| CLI specification | `docs/CLI_SPEC_v0.2.md` | `rolemd` command surface, `export --to`, `--emit-digest`, stable exit codes |
| Token budget | `docs/TOKEN_BUDGET_LINTER.md` | the 150-line ceiling, the exact counting rule, the edit order when over |
| Stale overlay validation | `docs/STALE_OVERLAY_VALIDATION.md` | which overlay members are references, and why a miss fails validation |
| Digest & pinning | `docs/DIGEST_AND_PINNING.md` | `--emit-digest` manifest, `urn` mapping, what a digest does and does not prove |
| Manifests | `spec/v1/digest.schema.json`, `spec/v1/export.schema.json` | machine-readable shape of the digest and export manifests |
| Shared contracts | `schemas/contracts/` | identifier, schema-pin, AuthZEN decision, problem, receipt — byte-identical across the stack, pinned by `contracts.lock.json` |
| Governance | `LICENSES/`, `.reuse/dep5`, `NOTICE`, `GOVERNANCE.md` | dual licence plus REUSE/SPDX, DCO, release gate, errata and dispute handling |

## Quickstart

```bash
# Install minimal Python dependencies (PyYAML + jsonschema)
pip install pyyaml jsonschema

# 1. Run the full validation suite (hygiene + schema + taxonomy + monotonic merge)
python3 tools/validator/validate.py

# 2. Compile a deterministic role bundle (e.g., Software Developer + Finance/Fintech + KR)
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2512/software-developer/ROLE.md   --industry overlays/industries/L/64/finance-fintech-insurance.overlay.md   --jurisdiction overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md   --format rolemd

# 3. Export as an AAIF-compatible SKILL.md
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2512/software-developer/ROLE.md   --format skillmd

# 4. Add operations overlays (repeatable) on top of industry/jurisdiction
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2529/read-only-infra-auditor/ROLE.md   --industry overlays/industries/G/47/store-pos-procurement-operator.overlay.md   --operations overlays/operations/shared-desktop-contention-guard.overlay.md   --format rolemd
```

The `v0.2` command surface (specified, pending implementation) is a wrapper over the same compiler:

```bash
rolemd compile --role <ROLE.md> --industry <overlay> --jurisdiction <overlay> --emit-digest
rolemd export  --role <ROLE.md> --to agents-md          # frontmatter stripped by default
rolemd export  --role <ROLE.md> --to skill-md
rolemd lint    --role <ROLE.md> --max-lines 150 --strict
```

`compile` writes the document to **stdout** and any diagnostic, line count or digest to **stderr**, so `rolemd compile … > bundle.md` stays usable in a pipeline. See [`docs/CLI_SPEC_v0.2.md`](docs/CLI_SPEC_v0.2.md).

## Documents and machine-readable artifacts

Every artifact below is pinned to tag `v0.2.2`, so a consumer can pin what it read and verify the bytes with `sha256`.

| Artifact | Path in the repo | Pinned raw URL |
| --- | --- | --- |
| Role frontmatter schema | `spec/v1/role.schema.json` | [`raw/v0.2.2/spec/v1/role.schema.json`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/spec/v1/role.schema.json) |
| Overlay frontmatter schema | `spec/v1/overlay.schema.json` | [`raw/v0.2.2/spec/v1/overlay.schema.json`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/spec/v1/overlay.schema.json) |
| Digest manifest schema | `spec/v1/digest.schema.json` | [`raw/v0.2.2/spec/v1/digest.schema.json`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/spec/v1/digest.schema.json) |
| Export manifest schema | `spec/v1/export.schema.json` | [`raw/v0.2.2/spec/v1/export.schema.json`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/spec/v1/export.schema.json) |
| Shared contracts (5) | `schemas/contracts/` | [`raw/v0.2.2/schemas/contracts/README.md`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/schemas/contracts/README.md) |
| Contract digest lock | `schemas/contracts/contracts.lock.json` | [`raw/v0.2.2/schemas/contracts/contracts.lock.json`](https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/schemas/contracts/contracts.lock.json) |
| Packaging metadata | `pyproject.toml` | [`blob/v0.2.2/pyproject.toml`](https://github.com/Sysruna/rolemd/blob/v0.2.2/pyproject.toml) |
| Disputes and corrections | `DISPUTES.md` | [`blob/v0.2.2/DISPUTES.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/DISPUTES.md) |
| Specification v1.0 | `spec/v1/SPEC.md` | [`blob/v0.2.2/spec/v1/SPEC.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/spec/v1/SPEC.md) |
| Audit reflection | `docs/P0_AUDIT_v0.2.0.md` | [`blob/v0.2.2/docs/P0_AUDIT_v0.2.0.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/P0_AUDIT_v0.2.0.md) |
| CLI specification | `docs/CLI_SPEC_v0.2.md` | [`blob/v0.2.2/docs/CLI_SPEC_v0.2.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/CLI_SPEC_v0.2.md) |
| Token budget | `docs/TOKEN_BUDGET_LINTER.md` | [`blob/v0.2.2/docs/TOKEN_BUDGET_LINTER.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/TOKEN_BUDGET_LINTER.md) |
| Stale overlay validation | `docs/STALE_OVERLAY_VALIDATION.md` | [`blob/v0.2.2/docs/STALE_OVERLAY_VALIDATION.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/STALE_OVERLAY_VALIDATION.md) |
| Digest & pinning | `docs/DIGEST_AND_PINNING.md` | [`blob/v0.2.2/docs/DIGEST_AND_PINNING.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/DIGEST_AND_PINNING.md) |
| Contracts, as consumed here | `docs/CONTRACTS.md` | [`blob/v0.2.2/docs/CONTRACTS.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/docs/CONTRACTS.md) |
| Governance | `GOVERNANCE.md` | [`blob/v0.2.2/GOVERNANCE.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/GOVERNANCE.md) |
| Security policy | `SECURITY.md` | [`blob/v0.2.2/SECURITY.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/SECURITY.md) |
| Changelog | `CHANGELOG.md` | [`blob/v0.2.2/CHANGELOG.md`](https://github.com/Sysruna/rolemd/blob/v0.2.2/CHANGELOG.md) |

## Repository Layout

```text
spec/v1/                 # Open Role Specification v1.0, JSON Schemas, digest/export manifests
roles/global/            # Canonical English base roles (ISCO-08 sharded)
overlays/industries/     # ISIC Rev. 5 industry overlays
overlays/jurisdictions/  # Bilingual country/region legal & cultural overlays
overlays/operations/     # Organisation-neutral operations rule packs
taxonomies/              # Official ISCO-08 & ISIC Rev. 5 reference tables
disclaimers/             # Centralized statutory & AI transparency disclaimers
tools/validator/         # Hygiene, schema, taxonomy, and monotonic merge validator
tools/compiler/          # Deterministic role compiler & SKILL.md exporter
schemas/contracts/       # Five shared contracts (identifier, schema-pin, authzen-decision, problem, receipt) + lock
docs/                    # CLI, token budget, stale overlay, digest, contracts, audit reflection
LICENSES/                # Apache-2.0, CC-BY-4.0, CC0-1.0 texts (REUSE)
```

## Part of the Open AI Agent Stack ([Sysruna](https://github.com/Sysruna))

Every Sysruna block works independently and links cleanly via shared `v0.2.2` contracts (see [`llms.txt`](./llms.txt) for AI indexing):

- **[`ufq-id`](https://github.com/Sysruna/ufq-id)** — Post-quantum ephemeral agent identity (`ML-KEM-768` TOFU + `BLAKE3` ratchet + Redis Lua CAS)
- **[`rolemd`](https://github.com/Sysruna/rolemd)** — Portable `ROLE.md` job profiles, monotonic safety merge & `SKILL.md` / `AGENTS.md` compiler
- **[`vestmd`](https://github.com/Sysruna/vestmd)** — `VEST.md` JIT least-privilege delegation, AuthZEN 1.0 & confused-deputy parameter guards
- **[`agentapis`](https://github.com/Sysruna/agentapis)** — Machine-readable catalog of agent-allowed APIs, MCP servers & x402 endpoints
- **[`syncdok`](https://github.com/Sysruna/syncdok)** — ToS-safe multi-agent docking hub uniting CLI agents, BYOK APIs & local models for one owner
- **[`fromfive`](https://github.com/Sysruna/fromfive)** — Standalone personal AI staff & zero-token 5-minute pulse watcher with hard cost circuit breakers
- **[`vroker`](https://github.com/Sysruna/vroker)** — Open `VROKER.md` protocol for agent sourcing, barter credits & deterministic milestone escrow

## Contributing

All contributions require a Developer Certificate of Origin sign-off (`git commit -s`) and human verification of domain facts. See [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), [DISPUTES.md](DISPUTES.md) and [SECURITY.md](SECURITY.md). A role or overlay is a statement about a profession and a jurisdiction; a change to a statutory reference or a guardrail is reviewed by a human who read the statute, not by a linter.

## License

- **Code, schemas, tooling** (`tools/`, `spec/`, `schemas/`, `.github/`): **Apache-2.0** — [`LICENSE`](LICENSE), [`LICENSES/Apache-2.0.txt`](LICENSES/Apache-2.0.txt)
- **Role and overlay Markdown, taxonomy crosswalks, disclaimers** (`roles/`, `overlays/`, `taxonomies/`, `disclaimers/`): **CC-BY-4.0** — [`LICENSE-CONTENT`](LICENSE-CONTENT), [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)
- **Documentation** (`docs/`, root Markdown): **CC-BY-4.0**
- Per-path mapping: [`.reuse/dep5`](.reuse/dep5) (REUSE specification) and [`NOTICE`](NOTICE), which also carries the upstream ISCO-08, ISIC Rev. 5, ESCO and O*NET attributions.

<!-- sysruna-ecosystem-v022 -->
## Sysruna Agent-Native Control Plane (31 Modular Repositories)

Every module in the **[Sysruna](https://github.com/Sysruna)** ecosystem is **100% standalone**, vendor-neutral, licensed under **Apache-2.0**, and shares **byte-pinned `v0.2.2` Draft 2020-12 JSON Schema contracts**, **RFC 9457 Problem Details**, and **stateless MCP `2026-07-28`**. Compose any subset independently or orchestrate **29 registered downstream services** behind [`Sysruna/ereon`](https://github.com/Sysruna/ereon) (`factscan` incubates Stage-1 inside `siftdex`).

- **Identity & Secrets**: [`ufq-id`](https://github.com/Sysruna/ufq-id) · [`safedok`](https://github.com/Sysruna/safedok) · [`sigpass`](https://github.com/Sysruna/sigpass)
- **Governance, Evaluation, Grants & Discovery**: [`rolemd`](https://github.com/Sysruna/rolemd) · [`vestmd`](https://github.com/Sysruna/vestmd) · [`agentapis`](https://github.com/Sysruna/agentapis) · [`toolskim`](https://github.com/Sysruna/toolskim) · [`gorigate`](https://github.com/Sysruna/gorigate) · [`spanproof`](https://github.com/Sysruna/spanproof) · [`seednow`](https://github.com/Sysruna/seednow) · [`factscan`](https://github.com/Sysruna/factscan)
- **Memory, Kinship & Routing**: [`memseal`](https://github.com/Sysruna/memseal) · [`wayve`](https://github.com/Sysruna/wayve) · [`fromfive`](https://github.com/Sysruna/fromfive) · [`folkdex`](https://github.com/Sysruna/folkdex)
- **Execution, Browser, Voice, KVM, Spatial & Alerts**: [`kaged`](https://github.com/Sysruna/kaged) · [`leowser`](https://github.com/Sysruna/leowser) · [`clearsip`](https://github.com/Sysruna/clearsip) · [`knokup`](https://github.com/Sysruna/knokup) · [`brefin`](https://github.com/Sysruna/brefin) · [`cellvane`](https://github.com/Sysruna/cellvane) · [`siftdex`](https://github.com/Sysruna/siftdex) · [`keyhelm`](https://github.com/Sysruna/keyhelm) · [`tiltmo`](https://github.com/Sysruna/tiltmo)
- **Orchestration, Stage, Intents, Intake & Settlement**: [`ereon`](https://github.com/Sysruna/ereon) · [`syncdok`](https://github.com/Sysruna/syncdok) · [`relaypad`](https://github.com/Sysruna/relaypad) · [`vroker`](https://github.com/Sysruna/vroker) · [`mimeroom`](https://github.com/Sysruna/mimeroom) · [`podtap`](https://github.com/Sysruna/podtap) · [`askbay`](https://github.com/Sysruna/askbay)

Indexes: [Portal (`www.sysruna.com/oss`)](https://www.sysruna.com/oss) · [Org Profile](https://github.com/Sysruna) · [OSS Benchmarks](https://github.com/Sysruna/.github/blob/main/docs/OSS_BENCHMARKS.md) · [`llms.txt`](https://www.sysruna.com/llms.txt) · [`llms-full.txt`](https://www.sysruna.com/llms-full.txt)
<!-- /sysruna-ecosystem-v022 -->

## RFC-001 (v2) Compatibility (`v1.2.0`)

RFC-001 (v2) `RELEASE_TAG = v1.2.0` and enriched `POST /v1/compile` returning `role_digest`, `intent_tags`, and `forbidden_actions` for one-click friend onboarding and `router_classified` group routing.

---

Homepage: https://www.sysruna.com
