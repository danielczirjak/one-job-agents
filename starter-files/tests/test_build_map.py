"""Tests for tools/build_map.py. Standard library only.

Run from the starter files folder:  python3 -m unittest discover -s tests -v
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "tools", "build_map.py")


class BuildMap(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="map-test-")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def run_map(self, agents, skills, tools=None):
        out = os.path.join(self.dir, "MAP.md")
        args = [sys.executable, "-I", SCRIPT, "--agents", agents, "--skills", skills, "--out", out]
        if tools:
            args += ["--tools", tools]
        r = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        with open(out, encoding="utf-8") as f:
            return r.stdout, f.read()

    def test_starter_files_map_cleanly(self):
        out, text = self.run_map(os.path.join(ROOT, "agents"), os.path.join(ROOT, "skills"), os.path.join(ROOT, "tools"))
        self.assertIn("7 agents, 2 skills, 0 flags", out)
        self.assertIn("**front-desk** (haiku)", text)
        self.assertIn("**approval-gate**", text)
        self.assertIn("Scripts: approval.py.", text)
        self.assertIn("**tz_check.py**", text)

    def test_flags_missing_model_and_description(self):
        agents = os.path.join(self.dir, "agents")
        skills = os.path.join(self.dir, "skills", "empty-skill")
        os.makedirs(agents)
        os.makedirs(skills)
        with open(os.path.join(agents, "no-model.md"), "w", encoding="utf-8") as f:
            f.write("---\nname: no-model\ndescription: Does one thing.\ntools: Read\n---\nBody.\n")
        with open(os.path.join(agents, "no-header.md"), "w", encoding="utf-8") as f:
            f.write("Just text, no header.\n")
        with open(os.path.join(skills, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write("---\nname: empty-skill\n---\n")
        out, text = self.run_map(agents, os.path.dirname(skills))
        self.assertIn("2 agents, 1 skills, 4 flags", out)
        self.assertIn("no-model: no model line", text)
        self.assertIn("no-header: no description", text)
        self.assertIn("empty-skill (skill): no description", text)


if __name__ == "__main__":
    unittest.main()
