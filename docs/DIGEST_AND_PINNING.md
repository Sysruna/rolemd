# Digests, URNs and TOCTOU pinning (`rolemd compile --emit-digest`)

**Status.** Specification plus the JSON Schema for the manifest ([`spec/v1/digest.schema.json`](../spec/v1/digest.schema.json)). The repository's `v0.2.0` release publishes the format; emitting it from the compiler is implemented by the runtime workstream.

## 1. The problem

A role bundle is consumed in two steps that can be far apart in time: someone compiles `base + industry + jurisdiction + operations` and hands the result to a runtime; minutes, days or a release later the runtime executes it, and the base role may have moved in between. The runtime believes it is executing the reviewed bundle and is actually executing something else. That is a time-of-check-to-time-of-use gap, and in a policy bundle it is the difference between "the guardrails I reviewed" and "the guardrails that exist now".

The fix is not a lock file in this repository. It is an **identity** the consumer can pin, and a **digest** it can verify before use.

## 2. What `--emit-digest` prints

One JSON object, per [`spec/v1/digest.schema.json`](../spec/v1/digest.schema.json):

```json
{
  "schema_version": "1.0",
  "urn": "urn:x-sysruna:role:global/software-developer@1.0.0",
  "sha256": "sha256:9f2c…",
  "compiler": {"name": "rolemd", "version": "0.2.0"},
  "inputs": [
    {"urn": "urn:x-sysruna:role:global/software-developer@1.0.0", "sha256": "sha256:…", "kind": "base_role", "path": "roles/global/2-professionals/2512/software-developer/ROLE.md"},
    {"urn": "urn:x-sysruna:policy:industry/L-64@1.0.0", "sha256": "sha256:…", "kind": "industry_overlay", "path": "overlays/industries/L/64/finance-fintech-insurance.overlay.md"},
    {"urn": "urn:x-sysruna:policy:jurisdiction/KR-2@1.0.0", "sha256": "sha256:…", "kind": "jurisdiction_overlay", "path": "overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md"}
  ],
  "output": {"format": "rolemd", "sha256": "sha256:…", "total_lines": 143, "frontmatter_stripped": false},
  "merge": {"risk_tier": "high", "autonomy_level": "hitl_pre_approval", "forbid_count": 7, "hitl_gate_count": 4, "disclaimers": ["kr/legal", "kr/tax"]},
  "canonicalization": "RFC8785"
}
```

Three things to read from it:

- **`urn`** — *what this bundle is*, in the shared identity form. The role identity plus the bundle version, not the schema version.
- **`output.sha256`** — *which bytes* the compiler emitted. Verify it before executing.
- **`inputs[]`** — *what it was built from*, each with its own digest. This is what lets a consumer answer "did the base change after I pinned it?" without trusting the compiler's memory.

## 3. What the digest is computed over

| Digest | Over | Why |
| --- | --- | --- |
| `output.sha256` | the exact emitted bytes: UTF-8, `\n` line endings, no BOM, trailing newline as emitted | a consumer can recompute it from the file it received |
| `inputs[].sha256` | the exact source file bytes as committed | a git checkout reproduces them; no normalisation in between |
| `merge` block | not digested | it is a summary for humans; the digest does not depend on it |

Rules that keep it reproducible:

- **No timestamps** anywhere in the object. Re-compiling unchanged inputs produces an identical manifest, so a diff in CI means a real change.
- **No absolute paths**; paths are repository-relative, POSIX separators.
- **Deterministic ordering**: `inputs[]` is ordered `base_role`, `industry_overlay`, `jurisdiction_overlay`, then operations overlays in the order given on the command line.
- **Canonical frontmatter**: the compiled frontmatter is dumped with sorted keys, so key order in the source does not change the output. (The manifest names the canonicalisation it relies on; JSON itself is emitted with sorted keys.)

## 4. Identity: two URNs, one mapping

`ROLE.md` frontmatter carries `role_id` in the v1.0 form:

```
urn:rolemd:global:2512:software-developer
```

That form is part of the published `spec/v1/role.schema.json` and is not changed by this release — 16 base roles, 15 overlays and every consumer of `role_id` depend on it. When a bundle crosses into another component (a policy engine, a registry entry, a receipt), it is identified in the shared stack form:

```
urn:rolemd:global:2512:software-developer          (inside ROLE.md, v1.0 spec)
        ↓  mapping, mechanical
urn:x-sysruna:role:global/software-developer@1.0.0 (cross-component, shared contract)
```

The mapping is deterministic and total:

| Input | Output |
| --- | --- |
| `urn:rolemd:<scope>:<isco>:<slug>` | `urn:x-sysruna:role:<scope>/<slug>@<version>` |
| `urn:rolemd:industry:<isic>` | `urn:x-sysruna:policy:industry/<isic>@<version>` |
| `urn:rolemd:jurisdiction:<iso>:<slug>` | `urn:x-sysruna:policy:jurisdiction/<iso>-<major>@<version>` |
| `urn:rolemd:operations:<slug>` | `urn:x-sysruna:policy:operations/<slug>@<version>` |

`<version>` is the artifact's own `version` field, never the schema version. A consumer that only understands the v1.0 form keeps reading `role_id`; a consumer that participates in the shared contracts uses the `x-sysruna` form and gets the same artifact.

## 5. How a consumer pins (and what it must refuse)

```text
1. receive bundle.md + manifest.json
2. recompute sha256(bundle.md); compare with output.sha256   → mismatch: refuse, do not execute
3. check inputs[].urn against the version this consumer reviewed → mismatch: refuse or re-review
4. execute
```

- **`enforcement: required`** (the default in the shared identity contract) means step 2's mismatch is a hard refusal, not a log line. A policy bundle that cannot be verified is not applied.
- **`advisory`** is for read-only, non-enforcing uses (rendering documentation, an index preview): report the mismatch and continue without authority.
- Re-verification happens **immediately before** use, not at import time. Verifying early and executing late reopens exactly the TOCTOU gap this exists to close.

## 6. What `rolemd` does and does not guarantee

- It guarantees **reproducibility**: same inputs, same compiler version, same bytes, same digest.
- It guarantees **attributability**: a digest can be traced to the input files and the compiler version that produced it.
- It does **not** guarantee **authenticity**. A digest is a checksum, not a signature: anyone can compute one for anything. A consumer that needs proof that *we* produced the bundle must pin the digest out of band (a review, a release note, a signed tag) — the same way it already pins a container image by digest rather than by tag.
- It does **not** sign. Signing is a separate contract with its own keys and rotation; the receipt envelope leaves a `signature` member free for it.
