"""Tests for skills/compare-to-winner/compare.py. Standard library only.

Run from the starter files folder:  python3 -m unittest discover -s tests -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "compare-to-winner")
SCRIPT = os.path.join(SKILL, "compare.py")
EXAMPLE = os.path.join(SKILL, "example-email")

RULES = {"reference": "the winner",
         "measures": {"words": {"better": "lower", "max_ratio": 1.3, "source": "test"},
                      "facts": {"better": "higher", "min_ratio": 0.7, "source": "test"},
                      "links": {"better": "lower", "tolerance": 1, "source": "test"}},
         "judged": ["opening"]}
OURS = {"words": 100, "facts": 7, "links": 1}
REF = {"words": 100, "facts": 8, "links": 0}
JUDGED = {"opening": {"result": "pass", "note": "both open on the point"}}


def run(*args):
    return subprocess.run([sys.executable, "-I", SCRIPT] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)


class Compare(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="compare-test-")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def files(self, ours=None, ref=None, rules=None, judged=None):
        paths = []
        for name, data in (("ours", ours or OURS), ("ref", ref or REF), ("rules", rules or RULES),
                           ("judged", JUDGED if judged is None else judged)):
            p = os.path.join(self.dir, name + ".json")
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f)
            paths += ["--" + name, p]
        return paths

    def assertCleanError(self, r, *phrases):
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertTrue(r.stderr.startswith("ERROR "), r.stderr)
        for phrase in phrases:
            self.assertIn(phrase, r.stderr)

    # verdicts
    def test_example_email_fails_and_names_the_reference(self):
        r = run("--ours", os.path.join(EXAMPLE, "ours.json"), "--ref", os.path.join(EXAMPLE, "ref.json"),
                "--rules", os.path.join(EXAMPLE, "rules.json"), "--judged", os.path.join(EXAMPLE, "judged.json"))
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertIn("VERDICT: fails, against the follow up email to a supplier", r.stdout)

    def test_waits_for_a_person_then_holds(self):
        r = run(*self.files())
        self.assertEqual(r.returncode, 4, r.stdout + r.stderr)
        self.assertIn("waiting for a person to look or listen", r.stdout)
        r = run(*self.files() + ["--person-checked"])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("VERDICT: holds, against the winner", r.stdout)

    def test_one_fail_is_a_named_fix(self):
        r = run(*self.files(ours=dict(OURS, words=200)) + ["--person-checked"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("holds with one named fix", r.stdout)

    def test_two_fails_fail(self):
        r = run(*self.files(ours=dict(OURS, words=200, facts=1)))
        self.assertEqual(r.returncode, 2)

    def test_missing_measure_is_incomplete(self):
        r = run(*self.files(ours={"words": 100, "facts": 7}) + ["--person-checked"])
        self.assertEqual(r.returncode, 3)
        self.assertIn("incomplete", r.stdout)

    def test_unjudged_point_is_incomplete(self):
        for judged in ({}, {"opening": {}}):
            r = run(*self.files(judged=judged) + ["--person-checked"])
            self.assertEqual(r.returncode, 3, judged)

    def test_no_measures_is_incomplete(self):
        r = run(*self.files(rules={"reference": "the winner", "measures": {}, "judged": []}) + ["--person-checked"])
        self.assertEqual(r.returncode, 3)

    # bad input gives a clear error, never a traceback
    def test_null_value_in_our_file(self):
        self.assertCleanError(run(*self.files(ours=dict(OURS, words=None))), '"words" in your file', "not null")

    def test_null_value_in_the_reference(self):
        self.assertCleanError(run(*self.files(ref=dict(REF, facts=None))), '"facts" in the reference file', "not null")

    def test_text_and_true_are_not_numbers(self):
        self.assertCleanError(run(*self.files(ours=dict(OURS, words="many"))), "must be a number")
        self.assertCleanError(run(*self.files(ours=dict(OURS, words=True))), "must be a number", "not true")

    def test_null_limit_in_a_rule(self):
        rules = json.loads(json.dumps(RULES))
        rules["measures"]["words"]["max_ratio"] = None
        self.assertCleanError(run(*self.files(rules=rules)), '"max_ratio" for measure "words"')

    def test_rule_that_is_not_an_object(self):
        rules = json.loads(json.dumps(RULES))
        rules["measures"]["words"] = "lower"
        self.assertCleanError(run(*self.files(rules=rules)), 'the rule for measure "words" must be an object')

    def test_rule_without_a_direction(self):
        rules = json.loads(json.dumps(RULES))
        rules["measures"]["words"] = {"tolerance": 1}
        self.assertCleanError(run(*self.files(rules=rules)), '"better": "higher" or "lower"')

    def test_judged_point_as_a_plain_string(self):
        self.assertCleanError(run(*self.files(judged={"opening": "pass"})),
                              'judged point "opening" must be an object')

    def test_judged_result_that_is_not_pass_or_fail(self):
        self.assertCleanError(run(*self.files(judged={"opening": {"result": "fine"}})), '"pass" or "fail"')

    def test_judged_list_that_is_not_a_list(self):
        self.assertCleanError(run(*self.files(rules=dict(RULES, judged="opening"))), '"judged" in the rules file')

    def test_file_that_is_not_an_object(self):
        p = os.path.join(self.dir, "list.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump([1, 2], f)
        args = self.files()
        args[args.index("--ours") + 1] = p
        self.assertCleanError(run(*args), "must hold a JSON object")


if __name__ == "__main__":
    unittest.main()
