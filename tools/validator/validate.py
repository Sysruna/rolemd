#!/usr/bin/env python3
"""Day 1-15 Gate 1 (Hygiene) & Gate 2 (Schema + Taxonomy + Monotonic Merge) Validator."""
import json
import re
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools" / "compiler"))
from compile_role import parse_md_with_frontmatter, monotonic_merge, RISK_ORDER, AUTONOMY_ORDER

REQUIRED_SECTIONS = [
    "## 1. Role Charter & Scope",
    "## 2. Decision Criteria & Judgment Heuristics",
    "## 3. Authority Boundaries & Guardrails",
    "## 4. Standard Operating Procedures (SOP)",
    "## 5. Deliverables & Quality Contracts",
    "## 6. Anti-Patterns & Canonical Examples",
]

BIDI_CHARS = set(range(0x202A, 0x202F)) | set(range(0x2066, 0x206A)) | {0x200E, 0x200F, 0x061C}
ZERO_WIDTH_CHARS = {0x200B, 0x200C, 0x200D, 0xFEFF}
EXT_IMG_RE = re.compile(r"!\[[^\]]*\]\(\s*https?://", re.IGNORECASE)


def check_hygiene(path: Path, max_lines: int) -> list[str]:
    errs = []
    raw = path.read_text(encoding="utf-8")
    lines = raw.splitlines()
    if len(lines) > max_lines:
        errs.append(f"{path.relative_to(REPO_ROOT)}: exceeds line limit ({len(lines)} > {max_lines})")

    for idx, ch in enumerate(raw):
        cp = ord(ch)
        if 0xE0000 <= cp <= 0xE007F:
            errs.append(f"{path.relative_to(REPO_ROOT)}: forbidden Unicode Tag char U+{cp:04X} at offset {idx}")
        if cp in BIDI_CHARS:
            errs.append(f"{path.relative_to(REPO_ROOT)}: forbidden BiDi control char U+{cp:04X} at offset {idx}")
        if cp in ZERO_WIDTH_CHARS:
            errs.append(f"{path.relative_to(REPO_ROOT)}: forbidden zero-width char U+{cp:04X} at offset {idx}")

    if "<!--" in raw:
        errs.append(f"{path.relative_to(REPO_ROOT)}: forbidden HTML comment ('<!--') detected")
    if EXT_IMG_RE.search(raw):
        errs.append(f"{path.relative_to(REPO_ROOT)}: forbidden external Markdown image URL detected")
    return errs


