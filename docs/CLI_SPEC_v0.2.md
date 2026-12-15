# `rolemd` CLI specification (v0.2)

**Status.** This page specifies the command-line surface of `rolemd` `v0.2.0`. The repository's `v0.2.0` release is documentation, JSON Schema and governance only — the commands below that are marked *pending* are implemented by the runtime workstream, not in this release. What exists today is `tools/validator/validate.py` and `tools/compiler/compile_role.py --format rolemd|skillmd`, which the specification keeps compatible.

## 1. Command name

The executable is **`rolemd`**. The name is fixed: the project, the repository, the package and the command share it, and a shortened or misspelled form (`rolem`, `role-md`, `rolemd-cli`) is never accepted as an alias. A typo in a command name is a support ticket and a broken CI cache key; one name removes both.

```
rolemd <command> [options]
```

| Command | Purpose | Status |
| --- | --- | --- |
| `rolemd validate` | hygiene, schema, taxonomy and monotonic-merge checks over the whole corpus | exists as `tools/validator/validate.py`; wrapper pending |
| `rolemd compile` | compile `base + industry + jurisdiction + operations` into one deterministic bundle | exists as `tools/compiler/compile_role.py`; `--emit-digest` pending |
| `rolemd export` | export a compiled bundle as an ecosystem artifact (`AGENTS.md`, `SKILL.md`) | pending |
| `rolemd lint` | token-budget and stale-overlay lint over compiled output | pending |

## 2. `rolemd compile`

```bash
rolemd compile \
  --role roles/global/2-professionals/2512/software-developer/ROLE.md \
  [--industry overlays/industries/L/64/finance-fintech-insurance.overlay.md] \
  [--jurisdiction overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md] \
  [--operations overlays/operations/<slug>.overlay.md ...] \
  [--format rolemd|skillmd] \
  [--emit-digest] \
  [--digest-out <file>] \
  [--max-lines <n>|--no-budget] \
  [--out <file>]
```

Contract of the command:

- **Deterministic.** The same inputs and the same compiler version produce byte-identical output. Frontmatter is dumped with sorted keys and the body order is fixed (disclaimers, base body, overlays in the order given).
- **Monotonic.** `risk_tier` takes the maximum, `autonomy_level` the minimum, `forbid` / `hitl_gates` / `disclaimers_required` the union, and `permit` the intersection minus `forbid`. The compiler never emits a bundle that weakens its base.
- **stdout is the document.** `--out` may redirect it, but no command writes the document and diagnostics to the same stream. A warning, a line count or a digest goes to **stderr** unless `--digest-out` / `--out` says otherwise, so `rolemd compile … > bundle.md` stays usable in a pipeline.
- **Exit codes** are in §6.

## 3. `rolemd export --to agents-md | skill-md`

```bash
rolemd export \
  --role roles/global/2-professionals/2512/software-developer/ROLE.md \
  [--industry <overlay>] [--jurisdiction <overlay>] [--operations <overlay> ...] \
  --to agents-md|skill-md \
  [--keep-frontmatter] [--out <file>]
```

Two targets, one compile:

| Target | Output shape | Frontmatter |
| --- | --- | --- |
| `agents-md` | plain Markdown: `# <name>`, then the six sections, then overlay sections | **stripped by default** |
| `skill-md` | `SKILL.md`: YAML frontmatter with `name`, `description`, `license`, `metadata{role_id, risk_tier, autonomy_level, isco_08, isic_rev5, jurisdiction}`, then the body | kept (that *is* the target format) |

`--keep-frontmatter` (or `--no-strip-frontmatter`) is the escape hatch for a target runtime that understands the frontmatter. The default is stripping, because the target formats are consumed as *instructions*: a runtime that reads `AGENTS.md` treats a leading `---` block as either content or a parse error, and neither is what the author intended. Stripping is a formatting decision only — the normative merged values still live in the `ROLE.md` source and in the digest manifest.

The export is a view of one compiled bundle. It is not a second source of truth: there is no way to import an `AGENTS.md` back into a `ROLE.md`.

## 4. `rolemd compile --emit-digest`

```bash
rolemd compile --role <ROLE.md> [...] --emit-digest
# stderr:
{"schema_version":"1.0","urn":"urn:x-sysruna:role:global/software-developer@1.0.0","sha256":"sha256:<64 hex>", ...}
```

The digest object is specified in [`spec/v1/digest.schema.json`](../spec/v1/digest.schema.json) and explained in [`DIGEST_AND_PINNING.md`](./DIGEST_AND_PINNING.md). It carries the bundle identity (`urn` + `sha256`), the compiler name and version, and the identity of every input, so a consumer can pin what it executed against and detect a changed base after the fact (TOCTOU).

Rules:

- The digest is over the **exact emitted bytes** (UTF-8, LF line endings, no BOM), so `sha256(rolemd compile …)` and the manifest agree.
- `--digest-out <file>` writes the object to a file; without it, the object goes to stderr as one line of JSON. The document stream is never polluted.
- `--emit-digest` does not change the document. The same command without the flag produces the same bytes.
- Timestamps are **not** part of the digest inputs; a manifest is reproducible, and a re-compile of unchanged inputs yields the same digest.

## 5. `rolemd lint`

```bash
rolemd lint --role <ROLE.md> [overlays...] --max-lines 150 [--strict]
```

Checks the compiled and exported output against the token budget ([`TOKEN_BUDGET_LINTER.md`](./TOKEN_BUDGET_LINTER.md)) and the stale-overlay rule ([`STALE_OVERLAY_VALIDATION.md`](./STALE_OVERLAY_VALIDATION.md)). `--strict` turns warnings into failures; without it, a budget overrun is a warning and a stale overlay key is always an error.

## 6. Exit codes

A stable exit code lets CI distinguish "the corpus is wrong" from "the invocation is wrong" without parsing text.

| Code | Meaning |
| --- | --- |
| `0` | success |
| `2` | usage error (unknown flag, missing required argument) |
| `10` | hygiene failure (hidden character, BiDi, HTML comment, external image) |
| `11` | schema failure (frontmatter does not match `spec/v1/*.schema.json`) |
| `12` | taxonomy failure (ISCO/ISIC code unknown) |
| `13` | monotonic-merge failure (a merge would weaken the base) |
| `14` | stale overlay key (an overlay references a base key that no longer exists) |
| `15` | token-budget failure (`--strict` and the output exceeds `--max-lines`) |
| `16` | output or digest error (unwritable target, self-inconsistent manifest) |

## 7. Compatibility with what exists today

| Today | `v0.2.0` specification | Migration |
| --- | --- | --- |
| `python3 tools/compiler/compile_role.py --role … --format skillmd` | `rolemd export --to skill-md` | the old flag keeps working; the new command is a wrapper with stripping as default |
| `python3 tools/compiler/compile_role.py --format rolemd` | `rolemd compile --format rolemd` | identical output |
| `python3 tools/validator/validate.py` | `rolemd validate` | identical checks and messages |
| no digest | `rolemd compile --emit-digest` | new, additive: no existing invocation changes |

Nothing in this specification requires a repository layout change: `roles/`, `overlays/`, `spec/`, `taxonomies/`, `disclaimers/` stay as they are, and `tools/` remains the home of the reference implementation.
