# rolemd Governance

## Maintainer Roles

1. **Core Spec Maintainers**: Own `spec/`, `tools/`, and `.github/workflows/`. Require 2 maintainer approvals for breaking schema or CI changes (once the team grows beyond the founding maintainer).
2. **Domain SIG Reviewers**: Own ISCO-08 major groups under `roles/global/` and ISIC Rev. 5 sections under `overlays/industries/`.
3. **Jurisdiction & Licensed Reviewers**: Required for `risk_tier: critical` or `regulated_profession.is_regulated: true` specifications (legal, tax/accounting, clinical/healthcare).

## Versioning

- The `ROLE.md` specification follows Semantic Versioning (`spec/v1/`).
- Additive schema fields bump minor versions; breaking changes require a new major directory (`spec/v2/`).
