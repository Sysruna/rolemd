# Contributing to rolemd

Thank you for helping standardize global occupations and organizational roles for AI agents.

## 1. Developer Certificate of Origin (DCO)

Every commit MUST include a `Signed-off-by` line certifying that you have the right to submit the contribution under our dual license (Apache-2.0 for code/schemas, CC-BY-4.0 for Markdown content):

```bash
git commit -s -m "feat(roles): add ISCO 2512 software developer role"
```

Our native GitHub Actions DCO check (Gate 3) verifies every commit in a pull request.

## Contribution Licensing

By submitting a pull request, you agree that your contribution is licensed under the Apache-2.0 License.

Role and overlay Markdown contributions are additionally made available under CC-BY-4.0, consistent with [LICENSE-CONTENT](LICENSE-CONTENT).

The per-path mapping lives in [`.reuse/dep5`](.reuse/dep5) (REUSE specification); licence texts are in [`LICENSES/`](LICENSES/). A new source file starts with `SPDX-License-Identifier: Apache-2.0`; a new role, overlay, taxonomy file or disclaimer needs no header because `dep5` covers it.

## 2. Language Policy (3-Tier Model)

- `roles/global/`: **100% English** canonical source. Do not duplicate base roles in other languages.
- `overlays/jurisdictions/{iso}/`: **Bilingual** — YAML keys and policy logic in English; statutory citations, official titles, required disclaimers, and tone/formality guidance in the local language with English summaries.
- `i18n/` (future): Human-readable translations synced to `upstream_commit`.

## 3. AI-Assisted Contributions & Human Verification

AI drafting assistance is permitted, but every contributor must disclose AI usage in the PR template and attest that a human verified all taxonomy codes, statutory references, and professional guardrails.

## 4. Sparse Checkout (For Large-Scale Work)

```bash
git clone --filter=blob:none --sparse https://github.com/Sysruna/rolemd.git
cd rolemd
git sparse-checkout set spec taxonomies tools roles/global/2-professionals/2512
```

## 5. Local Validation Before Opening a PR

```bash
python3 tools/validator/validate.py
```

A change to a base role must also compile, because a role that cannot be composed is not usable:

```bash
python3 tools/compiler/compile_role.py \
  --role roles/global/<major>-<layer>/<isco>/<slug>/ROLE.md \
  --format rolemd > /dev/null
```

## 6. Overlay edits: never leave a dangling reference

An overlay is a delta; its `policies.permit_restrict[]`, `disclaimers_required[]` and `applies_to.*` entries name things that exist elsewhere in the corpus.

- If your change renames a permitted action, retires a disclaimer file, or renames a role directory, **update every overlay that refers to it in the same pull request**. The reviewer will otherwise see a stale reference, and the `v0.2` check will fail it with exit code `14`.
- Additive rule keys (`forbid_add`, `hitl_gates_add`) should carry the overlay's own namespace — `violate_kr_attorney_act_art109`, `ops_shared_desktop_contention` — so a reader can tell a base rule from an overlay rule at a glance.
- The full rule, with the error format and the migration procedure, is in [`docs/STALE_OVERLAY_VALIDATION.md`](docs/STALE_OVERLAY_VALIDATION.md).

## 7. Size and the 150-line output budget

Source limits stay as they are (`base_role` ≤ 300 lines, overlay ≤ 130 lines), and the compiled or exported artifact has a **150-line ceiling**: a warning in a pull request, a failure at release with `--strict`.

When a composition is over, do not trim the guardrails. In order: move jurisdiction-specific prose into the jurisdiction overlay, cut anti-pattern examples that have never occurred, compress the SOP into one imperative per line, and drop a redundant operations overlay. Never delete an injected disclaimer, shorten a `forbid` entry, or move a `hitl_gate` out of the frontmatter to save lines — those are the lines the ceiling exists to protect. See [`docs/TOKEN_BUDGET_LINTER.md`](docs/TOKEN_BUDGET_LINTER.md).

## 8. Statutory and taxonomy facts

- Cite the primary source: the ILO ISCO-08 structure, the UNSD ISIC Rev. 5 tables, the statute's own article, or the licensing body's official page. A secondary summary is acceptable in a description, never as the support for a `statute_refs` entry.
- Update `compliance_review.last_reviewed` and `review_due_at` when you re-read a source; do not set `status: licensed_verified` without a licensed reviewer (see [GOVERNANCE.md](GOVERNANCE.md)).
- `regulated_profession.title_guardrail` is the line between assisting a professional and impersonating one. If your change touches it, say so in the pull request in one sentence.

## 9. Shared contracts

`schemas/contracts/` is shared with the sibling projects and pinned by digest in `schemas/contracts/contracts.lock.json`.

- Never edit a contract in place: add a new file version and a new `$id`, update the lock, and state which sibling repositories change in the same window.
- `.github/workflows/contracts.yml` fails when a contract file changes without the lock being updated. That failure is the point, not an obstacle.
- A change that removes a member, narrows an enum or changes a pattern is a MAJOR change and needs a migration note in the release.
