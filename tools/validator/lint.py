# SPDX-License-Identifier: Apache-2.0
"""Offline token-budget & trigger-quality linter for ROLE.md / SKILL.md files.

Implements the 150-line counting rule from docs/TOKEN_BUDGET_LINTER.md plus
pruf-style offline readiness scoring (no network, no account, stdlib only).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

MAX_BODY_LINES = 150
SECRET_RE = re.compile(
    r"\b(?:sk-[A-Za-z0-9_-]{12,}|ghp_[A-Za-z0-9]{16,}|github_pat_[A-Za-z0-9_]{16,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{20,}|glpat-[A-Za-z0-9_-]{16,})\b"
)
TRIGGER_SECTION_RE = re.compile(r"(?im)^(?:triggers?|when\s+to\s+use|scope|activation)\b|^#+\s*(?:triggers?|when\s+to\s+use|발동|사용\s*시점|적용\s*범위)")
GUARDRAIL_RE = re.compile(r"(?im)^#+\s*(?:\d+[.)]\s*)?[^\n#]*\b(?:guardrails?|constraints?|boundaries|non-?goals?|forbidden|safety)\b|^#+\s*(?:\d+[.)]\s*)?[^\n#]*(?:금지|제한|보안|경계)|\b(?:must\s+not|never\s+|fail-?closed|deny\s+by\s+default)\b")


@dataclass
class LintReport:
    path: str
    artifact: str
    total_lines: int
    body_lines: int
    frontmatter_lines: int
    score: int
    passed: bool
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    triggers: list[str] = field(default_factory=list)


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def count_lines(text: str) -> int:
    norm = normalize_text(text).rstrip("\n")
    return 0 if not norm else len(norm.split("\n"))


def split_frontmatter(text: str) -> tuple[dict[str, str], str, int]:
    norm = normalize_text(text)
    if not norm.startswith("---\n"):
        return {}, norm, 0
    end = norm.find("\n---\n", 4)
    if end == -1:
        return {}, norm, 0
    fm_raw = norm[4:end]
    body = norm[end + 5:]
    fm_lines = count_lines(norm[: end + 4])
    meta: dict[str, str] = {}
    for line in fm_raw.split("\n"):
        if ":" in line and not line.lstrip().startswith("#"):
            k, v = line.split(":", 1)
            meta[k.strip().lower()] = v.strip().strip('"').strip("'")
    return meta, body, fm_lines


BODY_TRIGGER_HEADING_RE = re.compile(r"(?im)^#+\s*(?:\d+[.)]\s*)?(?:triggers?|when\s+to\s+use|발동|사용\s*시점)\b.*$")


def _extract_triggers(meta: dict[str, str], body: str = "") -> list[str]:
    raw = meta.get("triggers", "")
    if raw:
        inner = raw.strip("[] ")
        return [t.strip().strip('"').strip("'").lower() for t in inner.split(",") if t.strip()]
    # Fallback for overlay.schema.json (additionalProperties: false): extract bullet lead phrases under ## Triggers
    m = BODY_TRIGGER_HEADING_RE.search(body or "")
    if not m:
        return []
    tail = (body or "")[m.end():].splitlines()
    out: list[str] = []
    for line in tail:
        s = line.strip()
        if s.startswith("#"):
            break
        if s.startswith(("- ", "* ")):
            phrase = re.split(r"[:;(—–]|\.(?:\s|$)", s[2:].strip(), maxsplit=1)[0].strip().lower()
            if 3 <= len(phrase) <= 100:
                out.append(phrase)
    return out


def lint_text(
    text: str,
    *,
    path: str = "<inline>",
    artifact: str = "skill-md",
    max_lines: int = MAX_BODY_LINES,
    min_score: int = 80,
    strict: bool = False,
) -> LintReport:
    norm = normalize_text(text)
    total = count_lines(norm)
    meta, body, fm_lines = split_frontmatter(norm)
    effective_lines = count_lines(body) if artifact == "skill-md" else total

    warnings: list[str] = []
    errors: list[str] = []
    score = 0

    if meta and (meta.get("name") or meta.get("id") or meta.get("role_id")):
        score += 20
    else:
        warnings.append("Missing frontmatter identifier (name / id / role_id)")

    desc = meta.get("description") or meta.get("summary") or ""
    if 15 <= len(desc) <= 240:
        score += 20
    elif desc:
        score += 10
        warnings.append(f"Description length {len(desc)} outside concise 15..240 char window")
    else:
        warnings.append("Missing description/summary in frontmatter")

    triggers = _extract_triggers(meta, body)
    if triggers or TRIGGER_SECTION_RE.search(norm):
        score += 20
    else:
        warnings.append("Missing triggers / when-to-use guidance")

    if GUARDRAIL_RE.search(body):
        score += 20
    else:
        warnings.append("Missing guardrails / constraints / non-goals section")

    if effective_lines <= max_lines:
        score += 10
    else:
        msg = f"Line budget exceeded: {effective_lines} > {max_lines} ({artifact})"
        if strict:
            errors.append(msg)
        else:
            warnings.append(msg)

    if SECRET_RE.search(norm):
        errors.append("Potential plaintext secret/token pattern detected")
    else:
        score += 10

    if score < min_score:
        msg = f"Quality score {score} below min-score {min_score}"
        if strict:
            errors.append(msg)
        else:
            warnings.append(msg)

    passed = not errors and (score >= min_score if strict else True)
    return LintReport(
        path=path,
        artifact=artifact,
        total_lines=total,
        body_lines=effective_lines,
        frontmatter_lines=fm_lines,
        score=score,
        passed=passed,
        warnings=warnings,
        errors=errors,
        triggers=triggers,
    )


def find_trigger_overlaps(reports: Iterable[LintReport]) -> dict[str, list[str]]:
    seen: dict[str, list[str]] = {}
    for rep in reports:
        for trig in set(rep.triggers):
            seen.setdefault(trig, []).append(rep.path)
    return {k: v for k, v in seen.items() if len(v) > 1}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Offline ROLE.md / SKILL.md token-budget & quality linter")
    ap.add_argument("paths", nargs="+", help="Files or directories to lint")
    ap.add_argument("--artifact", choices=("rolemd", "agents-md", "skill-md"), default="skill-md")
    ap.add_argument("--max-lines", type=int, default=MAX_BODY_LINES)
    ap.add_argument("--min-score", type=int, default=80)
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    files: list[Path] = []
    for raw in args.paths:
        p = Path(raw)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.md")))
        elif p.is_file():
            files.append(p)

    reports = [
        lint_text(
            fp.read_text(encoding="utf-8"),
            path=str(fp),
            artifact=args.artifact,
            max_lines=args.max_lines,
            min_score=args.min_score,
            strict=args.strict,
        )
        for fp in files
    ]
    overlaps = find_trigger_overlaps(reports)

    if args.json:
        print(json.dumps({
            "reports": [r.__dict__ for r in reports],
            "triggerOverlaps": overlaps,
            "ok": all(r.passed for r in reports),
        }, ensure_ascii=False, indent=2))
    else:
        for r in reports:
            status = "PASS" if r.passed else "FAIL"
            print(f"[{status}] {r.path} score={r.score}/100 lines={r.body_lines}/{args.max_lines} (fm={r.frontmatter_lines})")
            for e in r.errors:
                print(f"  ERROR: {e}")
            for w in r.warnings:
                print(f"  WARN:  {w}")
        if overlaps:
            print(f"TRIGGER_OVERLAPS: {len(overlaps)}")
            for trig, paths in list(overlaps.items())[:10]:
                print(f"  - '{trig}': {', '.join(paths)}")
    return 0 if all(r.passed for r in reports) else 1


if __name__ == "__main__":
    raise SystemExit(main())
