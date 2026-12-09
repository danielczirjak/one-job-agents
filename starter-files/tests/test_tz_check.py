"""Tests for tools/tz_check.py. Standard library only.

Run from the starter files folder:  python3 -m unittest discover -s tests -v
On Windows, install time zone data first:  py -m pip install tzdata
"""

import os
import subprocess
import sys
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "tools", "tz_check.py")
LONDON, NEW_YORK = "Europe/London", "America/New_York"


def run(*args):
    return subprocess.run([sys.executable, "-I", SCRIPT] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)


class TimeCheck(unittest.TestCase):
    def test_readme_example(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "2026-12-01 15:00", "--at", "2026-12-01 10:00")
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        lines = r.stdout.splitlines()
        self.assertIn("Tue 01 Dec 10:00 AM | Tue 01 Dec 3:00 PM | Tue | Tue | yes", lines)
        self.assertIn("Tue 01 Dec 5:00 AM | Tue 01 Dec 10:00 AM | Tue | Tue | NO, ask before using it", lines)
        self.assertIn('  email line: "Tuesday 1 December, 10:00 AM New York time (3:00 PM London time)"', lines)

    def test_all_inside_their_hours(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "2026-12-01 15:00", "--at", "2026-12-02 16:30")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("NO", r.stdout)

    def test_start_hour_inside_end_hour_outside(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--given-in", "them", "--at", "2026-12-01 09:00")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = run("--me", LONDON, "--them", NEW_YORK, "--given-in", "them", "--at", "2026-12-01 18:00")
        self.assertEqual(r.returncode, 2)

    def test_other_hours(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--given-in", "them", "--hours", "8-18", "--at", "2026-12-01 08:00")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_weekend_is_outside(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "2026-12-05 15:00")  # a Saturday
        self.assertEqual(r.returncode, 2)
        self.assertIn("Sat", r.stdout)

    def test_weeks_when_clocks_change_on_different_dates(self):
        # New York moved its clocks on 8 March 2026 and London on 29 March 2026,
        # so on 10 March the gap is four hours, not five.
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "2026-03-10 15:00")
        self.assertIn("11:00 AM New York time (3:00 PM London time)", r.stdout)
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "2026-04-07 15:00")
        self.assertIn("10:00 AM New York time (3:00 PM London time)", r.stdout)

    def test_different_dates_on_each_side(self):
        r = run("--me", "Asia/Tokyo", "--them", "America/Los_Angeles", "--at", "2026-12-02 08:00")
        self.assertIn("Tuesday 1 December, 3:00 PM Los Angeles time (8:00 AM on Wednesday 2 December Tokyo time)",
                      r.stdout)

    def test_labels(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--me-label", "London, UK", "--them-label", "NYC",
                "--at", "2026-12-01 15:00")
        self.assertIn("10:00 AM NYC time (3:00 PM London, UK time)", r.stdout)

    def test_unknown_zone_is_a_clear_error(self):
        r = run("--me", LONDON, "--them", "Mars/Base", "--at", "2026-12-01 15:00")
        self.assertEqual(r.returncode, 1)
        self.assertIn("no time zone found", r.stderr)
        self.assertNotIn("Traceback", r.stderr)

    def test_bad_time_is_a_clear_error(self):
        r = run("--me", LONDON, "--them", NEW_YORK, "--at", "tomorrow at ten")
        self.assertEqual(r.returncode, 1)
        self.assertIn('is not "YYYY-MM-DD HH:MM"', r.stderr)


if __name__ == "__main__":
    unittest.main()
