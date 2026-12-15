# Contributing to rolemd

Thank you for helping standardize global occupations and organizational roles for AI agents.

## 1. Developer Certificate of Origin (DCO)

Every commit MUST include a `Signed-off-by` line certifying that you have the right to submit the contribution under our dual license (Apache-2.0 for code/schemas, CC-BY-4.0 for Markdown content):

```bash
git commit -s -m "feat(roles): add ISCO 2512 software developer role"
```

Our native GitHub Actions DCO check verifies every commit in a pull request.

## Contribution Licensing

By submitting a pull request, you agree that your contribution is licensed under the Apache-2.0 License.

Role and overlay Markdown contributions are additionally made available under CC-BY-4.0, consistent with [LICENSE-CONTENT](LICENSE-CONTENT).

## 2. Language Policy (3-Tier Model)

- `roles/global/`: **100% English** canonical source. Do not duplicate base roles in other languages.
- `overlays/jurisdictions/{iso}/`: **Bilingual** — YAML keys and policy logic in English; statutory citations, official titles, required disclaimers, and tone/formality guidance in the local language with English summaries.
- `i18n/` (future): Human-readable translations synced to `upstream_commit`.

## 3. AI-Assisted Contributions & Human Verification

AI drafting assistance is permitted, but every contributor must disclose AI usage in the PR template and attest that a human verified all taxonomy codes, statutory references, and professional guardrails.

## 4. Sparse Checkout (For Large-Scale Work)

```bash
git clone --filter=blob:none --sparse https://github.com/wgd85/rolemd.git
cd rolemd
git sparse-checkout set spec taxonomies tools roles/global/2-professionals/2512
```

## 5. Local Validation Before Opening a PR

```bash
python3 tools/validator/validate.py
```
