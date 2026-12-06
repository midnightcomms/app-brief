"""Guard the NVD applicability rules used for product CVE counts."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from compile_vulnerabilities import vulnerable_families


class NvdApplicabilityTests(unittest.TestCase):
    def test_nested_vulnerable_product_excludes_platform_constraint(self):
        configurations = [{"nodes": [{"operator": "AND", "children": [
            {"cpeMatch": [{"vulnerable": True,
                           "criteria": "cpe:2.3:a:connectwise:screenconnect:*:*:*:*:*:*:*:*"}]},
            {"cpeMatch": [{"vulnerable": False,
                           "criteria": "cpe:2.3:o:microsoft:windows_11:*:*:*:*:*:*:*:*"}]},
        ]}]}]
        self.assertEqual(vulnerable_families(configurations), {"a:connectwise:screenconnect"})


if __name__ == "__main__":
    unittest.main()
