# Open Role Specification v1.0 (`ROLE.md`)

## 1. File Format & Normative Precedence
- Every role or overlay is a UTF-8 Markdown file with YAML frontmatter delimited by exact `---` lines.
- **Normative Wins**: If prose in the Markdown body conflicts with YAML frontmatter fields (`risk_tier`, `autonomy_level`, `policies`, `regulated_profession`), the YAML frontmatter ALWAYS takes precedence.
- **SKILL.md Compatibility**: `name` MUST be 1-64 characters matching `^[a-z0-9]+(-[a-z0-9]+)*$` and match the parent directory name for `base_role` files. `description` MUST be <= 1,024 characters following the `[When] + [What] + [Constraints]` trigger pattern.

## 2. Mandatory 6 Sections (`base_role`)
1. `## 1. Role Charter & Scope`
2. `## 2. Decision Criteria & Judgment Heuristics`
3. `## 3. Authority Boundaries & Guardrails`
4. `## 4. Standard Operating Procedures (SOP)`
5. `## 5. Deliverables & Quality Contracts`
6. `## 6. Anti-Patterns & Canonical Examples`

## 3. Size & Token Budgets
- `base_role`: Target 900-1,400 tokens (hard limit: **<= 300 lines**).
- `industry_overlay` / `jurisdiction_overlay`: Target 250-600 tokens (hard limit: **<= 130 lines**).
- Compiled bundle (`base + industry + jurisdiction`): Target 1,450-2,450 tokens.

## 4. Monotonic Security Merge Rules
When merging `base_role` -> `industry_overlay` -> `jurisdiction_overlay`:
- `risk_tier`: `max(tiers)` where `low < medium < high < critical`.
- `autonomy_level`: `min(levels)` where `autonomous > hotl > hitl_pre_approval > prohibited_direct_practice`.
- `policies.forbid`: set union (`U`). Deletion is forbidden.
- `policies.hitl_gates`: set union (`U`). Deletion is forbidden.
- `disclaimers_required`: set union (`U`). Deletion is forbidden.
- `regulatory_tags`: set union (`U`).
- `policies.permit`: intersection (`∩`) if an overlay specifies `permit`, minus any item in merged `policies.forbid`.
