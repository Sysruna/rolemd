# Changelog


## [1.3.0] - 2026-12-28

- Added ISCO-08 unit groups `3511` and `3514` plus 3 new `3-technicians` roles (`ict-operations-monitor`, `release-verification-technician`, `access-permission-audit-technician`); zero thin ISCO groups (`1-managers: 5`, `2-professionals: 15`, `3-technicians: 4`).
- Upgraded all **19/19 overlays to `100/100`** on `tools/validator/lint.py --artifact skill-md --strict` (`0` trigger overlaps, `0` over budget, YAML frontmatter untouched).
- Relaxed `GUARDRAIL_RE` for numbered/prefixed guardrail headings, added body `## Triggers — When to Use` bullet extraction to `find_trigger_overlaps`, and documented `overlay.schema.json` compatibility in `docs/TOKEN_BUDGET_LINTER.md §7`.
- Verified `24 base roles x 19 overlays = 456` monotonic merge combinations and `unittest` 11/11 OK.

## [1.2.0] - 2026-12-24

- RFC-001 (v2) `RELEASE_TAG = v1.2.0` and enriched `POST /v1/compile` returning `role_digest`, `intent_tags`, and `forbidden_actions` for one-click friend onboarding and `router_classified` group routing.
- Synced `schemas/contracts/contracts.lock.json` with RFC-001 (v2) `v0.3.0` wire schemas (base `0.2.2` contracts unchanged).

## [0.2.2-ecosystem] - 2026-12-22
- Synchronized `README.md` with the 18-module `Sysruna` Agent-Native Control Plane (`toolskim`, `memseal`, `sigpass`, `clearsip`).


All notable changes to `rolemd` and the `ROLE.md` specification are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the specification follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html) as described in [GOVERNANCE.md](GOVERNANCE.md).

## [v0.2.2] — 2026-12-15

Closing patch for the shared contracts and the packaging metadata. **No runtime code, role or overlay content changes:** `tools/validator/validate.py`, `tools/compiler/compile_role.py` and `tools/api/server.py` are the same files, and the 31 seed artifacts are untouched.

### Added

- `docs/BACKLOG_v0.3.0.md` — the runtime backlog this patch deliberately leaves alone: the `importlib.resources` disclaimer loader, `rolemd export`, `--emit-digest`, the token-budget linter and the stale-overlay check.

### Changed

- `schemas/contracts/` — replaced with the upstream `0.2.2` set (`identifier`, `schema-pin`, `authzen-decision`, `problem`, `receipt`) and the single `contracts.lock.json`, byte-identical to the sibling repositories. `identifier.schema.json` adds the `agent`, `owner` and `adapter` kinds (14 in total) and a dotted reverse-domain namespace; `receipt.schema.json` pins `receipt_version: "0.2.2"`. The contract workflow validates the new lock unchanged.
- `pyproject.toml` — `disclaimers/*.md` declared as package data (`[tool.setuptools.data-files]`, installed under `share/rolemd/disclaimers/{eu,kr,us}`) so a wheel or sdist carries the notices a compiled bundle injects; distribution version `0.2.2`.
- `README.md` — the ecosystem list now states what `vroker` (open sourcing, barter and escrow protocol) and `syncdok` (ToS-safe agent docking hub for one owner) are; release, version and contract references point at `0.2.2`.
- `docs/CONTRACTS.md`, `GOVERNANCE.md`, `schemas/contracts/README.md` — the contract set at `0.2.2`, the two wire schemas (`pulse`, `claim`) recorded in the lock, and pinned raw URLs at `v0.2.2`.

### Notes

- The compiler still resolves disclaimers from the checkout (`REPO_ROOT / "disclaimers"`). Run from an installed package that path points inside `site-packages`, so the `importlib.resources` loader is `v0.3.0` runtime work and is recorded in [`docs/BACKLOG_v0.3.0.md`](docs/BACKLOG_v0.3.0.md), not changed here.

## [v0.2.1] — 2026-12-15

Hotfix release. **No runtime code is added or changed:** `tools/validator/validate.py`, `tools/compiler/compile_role.py` and `tools/api/server.py` are the same files, and the 31 seed artifacts are untouched.

### Added

- `pyproject.toml` — distribution metadata (`sysruna-rolemd`, version `0.2.1`, Apache-2.0) and a `rolemd` console entry point mapped to the existing deterministic compiler (`tools/compiler/compile_role.py:main`). The `v0.2` command surface stays specified by [`docs/CLI_SPEC_v0.2.md`](docs/CLI_SPEC_v0.2.md), not implemented.
- `DISPUTES.md` — dispute, correction and appeal policy: what can be contested, who may raise it, the 24-hour acknowledgement / 72-hour first-review / 7-day resolution windows, possible outcomes, maintainer recusal, and appeal.

### Changed

- `schemas/contracts/` — replaced with the upstream `0.2.1` set (`identifier`, `schema-pin`, `authzen-decision`, `problem`, `receipt`) and the single `contracts.lock.json`, byte-identical to the sibling repositories. `identity.schema.json`, `decision.schema.json` and `CONTRACTS.lock.json` are removed rather than kept beside the new files.
- `.github/workflows/contracts.yml` — validates exactly the locked contract set (file names, `$id` per file, Draft 2020-12), verifies `sha256` and byte length of every locked file, and fails on a contract file the lock does not list.
- `README.md`, `docs/CONTRACTS.md` — the five-contract mapping, the new lock path, `fromfive` and `vroker` in the ecosystem list, and `v0.2.1` pinned raw URLs.
- `GOVERNANCE.md`, `CONTRIBUTING.md` — shared-contract section and lock path updated; `DISPUTES.md` added to the CC-BY-4.0 root-Markdown licence map.

