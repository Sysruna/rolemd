#!/usr/bin/env python3
"""Deterministic monotonic compiler for ROLE.md + industry/jurisdiction overlays."""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path
import yaml

class RoleSchemaError(ValueError):
    """Raised on invalid ROLE.md / overlay schema."""


RISK_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}
RISK_BY_VAL = {v: k for k, v in RISK_ORDER.items()}

AUTONOMY_ORDER = {
    "autonomous": 3,
    "hotl": 2,
    "hitl_pre_approval": 1,
    "prohibited_direct_practice": 0,
}
AUTONOMY_BY_VAL = {v: k for k, v in AUTONOMY_ORDER.items()}

REPO_ROOT = Path(__file__).resolve().parents[2]


def parse_md_with_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) < 3 or lines[0] != "---":
        raise ValueError(f"{path}: Missing opening '---' frontmatter delimiter")
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i] == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError(f"{path}: Missing closing '---' frontmatter delimiter")
    fm = yaml.safe_load("\n".join(lines[1:end_idx]))
    body = "\n".join(lines[end_idx + 1 :]).strip()
    return fm, body


def monotonic_merge(base_fm: dict, overlays: list[tuple[dict, str]]) -> dict:
    merged = copy.deepcopy(base_fm)
    if merged.get("risk_tier") not in RISK_ORDER:
        raise RoleSchemaError(f"Unknown risk_tier: {merged.get('risk_tier')}")
    if merged.get("autonomy_level") not in AUTONOMY_ORDER:
        raise RoleSchemaError(f"Unknown autonomy_level: {merged.get('autonomy_level')}")
    risk = RISK_ORDER[merged["risk_tier"]]
    autonomy = AUTONOMY_ORDER[merged["autonomy_level"]]

    permit = set(merged["policies"]["permit"])
    forbid = set(merged["policies"]["forbid"])
    hitl_gates = set(merged["policies"]["hitl_gates"])
    reg_tags = set(merged.get("regulatory_tags", []))
    disclaimers = set(merged.get("disclaimers_required", []))
    applied_overlays = []

    for ov_fm, _ in overlays:
        applied_overlays.append(ov_fm["overlay_id"])
        risk = max(risk, RISK_ORDER[ov_fm["risk_tier_min"]])
        autonomy = min(autonomy, AUTONOMY_ORDER[ov_fm["autonomy_level_max"]])

        ov_pol = ov_fm["policies"]
        forbid |= set(ov_pol.get("forbid_add", []))
        hitl_gates |= set(ov_pol.get("hitl_gates_add", []))
        if ov_pol.get("permit_restrict") is not None:
            permit &= set(ov_pol["permit_restrict"])

        reg_tags |= set(ov_fm.get("regulatory_tags", []))
        disclaimers |= set(ov_fm.get("disclaimers_required", []))

        tax = ov_fm.get("taxonomy", {})
        if tax.get("isic_rev5"):
            merged["taxonomy"]["isic_rev5"] = tax["isic_rev5"]
        if tax.get("jurisdiction"):
            merged["taxonomy"]["jurisdiction"] = tax["jurisdiction"]

    # Forbid always wins over permit
    permit -= forbid

    merged["risk_tier"] = RISK_BY_VAL[risk]
    merged["autonomy_level"] = AUTONOMY_BY_VAL[autonomy]
    merged["policies"]["permit"] = sorted(permit)
    merged["policies"]["forbid"] = sorted(forbid)
    merged["policies"]["hitl_gates"] = sorted(hitl_gates)
    merged["regulatory_tags"] = sorted(reg_tags)
    merged["disclaimers_required"] = sorted(disclaimers)
    if applied_overlays:
        merged["applied_overlays"] = applied_overlays
    return merged


def load_disclaimers(disclaimer_ids: list[str]) -> list[str]:
    texts = []
    for d_id in disclaimer_ids:
        p = REPO_ROOT / "disclaimers" / f"{d_id}.md"
        if not p.exists():
            raise FileNotFoundError(f"Required disclaimer template not found: {p}")
        texts.append(p.read_text(encoding="utf-8").strip())
    return texts


def compile_bundle(
    role_path: Path,
    industry_path: Path | None,
    jurisdiction_path: Path | None,
    fmt: str,
    operations_paths: list[Path] | None = None,
) -> str:
    base_fm, base_body = parse_md_with_frontmatter(role_path)
    overlays = []
    for ov_path in (industry_path, jurisdiction_path):
        if ov_path:
            overlays.append(parse_md_with_frontmatter(ov_path))
    for ov_path in operations_paths or []:
        overlays.append(parse_md_with_frontmatter(ov_path))

    merged_fm = monotonic_merge(base_fm, overlays)
    disclaimer_blocks = load_disclaimers(merged_fm["disclaimers_required"])

    if fmt == "skillmd":
        out_fm = {
            "name": merged_fm["name"],
            "description": merged_fm["description"],
            "license": merged_fm["license"],
            "metadata": {
                "role_id": merged_fm["role_id"],
                "risk_tier": merged_fm["risk_tier"],
                "autonomy_level": merged_fm["autonomy_level"],
                "isco_08": merged_fm["taxonomy"]["isco_08"],
                "isic_rev5": merged_fm["taxonomy"].get("isic_rev5"),
                "jurisdiction": merged_fm["taxonomy"]["jurisdiction"],
            },
        }
    else:
        out_fm = merged_fm

    frontmatter_yaml = yaml.safe_dump(out_fm, sort_keys=True, allow_unicode=True).strip()
    parts = [f"---\n{frontmatter_yaml}\n---"]

    if disclaimer_blocks:
        parts.append("## Mandatory Disclaimers & Guardrails (Injected)\n\n" + "\n\n".join(disclaimer_blocks))

    parts.append(base_body)

    for ov_fm, ov_body in overlays:
        parts.append(f"## Overlay: {ov_fm['name']} ({ov_fm['kind']})\n\n{ov_body}")

    return "\n\n".join(parts) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Compile ROLE.md with monotonic overlay merging.")
    ap.add_argument("--role", required=True, type=Path)
    ap.add_argument("--industry", type=Path, default=None)
    ap.add_argument("--jurisdiction", type=Path, default=None)
    ap.add_argument(
        "--operations",
        type=Path,
        action="append",
        default=None,
        help="Operations overlay (repeatable). Applied after industry and jurisdiction overlays.",
    )
    ap.add_argument("--format", choices=["rolemd", "skillmd"], default="rolemd")
    args = ap.parse_args()
    output = compile_bundle(args.role, args.industry, args.jurisdiction, args.format, args.operations)
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
