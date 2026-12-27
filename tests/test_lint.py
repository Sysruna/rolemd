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


if __name__ == "__main__":
    unittest.main()