def main() -> int:
    errors: list[str] = []

    role_schema = json.loads((REPO_ROOT / "spec/v1/role.schema.json").read_text(encoding="utf-8"))
    overlay_schema = json.loads((REPO_ROOT / "spec/v1/overlay.schema.json").read_text(encoding="utf-8"))
    isco_data = json.loads((REPO_ROOT / "taxonomies/isco-08.json").read_text(encoding="utf-8"))
    isic_data = json.loads((REPO_ROOT / "taxonomies/isic-rev5.json").read_text(encoding="utf-8"))

    role_validator = Draft202012Validator(role_schema)
    overlay_validator = Draft202012Validator(overlay_schema)

    role_files = sorted((REPO_ROOT / "roles/global").rglob("ROLE.md"))
    overlay_files = sorted((REPO_ROOT / "overlays").rglob("*.overlay.md"))

    if not role_files:
        errors.append("No ROLE.md files found under roles/global/")

    parsed_roles = []
    for rf in role_files:
        errors.extend(check_hygiene(rf, max_lines=300))
        try:
            fm, body = parse_md_with_frontmatter(rf)
        except Exception as e:
            errors.append(str(e))
            continue

        for err in role_validator.iter_errors(fm):
            errors.append(f"{rf.relative_to(REPO_ROOT)}: schema error: {err.message}")

        # Parent directory name must match SKILL.md `name`
        if fm.get("name") != rf.parent.name:
            errors.append(f"{rf.relative_to(REPO_ROOT)}: name '{fm.get('name')}' != parent dir '{rf.parent.name}'")

        # ISCO-08 verification
        code = fm.get("taxonomy", {}).get("isco_08")
        if code not in isco_data["unit_groups"]:
            errors.append(f"{rf.relative_to(REPO_ROOT)}: unknown ISCO-08 code '{code}'")

        # 6 mandatory sections (anchored line heading outside code blocks)
        body_no_code = re.sub(r"```[\s\S]*?```", "", body)
        for sec in REQUIRED_SECTIONS:
            if not re.search(rf"^{re.escape(sec)}\s*$", body_no_code, re.MULTILINE):
                errors.append(f"{rf.relative_to(REPO_ROOT)}: missing mandatory section '{sec}'")

        # Disclaimers must exist
        for d_id in fm.get("disclaimers_required", []):
            if not (REPO_ROOT / "disclaimers" / f"{d_id}.md").exists():
                errors.append(f"{rf.relative_to(REPO_ROOT)}: missing disclaimer file disclaimers/{d_id}.md")

        parsed_roles.append((rf, fm, body))

    parsed_overlays = []
    for of in overlay_files:
        errors.extend(check_hygiene(of, max_lines=130))
        try:
            fm, body = parse_md_with_frontmatter(of)
        except Exception as e:
            errors.append(str(e))
            continue

        for err in overlay_validator.iter_errors(fm):
            errors.append(f"{of.relative_to(REPO_ROOT)}: schema error: {err.message}")

        rel = of.relative_to(REPO_ROOT)
        if fm.get("kind") == "industry_overlay":
            sec = fm.get("taxonomy", {}).get("isic_rev5")
            if sec not in isic_data["sections"]:
                errors.append(f"{of.relative_to(REPO_ROOT)}: unknown ISIC Rev. 5 section '{sec}'")

        # Path rule for overlay families: the directory must match the declared kind.
        kind = fm.get("kind")
        expected_dir = {
            "industry_overlay": "overlays/industries",
            "jurisdiction_overlay": "overlays/jurisdictions",
            "operations_overlay": "overlays/operations",
        }.get(kind)
        if expected_dir and not str(rel).startswith(expected_dir + "/"):
            errors.append(f"{rel}: kind '{kind}' must live under {expected_dir}/")

        # Operations overlays are organisation-neutral: no industry or jurisdiction scoping.
        if kind == "operations_overlay":
            tax = fm.get("taxonomy") or {}
            if tax.get("isic_rev5") or tax.get("jurisdiction"):
                errors.append(f"{rel}: operations_overlay must not set taxonomy.isic_rev5 or taxonomy.jurisdiction")
            if not str(fm.get("overlay_id", "")).startswith("urn:rolemd:operations:"):
                errors.append(f"{rel}: operations_overlay_id must start with 'urn:rolemd:operations:'")

        for d_id in fm.get("disclaimers_required", []):
            if not (REPO_ROOT / "disclaimers" / f"{d_id}.md").exists():
                errors.append(f"{of.relative_to(REPO_ROOT)}: missing disclaimer file disclaimers/{d_id}.md")

        parsed_overlays.append((of, fm, body))

    # Monotonic merge invariant checks across all role x overlay pairs
    for rf, rfm, _ in parsed_roles:
        for of, ofm, obody in parsed_overlays:
            merged = monotonic_merge(rfm, [(ofm, obody)])
            if RISK_ORDER[merged["risk_tier"]] < RISK_ORDER[rfm["risk_tier"]]:
                errors.append(f"Monotonic violation (risk downgrade): {rf.name} + {of.name}")
            if AUTONOMY_ORDER[merged["autonomy_level"]] > AUTONOMY_ORDER[rfm["autonomy_level"]]:
                errors.append(f"Monotonic violation (autonomy escalation): {rf.name} + {of.name}")
            if not set(rfm["policies"]["forbid"]).issubset(set(merged["policies"]["forbid"])):
                errors.append(f"Monotonic violation (forbid dropped): {rf.name} + {of.name}")
            if set(merged["policies"]["permit"]) & set(merged["policies"]["forbid"]):
                errors.append(f"Policy conflict (permit intersects forbid): {rf.name} + {of.name}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):")
        for e in errors:
            print("  -", e)
        return 1

    print(
        f"VALIDATION PASSED: {len(parsed_roles)} base roles, "
        f"{len(parsed_overlays)} overlays, "
        f"{len(parsed_roles) * len(parsed_overlays)} monotonic merge combinations verified."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
