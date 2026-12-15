# Stale overlay keys must fail validation

**Status.** Specification for the overlay reference check in `rolemd validate` / `rolemd lint` (exit code `14`). The repository's `v0.2.0` release ships this document and the merge rules it refers to; the automated check is implemented by the runtime workstream. Until then the same rule is a review duty: a pull request that renames a role slug, removes a permitted action or retires a disclaimer must update every overlay that referred to it, in the same pull request.

## 1. The failure this prevents

An overlay is a **delta** on a base role: it raises the risk tier, tightens autonomy, adds prohibitions and gates, restricts permitted actions, and requires disclaimers. Its members name things that live in the base role. When the base is edited — an action renamed, a disclaimer retired, a role directory slug changed — the overlay's name points at nothing.

Nothing fails at parse time. The overlay still merges, the compiled bundle still looks plausible, and the result is a policy that reads as if it restricts something the base no longer defines. Depending on the merge direction the effect is either **over-permission** (a restriction that no longer matches anything, so the action stays allowed) or a fail-closed runtime refusal that no one can trace. In a policy corpus that is a silent security regression, discovered at the worst possible time.

We call this the **`gastown` pattern** — a rule pack that keeps referring to a demolished rule. It is not hypothetical: it is what happens the first time a base role is cleaned up.

## 2. What counts as a reference

Not every overlay member is a reference. Additive members (`forbid_add`, `hitl_gates_add`, `regulatory_tags`) declare *new* rules, so they cannot dangle. These four do refer, and each has an exact resolution target:

| Overlay member | Must resolve to | Failure if it does not |
| --- | --- | --- |
| `policies.permit_restrict[]` | an entry of the base role's `policies.permit` | the restriction is ignored by the intersection, so the action stays permitted — **error** |
| `disclaimers_required[]` | a file `disclaimers/<jurisdiction>/<id>.md` | the compiled bundle promises a disclaimer it cannot inject — **error** |
| `applies_to.role_slugs[]` | a directory `roles/global/*/<isco>/<slug>/ROLE.md` | the overlay silently stops applying to a renamed role — **error** |
| `applies_to.isco_majors[]` | at least one role in the corpus with that ISCO major | the overlay silently stops applying to a whole ISCO family — **error** |

An empty `applies_to` list is not a reference and is accepted; it means "no restriction at this level", which is what several jurisdiction overlays legitimately do (they set `isco_majors: ['1','2','3']` and leave `role_slugs: []`).

**Convention (review, not validation):** an additive key should carry the overlay's own namespace — `violate_kr_attorney_act_art109`, `ops_shared_desktop_contention` — so a reader can tell a base rule from an overlay rule at a glance and a future automated check can attribute it. The seed corpus already follows this in practice; the rule is written down here so the next 20 overlays do too.

## 3. Error format

One block per stale reference, on stderr, with the paths a contributor needs to fix it without reading the validator:

```
STALE_OVERLAY_KEY overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md:41
  policies.permit_restrict -> "financial_advice"
  not found in roles/global/2-professionals/2411/tax-accounting-support/ROLE.md permit set
  base permit set: [code_review, test_execution, dependency_upgrade, portfolio_analysis]
  nearest base key: "portfolio_analysis"
  hint: the base retired "financial_advice" in this release; drop the restriction or retarget it
```

```
STALE_OVERLAY_KEY overlays/industries/L/64/finance-fintech-insurance.overlay.md:14
  applies_to.role_slugs -> "finance-ops-analyst"
  no such role directory under roles/global/
  candidates: roles/global/2-professionals/2411/tax-accounting-support
  hint: a role slug is part of the public path; renaming one is a corpus-wide edit
```

Exit code `14`. The message names the overlay, the line, the member, the base, the current value set and the nearest existing key, because *renamed* is the common case and "not found" alone sends the contributor hunting.

## 4. Why it is an error, not a warning

- On a corpus of 16 roles × 15 overlays a warning is invisible after the hundredth run, and a stale reference is precisely the defect no one notices.
- Silently dropping the reference is worse than failing: the overlay would look applied while its restriction has vanished, and the merge's *"a composition can never weaken safety"* promise would be false in the only direction that matters.
- Failing closed is consistent with the rest of the stack: a policy that cannot be verified is not applied.

## 5. Migration procedure

Renaming anything a reference can point at is allowed; leaving overlays behind is not.

1. Make the rename in the base role (or move the disclaimer file, or rename the role directory).
2. Run `rolemd validate`; the check prints every overlay that still points at the old name.
3. Update those overlays in the **same pull request**. A role slug rename is a corpus-wide edit by nature — it appears in `applies_to`, in README paths, and in every consumer that pinned a `urn:rolemd:global:…` path, so it is batched with all of them.
4. If a restriction genuinely no longer applies, **delete the reference deliberately**. The diff is then the record that someone decided it, with a reviewer attached.

There is no waiver flag. An "allow missing key" option would be used once, on a Friday, and then live forever.

## 6. Scope of a validation run

- Per composition (`rolemd compile` / `rolemd lint`): the four checks are evaluated against the base role of that composition.
- Corpus-wide (`rolemd validate`): `applies_to` is resolved against the whole `roles/` tree and `disclaimers_required` against the whole `disclaimers/` tree, while `permit_restrict` is evaluated per candidate base — an overlay that restricts `financial_advice` must resolve for **every** base it declares in `applies_to`, not just for one of them.
