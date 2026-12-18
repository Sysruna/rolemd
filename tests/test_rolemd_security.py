# SPDX-License-Identifier: Apache-2.0
import sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "compiler"))
from compile_role import monotonic_merge, RoleSchemaError

class TestRolemdSecurity(unittest.TestCase):
    def test_empty_permit_restrict_is_fail_closed(self):
        base_fm = {
            "role_id": "test", "name": "test", "description": "d", "license": "Apache-2.0",
            "risk_tier": "low", "autonomy_level": "autonomous",
            "taxonomy": {"isco_08": "2512", "jurisdiction": "GLOBAL"},
            "policies": {"permit": ["read_docs", "write_notes"], "forbid": [], "hitl_gates": []},
        }
        ov_fm = {
            "overlay_id": "strict", "risk_tier_min": "high", "autonomy_level_max": "hitl_pre_approval",
            "policies": {"permit_restrict": [], "forbid_add": [], "hitl_gates_add": []},
        }
        merged = monotonic_merge(base_fm, [(ov_fm, "")])
        self.assertEqual(merged["policies"]["permit"], [])
        self.assertEqual(merged["risk_tier"], "high")

    def test_unknown_tier_raises_role_schema_error(self):
        bad = {"risk_tier": "invalid_tier", "autonomy_level": "autonomous", "policies": {"permit": [], "forbid": [], "hitl_gates": []}}
        with self.assertRaises(RoleSchemaError):
            monotonic_merge(bad, [])

if __name__ == "__main__":
    unittest.main()