## [v0.2.0] — 2026-12-15

Documentation, JSON Schema and governance release. **No runtime behaviour is added or changed:** `tools/validator/validate.py` and `tools/compiler/compile_role.py` keep the same commands, the three CI gates keep the same tests, and the 31 seed artifacts are unchanged.

### Added

- `docs/P0_AUDIT_v0.2.0.md` — the P0 architecture audit reflected in public form: `AGENTS.md` / `SKILL.md` coexistence, the `rolemd` command name, the 150-line token budget, stale overlay validation, and TOCTOU pinning by digest.
- `docs/CLI_SPEC_v0.2.md` — command surface (`rolemd validate|compile|export|lint`), `export --to agents-md|skill-md` with frontmatter stripping by default, `compile --emit-digest`, stdout/stderr discipline, stable exit codes `0–16`, and the compatibility table with today's scripts.
- `docs/TOKEN_BUDGET_LINTER.md` — the 150-line ceiling on compiled and exported output, the exact counting rule, warn-versus-fail behaviour, the Gate 2c placement, and the edit order when a bundle is over.
- `docs/STALE_OVERLAY_VALIDATION.md` — which overlay members are references (`permit_restrict[]`, `disclaimers_required[]`, `applies_to.role_slugs[]`, `applies_to.isco_majors[]`), the error format (exit code `14`), why it fails rather than warns, and the migration procedure.
- `docs/DIGEST_AND_PINNING.md` — `--emit-digest` manifest, what each digest covers, reproducibility rules (no timestamps), the `urn:rolemd:` → `urn:x-sysruna:` mapping, and what a digest does and does not prove.
- `docs/CONTRACTS.md` — how the four shared contracts land on a role bundle.
- `spec/v1/digest.schema.json`, `spec/v1/export.schema.json` — machine-readable shapes of the digest and export manifests.
- `schemas/contracts/` — the four lightweight shared contracts (identity, decision, problem, receipt), their README, and `CONTRACTS.lock.json` with a sha256 per file and a pinned raw URL at `v0.2.0`.
- `LICENSES/` — Apache-2.0, CC-BY-4.0 and CC0-1.0 licence texts; `.reuse/dep5` — per-path REUSE mapping.
- `.github/workflows/contracts.yml` — Draft 2020-12 validation of every contract schema and verification of the digest lock.
- `CHANGELOG.md` — this file.

### Changed

- `NOTICE` — dual-licence map restated with REUSE and `LICENSES/`, plus attributions for the standards the schemas quote (JSON Schema 2020-12, RFC 9457/6750/8785, AuthZEN 1.0, `AGENTS.md`, `SKILL.md`).
- `GOVERNANCE.md` — licence map, DCO author matching, corpus change control including the stale-reference rule and the output ceiling, supply chain and manual release gate, topics/raw-URL index alignment, shared contract process, and errata/dispute handling.
- `CONTRIBUTING.md` — licence table and REUSE note, overlay reference duty, the 150-line rule with the "do not trim guardrails" order, statutory-source expectations, and the contract-change process.
- `README.md` — `v0.2.0` additions table, pinned raw-URL index of every artifact, the specified CLI surface, repository layout including `schemas/contracts/` and `docs/`, licence section, and the sibling-project index.

### Notes

- Runtime work not in this release: `rolemd export`, `--emit-digest`, the token-budget linter, the stale-overlay check, and the Gate 2c CI step. The specification and the JSON Schemas are published so the implementation has a contract to satisfy.
- `spec/v1/role.schema.json` and `spec/v1/overlay.schema.json` are unchanged: adding the v0.2 behaviours to the frontmatter schema would invalidate the seed corpus, and a corpus-wide migration is a separate, reviewable change.

## [v0.2.0-alpha] — 2026-12-14

### Added

- 8 organisation-neutral operations overlays (`overlays/operations/`): watch-loop integrity, watch credential fallback & report budget, multi-channel acknowledgement discipline, shared desktop contention guard, non-blocking watchdog & handoff, session isolation & secret hygiene, public artifact sanitization gate, payload budget & UI fallback.
- `read-only-infra-auditor` base role (ISCO 2529): inventory a live host without changing it.
- `store-pos-procurement-operator` industry overlay (ISIC G/47).
- Operations overlays enter the merge as a third overlay family, so `base + industry + jurisdiction + operations` stays monotonic.

### Changed

- `overlay.schema.json`: `kind` gained `operations_overlay`; all v0.1 artifacts remain valid.

## [v0.1.0-alpha] — 2026-12-12

### Added

- Open Role Specification v1.0 (`spec/v1/SPEC.md`), role and overlay JSON Schemas, and the taxonomy reference tables (ISCO-08, ISIC Rev. 5).
- 16 base roles across 5 organisational layers and 4 risk tiers, 4 industry overlays (G/47, K, L, R), and 3 jurisdiction overlays (KR, US, EU).
- Validator (hygiene, schema, taxonomy, monotonic merge), deterministic compiler, and `SKILL.md` exporter.
- Three CI gates including a native DCO sign-off check.
