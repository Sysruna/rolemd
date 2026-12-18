# rolemd Governance

## Maintainer Roles

1. **Core Spec Maintainers**: Own `spec/`, `schemas/`, `tools/`, `docs/` and `.github/workflows/`. Require 2 maintainer approvals for breaking schema or CI changes (once the team grows beyond the founding maintainer).
2. **Domain SIG Reviewers**: Own ISCO-08 major groups under `roles/global/` and ISIC Rev. 5 sections under `overlays/industries/`.
   Operations overlays (`overlays/operations/`) are owned by the Core Spec Maintainers, because they describe agent runtime behaviour rather than an industry or a jurisdiction.
3. **Jurisdiction & Licensed Reviewers**: Required for `risk_tier: critical` or `regulated_profession.is_regulated: true` specifications (legal, tax/accounting, clinical/healthcare).

## Versioning

- The `ROLE.md` specification follows Semantic Versioning (`spec/v1/`).
- Additive schema fields bump minor versions; breaking changes require a new major directory (`spec/v2/`).
- Overlay families are additive: `kind` gained `operations_overlay` in v0.2 without changing existing `industry_overlay` / `jurisdiction_overlay` semantics, so all v0.1 artifacts remain valid.

## Licence map (dual licence, REUSE/SPDX)

| Path | Licence | SPDX |
| --- | --- | --- |
| `roles/**`, `overlays/**`, `taxonomies/**`, `disclaimers/**` | CC BY 4.0 | `CC-BY-4.0` |
| `tools/**`, `spec/**`, `schemas/**`, `.github/**` | Apache License 2.0 | `Apache-2.0` |
| `docs/**`, root Markdown (`README.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `SECURITY.md`, `DISPUTES.md`, `NOTICE`, `CHANGELOG.md`) | CC BY 4.0 | `CC-BY-4.0` |

- Licence texts are in [`LICENSES/`](LICENSES/) under their SPDX file names; the per-path mapping for files without a per-file header is [`.reuse/dep5`](.reuse/dep5) (REUSE specification); [`NOTICE`](NOTICE) restates the map and carries the upstream taxonomy attributions.
- Why two licences: the Markdown is the product and must be quotable and translatable with attribution (`CC-BY-4.0`), while the schemas and tooling need an explicit patent grant and a warranty disclaimer (`Apache-2.0`).
- A licence change is a MAJOR governance event, moves content and code separately, and never restricts an already published tag retroactively.

## Contribution agreement (DCO 1.1)

- Every commit carries `Signed-off-by: Name <email>` produced by `git commit -s`; Gate 3 of CI verifies every commit in a pull request and the head commit of a push to `main`.
- There is no CLA. The DCO is the whole agreement, and a commit whose author and signer differ is refused.
- AI-assisted drafting is allowed with disclosure in the pull request; a human attests that every taxonomy code, statutory reference and guardrail was verified.

## Change control on the corpus

- A role directory path and an ISCO/ISIC code are part of the public identity. Renaming either is a corpus-wide edit: paths, `applies_to`, README indexes and every consumer that pinned a raw URL move in **one** release.
- An overlay that references something the base no longer defines is a validation failure (exit code `14`), not a warning. There is no waiver flag; see [`docs/STALE_OVERLAY_VALIDATION.md`](docs/STALE_OVERLAY_VALIDATION.md).
- A compiled or exported artifact over the 150-line ceiling is a warning in a pull request and a failure at release (`--strict`); the ceiling protects the guardrail lines that a truncated context would drop. See [`docs/TOKEN_BUDGET_LINTER.md`](docs/TOKEN_BUDGET_LINTER.md).
- Deprecation, never deletion: a retired role or overlay keeps its path with a dated note, so a pinned URN keeps resolving to what it named.

## Supply chain and release

- **No long-lived publish token.** A future PyPI publication uses OIDC trusted publishing with a short-lived workload identity; no stored `PYPI_TOKEN` is created.
- **Manual release gate.** A release is a reviewed commit on `main`, a green CI run (hygiene/schema/merge, compiler smoke test, native DCO), then a human-created **annotated** tag plus a GitHub Release carrying the release notes. A published tag is never moved or force-pushed; a mistake is corrected by a new patch tag.
- **Workflow permissions** are read-only by default (`permissions: contents: read`).
- **Consumption rule for runtimes.** A production runtime consumes only tagged, immutable releases — never an unpinned fetch of `main` — and pins the bundle it executes with `urn` + `sha256` ([`docs/DIGEST_AND_PINNING.md`](docs/DIGEST_AND_PINNING.md)).

## Index alignment (topics and raw URLs)

Three indexes describe this project and must agree:

1. **GitHub topics** — `role-definition`, `ai-agents`, `agent-governance`, `agents-md`, `skill-md`, `isco-08`, `isic`, `json-schema`, `markdown`, `open-source`, `permissions`.
2. **README** — the same capabilities in the same order, each machine-readable artifact linked at a **pinned raw URL** (`https://raw.githubusercontent.com/Sysruna/rolemd/v0.2.2/...`).
3. **Machine index** — `spec/v1/*.schema.json` for the artifact shape, `schemas/contracts/` for the cross-project contracts.

## Shared contracts with the sibling projects

- `schemas/contracts/` publishes five lightweight contracts (identifier, schema-pin, AuthZEN decision, problem, receipt), byte-identical to `agentapis`, `vestmd`, `syncdok`, `fromfive` and the personal-agent runtime, pinned by sha256 in `schemas/contracts/contracts.lock.json` and verified by `.github/workflows/contracts.yml`.
- A contract change is a new file version plus a new digest, announced across the sibling repositories in one release window. An in-place edit under a published digest breaks every consumer that pinned it.
- No shared runtime dependency is introduced: contracts are documents and JSON Schemas, not an SDK.

## Errata and disputes

- **Errata.** A factual error in a role — a wrong ISCO mapping, a statutory citation that no longer exists, a guardrail that over- or under-restricts — is corrected in a pull request that cites the primary source (the ILO/UNSD classification, the statute, the licensing body's page). The correction carries the date and keeps the role path.
- **Dispute window.** Anyone may contest a role or overlay, including a professional body that believes a title guardrail is wrong. Acknowledgement within 24 hours, first review within 72 hours, resolution within 7 days unless the review needs the body's own documentation. While a contested guardrail is examined, the `compliance_review.status` is set to `draft` and `review_due_at` is brought forward rather than leaving a confident `licensed_verified` in place.
- **Outcomes.** Corrected, tightened, marked `draft` pending review, or kept with the rebuttal recorded — by evidence, never by who asked.
- **Not legal advice.** Every role is a dated human-reviewed specification published `as-is`; `disclaimers/` carries the statutory notices a runtime must inject, and a compiled bundle that drops one is a bug, not a configuration.

## Conduct and scope

- Reviews discuss the artifact, not the person. A disagreement about a statute is settled by the statute.
- No submission may instruct an agent to bypass a licence requirement, impersonate a licensed professional, or evade a statutory guardrail; `regulated_profession.title_guardrail` exists precisely to forbid that.
