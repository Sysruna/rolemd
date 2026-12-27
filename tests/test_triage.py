# SPDX-License-Identifier: Apache-2.0
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "validator"))
from triage import analyze_repo, render_markdown  # noqa: E402


class TestRolemdTriage(unittest.TestCase):
    def test_analyzes_live_rolemd_repository(self):
        root = Path(__file__).resolve().parents[1]
        rep = analyze_repo(root)
        self.assertGreaterEqual(rep["totalRoles"], 20)
        self.assertGreaterEqual(rep["totalOverlays"], 15)
        self.assertIn("3-technicians", rep["thinIscoGroups"])
        md = render_markdown(rep)
        self.assertIn("ISCO-08 Major Group Coverage", md)


if __name__ == "__main__":
    unittest.main()
