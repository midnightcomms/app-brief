"""Safety checks for the unattended ranking publisher."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/daily-rankings.yml"


class CloudWorkflowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = WORKFLOW.read_text(encoding="utf-8")
        cls.workflow = yaml.load(cls.source, Loader=yaml.BaseLoader)

    def test_daily_schedule_and_manual_recovery(self) -> None:
        triggers = self.workflow["on"]
        self.assertEqual(triggers["schedule"], [{"cron": "17 9 * * *"}])
        self.assertIn("workflow_dispatch", triggers)
        self.assertEqual(triggers["push"], {"branches": ["main"],
                                            "paths": [".github/workflows/daily-rankings.yml"]})

    def test_permissions_are_separated_by_job(self) -> None:
        jobs = self.workflow["jobs"]
        self.assertEqual(self.workflow["permissions"], {"contents": "read"})
        self.assertEqual(jobs["publish"]["permissions"], {"contents": "write"})
        for name in ("refresh", "publish"):
            self.assertEqual(jobs[name]["env"]["APPBRIEF_SCHEMA_PATH"],
                             "/tmp/appbrief-defender-schema.json")
        self.assertNotIn("${{ runner.", self.source)
        self.assertEqual(jobs["deploy"]["permissions"],
                         {"contents": "read", "pages": "write", "id-token": "write"})
        self.assertEqual(jobs["deploy"]["needs"], ["refresh", "publish"])
        self.assertIn("main moved", self.source)
        publish_checkout = jobs["publish"]["steps"][0]
        self.assertEqual(publish_checkout["with"]["ref"], "${{ github.sha }}")

    def test_validation_precedes_publish_and_all_actions_are_pinned(self) -> None:
        jobs = self.workflow["jobs"]
        self.assertEqual(jobs["publish"]["needs"], "refresh")
        refresh = "\n".join(step.get("run", "") for step in jobs["refresh"]["steps"])
        for command in ("scripts/schema_check.py", "scripts/refresh_rankings.py --kind all",
                        "scripts/lint.py --ranking-only", "scripts/catalog.py build --ranking-only",
                        "KqlLint/KqlLint.csproj", "sigma check --fail-on-error --fail-on-issues"):
            self.assertIn(command, refresh)
        self.assertIn('scripts/schema_check.py --output "$APPBRIEF_SCHEMA_PATH"', refresh)
        publish = "\n".join(step.get("run", "") for step in jobs["publish"]["steps"])
        self.assertIn("scripts/ranking_only_gate.py", publish)
        self.assertIn("git add -A -- data/rankings ranked-apps ranked-asia", publish)
        for job in jobs.values():
            for step in job["steps"]:
                if "uses" in step:
                    self.assertRegex(step["uses"], r"^[A-Za-z0-9-]+/[A-Za-z0-9-]+@[a-f0-9]{40}$")


if __name__ == "__main__":
    unittest.main()
