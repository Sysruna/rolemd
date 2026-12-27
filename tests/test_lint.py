# SPDX-License-Identifier: Apache-2.0
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "validator"))
from lint import count_lines, find_trigger_overlaps, lint_text  # noqa: E402


GOOD_SKILL = """---
name: safe-ssh-ops
description: Deterministic SSH operational guide with fail-closed security boundaries.
triggers: [ssh, scp, remote host]
---

# Safe SSH Operations

## When to use
Use when inspecting or running approved remote SSH commands.

## Guardrails
- Must not print private keys or passwords.
- Fail-closed on unapproved hosts.
"""


class TestRolemdLint(unittest.TestCase):
    def test_count_lines_normalizes_crlf_and_trailing_newline(self):
        self.assertEqual(count_lines("a\r\nb\r\n"), 2)
        self.assertEqual(count_lines(""), 0)

    def test_good_skill_scores_100(self):
        r = lint_text(GOOD_SKILL, path="good.md", artifact="skill-md", strict=True)
        self.assertTrue(r.passed)
        self.assertEqual(r.score, 100)
        self.assertEqual(r.errors, [])

    def test_over_budget_fails_in_strict_mode(self):
        big = GOOD_SKILL + ("\nline" * 160)
        r = lint_text(big, path="big.md", artifact="skill-md", strict=True)
        self.assertFalse(r.passed)
        self.assertTrue(any("Line budget exceeded" in e for e in r.errors))

    def test_secret_pattern_always_fails(self):
        tok = "sk-" + "A" * 24
        r = lint_text(GOOD_SKILL + f"\nKEY={tok}\n", path="leak.md", strict=False)
        self.assertFalse(r.passed)
        self.assertTrue(any("secret" in e.lower() for e in r.errors))

    def test_trigger_overlap_detection(self):
        r1 = lint_text(GOOD_SKILL, path="a.md")
        r2 = lint_text(GOOD_SKILL, path="b.md")
        ov = find_trigger_overlaps([r1, r2])
        self.assertIn("ssh", ov)
        self.assertEqual(sorted(ov["ssh"]), ["a.md", "b.md"])


    def test_numbered_and_prefixed_guardrail_headings_match(self):
        for heading in ("## 1. Statutory & Regulatory Guardrails", "## Domain Guardrails & Delta Rules", "## 3. Authority Boundaries & Guardrails"):
            doc = f"""---
name: sample-overlay
description: Overlay verifying numbered and prefixed guardrail headings.
triggers: [compliance]
---

# Sample Overlay

{heading}
- Follow documented policy.
"""
            r = lint_text(doc, path="ov.md", artifact="skill-md", strict=True)
            self.assertEqual(r.score, 100, heading)
            self.assertEqual(r.warnings, [], heading)

    def test_body_trigger_bullets_are_checked_for_overlaps(self):
        doc = """---
name: body-trig
description: Overlay using body trigger heading instead of frontmatter key.
---

# Body Trig

## Triggers — When to Use
- Shared remote desktop control: observe screen before typing.

## Guardrails
- Never close windows owned by another session.
"""
        r1 = lint_text(doc, path="ov1.md", artifact="skill-md", strict=True)
        r2 = lint_text(doc, path="ov2.md", artifact="skill-md", strict=True)
        self.assertEqual(r1.score, 100)
        ov = find_trigger_overlaps([r1, r2])
        self.assertIn("shared remote desktop control", ov)

    def test_heading_without_guardrail_keyword_still_warns(self):
        doc = """---
name: plain-doc
description: Document intentionally missing any guardrail heading or keyword.
triggers: [notes]
---

# Plain Doc

## Summary
- General background information only.
"""
        r = lint_text(doc, path="plain.md", artifact="skill-md", strict=False)
        self.assertEqual(r.score, 80)
        self.assertTrue(any("guardrails" in w.lower() for w in r.warnings))


if __name__ == "__main__":
    unittest.main()
