# SPDX-License-Identifier: Apache-2.0
"""Weekly role/overlay taxonomy balance, lint score & trigger-overlap report."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint import find_trigger_overlaps, lint_text  # noqa: E402


def analyze_repo(root: Path, *, min_score: int = 80) -> dict[str, Any]:
    isco_groups: Counter[str] = Counter()
    overlay_groups: Counter[str] = Counter()
    disclaimer_regions: Counter[str] = Counter()
    low_score: list[dict[str, Any]] = []
    over_budget: list[str] = []
    lint_reports = []

    roles_dir = root / "roles"
    if roles_dir.is_dir():
        for fp in sorted(roles_dir.rglob("ROLE.md")):
            rel = fp.relative_to(roles_dir)
            parts = rel.parts
            grp = parts[1] if len(parts) > 1 else "other"
            isco_groups[grp] += 1
            rep = lint_text(fp.read_text(encoding="utf-8"), path=str(fp.relative_to(root)), artifact="rolemd", min_score=min_score)
            lint_reports.append(rep)
            if rep.score < min_score:
                low_score.append({"path": rep.path, "score": rep.score, "warnings": rep.warnings})
            if rep.body_lines > 150:
                over_budget.append(rep.path)

    overlays_dir = root / "overlays"
    if overlays_dir.is_dir():
        for fp in sorted(overlays_dir.rglob("*.md")):
            rel = fp.relative_to(overlays_dir)
            overlay_groups[rel.parts[0] if rel.parts else "other"] += 1
            rep = lint_text(fp.read_text(encoding="utf-8"), path=str(fp.relative_to(root)), artifact="skill-md", min_score=min_score)
            lint_reports.append(rep)
            if rep.score < min_score:
                low_score.append({"path": rep.path, "score": rep.score, "warnings": rep.warnings})

    disc_dir = root / "disclaimers"
    if disc_dir.is_dir():
        for fp in sorted(disc_dir.rglob("*.md")):
            rel = fp.relative_to(disc_dir)
            disclaimer_regions[rel.parts[0] if rel.parts else "other"] += 1

    overlaps = find_trigger_overlaps(lint_reports)
    thin_isco = sorted(k for k, v in isco_groups.items() if v < 3)
    return {
        "totalRoles": sum(isco_groups.values()),
        "iscoGroups": dict(sorted(isco_groups.items())),
        "thinIscoGroups": thin_isco,
        "totalOverlays": sum(overlay_groups.values()),
        "overlayGroups": dict(sorted(overlay_groups.items())),
        "totalDisclaimers": sum(disclaimer_regions.values()),
        "disclaimerRegions": dict(sorted(disclaimer_regions.items())),
        "lowScoreCount": len(low_score),
        "lowScoreSample": sorted(low_score, key=lambda x: x["score"])[:15],
        "overBudget": over_budget,
        "triggerOverlaps": overlaps,
    }


def render_markdown(rep: dict[str, Any]) -> str:
    lines = [
        "## Weekly `rolemd` Classification, Lint & Balance Report",
        "",
        f"- **Roles**: `{rep['totalRoles']}` | **Overlays**: `{rep['totalOverlays']}` | **Disclaimers**: `{rep['totalDisclaimers']}`",
        f"- **Below min-score (80)**: `{rep['lowScoreCount']}` | **Over 150-line budget**: `{len(rep['overBudget'])}` | **Trigger overlaps**: `{len(rep['triggerOverlaps'])}`",
        "",
        "### ISCO-08 Major Group Coverage",
        "| Group | Count | Status |",
        "| :--- | :---: | :--- |",
    ]
    for grp, cnt in rep["iscoGroups"].items():
        st = "⚠️ Thin (expand)" if grp in rep["thinIscoGroups"] else "OK"
        lines.append(f"| `{grp}` | {cnt} | {st} |")

    lines.extend(["", "### Overlays & Disclaimers"])
    lines.append(f"- Overlays: `{rep['overlayGroups']}`")
    lines.append(f"- Disclaimers: `{rep['disclaimerRegions']}`")

    if rep["lowScoreSample"]:
        lines.extend(["", "### Improvement Queue (Lowest Lint Scores)"])
        for item in rep["lowScoreSample"][:10]:
            lines.append(f"- `{item['path']}` — **{item['score']}/100** ({'; '.join(item['warnings'][:2])})")

    if rep["triggerOverlaps"]:
        lines.extend(["", "### Trigger Overlaps (Review for Merge/Disambiguation)"])
        for trig, paths in list(rep["triggerOverlaps"].items())[:10]:
            lines.append(f"- `{trig}`: {', '.join(f'`{p}`' for p in paths)}")

    lines.extend([
        "",
        "_Automated read-only report (`tools/validator/triage.py`). Merges/edits require PR review, DCO `-s`, CI green, and maintainer approval._",
    ])
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate weekly rolemd classification & lint report")
    ap.add_argument("--root", default=".")
    ap.add_argument("--min-score", type=int, default=80)
    ap.add_argument("--out-md", default="")
    ap.add_argument("--out-json", default="")
    args = ap.parse_args(argv)

    rep = analyze_repo(Path(args.root), min_score=args.min_score)
    md = render_markdown(rep)
    if args.out_md:
        Path(args.out_md).write_text(md + "\n", encoding="utf-8")
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(rep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
