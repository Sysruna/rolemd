# rolemd — Open Role Specification (`ROLE.md`)

**rolemd** is an open-source, vendor-neutral library of standardized occupation and organizational role specifications (`ROLE.md`) anchored to international statistical taxonomies (**ISCO-08** and **ISIC Rev. 5**).

While the agentic ecosystem already has open standards for tool connectivity (`MCP`), repository coding rules (`AGENTS.md`), reusable task procedures (`SKILL.md`), and inter-agent delegation (`A2A`), there has been no neutral, compilable specification for **professional judgment, authority boundaries, and jurisdictional compliance**. `rolemd` fills that gap.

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
5. **Dual License**: Code, schemas, and tooling are **Apache-2.0** ([LICENSE](LICENSE)); role and overlay Markdown content is **CC-BY-4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)).

## Seed Catalog (v0.2.0-alpha, 31 Artifacts)

- **16 Base Roles** covering all 5 organizational layers (`executive`, `department`, `practitioner`, `specialist`, `oversight`) and all 4 risk tiers (`low`, `medium`, `high`, `critical`).
- **4 Industry Overlays** (ISIC Rev. 5): Section `G`/Division `47` (Retail store operations, POS & procurement), Section `K` (Software/IT/Computing), Section `L` (Finance/Fintech/Insurance), Section `R` (Human Health/Healthcare).
- **3 Jurisdiction Overlays**: `KR` (South Korea), `US` (United States), `EU` (European Union).
- **8 Operations Overlays** (`overlays/operations/`, organisation-neutral): watch-loop integrity, watch credential fallback & report budget, multi-channel acknowledgement discipline, shared desktop contention guard, non-blocking watchdog & handoff, session isolation & secret hygiene, public artifact sanitization gate, payload budget & UI fallback.

### v0.2.0-alpha Additions

| Artifact | Path | What it adds |
| --- | --- | --- |
| `read-only-infra-auditor` (base role, ISCO 2529) | `roles/global/2-professionals/2529/read-only-infra-auditor/` | Inventory a live host without changing it; produce a rebuild/migration checklist |
| `store-pos-procurement-operator` (industry overlay, ISIC G/47) | `overlays/industries/G/47/` | Incremental sync and single-session discipline for POS/procurement automation |
| 8 operations overlays | `overlays/operations/` | Failure modes observed in real agent operations, normalised from 12 submitted rule packs |

Operations overlays enter the merge as a third overlay family, so `base_role + industry + jurisdiction + operations` remains monotonic: risk can only rise, autonomy can only tighten, and `forbid` / `hitl_gates` are append-only.

## Quickstart

```bash
# Install minimal Python dependencies (PyYAML + jsonschema)
pip install pyyaml jsonschema

# 1. Run full Day 1-15 validation suite (hygiene + schema + taxonomy + monotonic merge)
python3 tools/validator/validate.py

# 2. Compile a deterministic role bundle (e.g., Software Developer + Finance/Fintech + KR)
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2512/software-developer/ROLE.md   --industry overlays/industries/L/64/finance-fintech-insurance.overlay.md   --jurisdiction overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md   --format rolemd

# 3. Export as an AAIF-compatible SKILL.md
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2512/software-developer/ROLE.md   --format skillmd

# 4. Add operations overlays (repeatable) on top of industry/jurisdiction
python3 tools/compiler/compile_role.py   --role roles/global/2-professionals/2529/read-only-infra-auditor/ROLE.md   --industry overlays/industries/G/47/store-pos-procurement-operator.overlay.md   --operations overlays/operations/shared-desktop-contention-guard.overlay.md   --format rolemd
```

## Repository Layout

```text
spec/v1/                 # Open Role Specification v1.0 & JSON Schemas
roles/global/            # Canonical English base roles (ISCO-08 sharded)
overlays/industries/     # ISIC Rev. 5 industry overlays
overlays/jurisdictions/  # Bilingual country/region legal & cultural overlays
overlays/operations/     # Organisation-neutral operations rule packs
taxonomies/              # Official ISCO-08 & ISIC Rev. 5 reference tables
disclaimers/             # Centralized statutory & AI transparency disclaimers
tools/validator/         # Hygiene, schema, taxonomy, and monotonic merge validator
tools/compiler/          # Deterministic role compiler & SKILL.md exporter
```

## Contributing

All contributions require a Developer Certificate of Origin sign-off (`git commit -s`) and human verification of domain facts. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
