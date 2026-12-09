"""Tests for skills/approval-gate/approval.py. Standard library only.

Run from the starter files folder:  python3 -m unittest discover -s tests -v
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

sys.dont_write_bytecode = True

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "approval-gate", "approval.py")

spec = importlib.util.spec_from_file_location("approval_under_test", SCRIPT)
approval = importlib.util.module_from_spec(spec)
spec.loader.exec_module(approval)

PACK = {"action": "send_email", "to": ["friend@example.com"], "subject": "Test", "body": "Hello."}

# The replies the audit found approved by the earlier version. Each must now be refused.
CONDITIONAL_REPLIES = [
    "yes, code {code}. Actually cancel that.",
    "yes if the price is still 40 euros, code {code}",
    "yes code {code}, never mind, stop",
    "yes, code {code}, instead send to boss@example.com",
    "Yes? code {code}",
]


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)


def run(*args, env=None):
    return subprocess.run([sys.executable, "-I", SCRIPT] + list(args),
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          universal_newlines=True, env=env)


class GateTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="gate-test-")
        self.ledger = os.path.join(self.dir, "state", "ledger.jsonl")

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    # helpers
    def path(self, name):
        return os.path.join(self.dir, name)

    def write_pack(self, name="pack.json", pack=None):
        p = self.path(name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(pack or PACK, f)
        return p

    def make(self, pack_path, *extra):
        r = run("make", pack_path, "--ledger", self.ledger, *extra)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return re.search(r"^CODE ([A-Z]{6})$", r.stdout, re.M).group(1), r

    def reply_file(self, text, name="reply.txt"):
        p = self.path(name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def check(self, pack_path, text, ledger=None):
        return run("check", pack_path, "--words-file", self.reply_file(text), "--ledger", ledger or self.ledger)

    def status(self, pack_path):
        return run("status", pack_path, "--ledger", self.ledger)


class ReplyShape(unittest.TestCase):
    """The parser on its own: only "yes, code ABCDEF" counts."""

    def test_accepted_forms(self):
        for text in ["yes, code ABCDEF", "Yes, code ABCDEF", "YES, CODE ABCDEF", "yes, code abcdef",
                     "  yes, code ABCDEF  ", "\nyes, code ABCDEF\n", "yes, code ABCDEF.", "yes, code ABCDEF.\r\n"]:
            code, problem = approval.read_reply(text)
            self.assertEqual((code, problem), ("ABCDEF", None), repr(text))

    def test_codes_that_spell_words_are_fine(self):
        for word in ["CHANGE", "UNLESS", "EXCEPT", "CANCEL"]:
            self.assertEqual(approval.read_reply("yes, code " + word)[0], word)

    def test_conditional_replies_refused(self):
        for template in CONDITIONAL_REPLIES:
            code, problem = approval.read_reply(template.format(code="ABCDEF"))
            self.assertIsNone(code, template)
            self.assertTrue(problem, template)

    def test_other_shapes_refused(self):
        for text in ["", "   ", "yes", "yes ABCDEF", "yes code ABCDEF", "yes,code ABCDEF", "yes,  code ABCDEF",
                     "yes, code: ABCDEF", "ok, code ABCDEF", "no, code ABCDEF", "yes, code ABCDEF!",
                     "yes, code ABCDEF..", "yes, code ABCDEF?", "yes, code ABCDE", "yes, code ABCDEFG",
                     "yes, code ABCDEF, thanks", "yes, code ABCDEF yes, code ABCDEF", "sure, yes, code ABCDEF",
                     "yes, code ABC DEF", "yes, code ABCDEK",  # Kelvin sign, a look-alike K
                     "yes, code ABCDEF\nbut wait"]:
            code, problem = approval.read_reply(text)
            self.assertIsNone(code, repr(text))
            self.assertTrue(problem, repr(text))

    def test_refusal_reason_names_the_problem(self):
        self.assertIn("goes on after the code", approval.read_reply("yes, code ABCDEF. Actually cancel that.")[1])
        self.assertIn("not in the one accepted form", approval.read_reply("Yes? code ABCDEF")[1])
        self.assertIn("empty", approval.read_reply("")[1])


class MakeAndCheck(GateTest):
    def test_make_stamps_issue_id_and_expiry(self):
        p = self.write_pack()
        code, r = self.make(p)
        pack = load_json(p)
        self.assertIn("issue_id", pack)
        self.assertIn("expires_at", pack)
        self.assertIn('TO APPROVE reply exactly: "yes, code ' + code + '"', r.stdout)

    def test_each_make_gives_a_new_code(self):
        p = self.write_pack()
        first, _ = self.make(p)
        second, _ = self.make(p)
        self.assertNotEqual(first, second)
        r = self.check(p, "yes, code " + first)
        self.assertEqual(r.returncode, 2)
        self.assertEqual(self.check(p, "yes, code " + second).returncode, 0)

    def test_right_reply_approves_once(self):
        p = self.write_pack()
        code, _ = self.make(p)
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("APPROVED code " + code, r.stdout)
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("already approved once", r.stdout)

    def test_case_spaces_and_full_stop_accepted(self):
        for n, shape in enumerate([lambda c: "  YES, CODE " + c + ".  \n", lambda c: "Yes, code " + c.lower()]):
            p = self.write_pack("p{}.json".format(n), dict(PACK, subject="shape " + str(n)))
            code, _ = self.make(p)
            text = shape(code)
            self.assertEqual(self.check(p, text).returncode, 0, repr(text))

    def test_words_flag_works_like_a_file(self):
        p = self.write_pack()
        code, _ = self.make(p)
        r = run("check", p, "--words", "yes, code " + code, "--ledger", self.ledger)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_wrong_code_refused(self):
        p = self.write_pack()
        code, _ = self.make(p)
        wrong = "ABCDEF" if code != "ABCDEF" else "BCDEFG"
        r = self.check(p, "yes, code " + wrong)
        self.assertEqual(r.returncode, 2)
        self.assertIn("does not match the pack as it is now", r.stdout)
        self.assertNotIn(code, r.stdout)  # a refusal never shows the right code
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)

    def test_changed_pack_refused(self):
        p = self.write_pack()
        code, _ = self.make(p)
        pack = load_json(p)
        pack["subject"] = "Tesu"
        save_json(p, pack)
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("does not match", r.stdout)
        self.assertIn("no record of make issuing this exact pack", r.stdout)

    def test_expired_pack_refused(self):
        p = self.write_pack()
        code, _ = self.make(p, "--valid-hours", "-1")
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("approval window closed", r.stdout)

    def test_pack_never_made_refused(self):
        p = self.write_pack(pack=dict(PACK, expires_at="2099-01-01T00:00:00+00:00"))
        code = approval.code_for(approval.fingerprint(load_json(p)))
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("no record of make issuing", r.stdout)

    def test_each_conditional_reply_refused_and_burns_nothing(self):
        for n, template in enumerate(CONDITIONAL_REPLIES):
            p = self.write_pack("c{}.json".format(n), dict(PACK, subject="case " + str(n)))
            code, _ = self.make(p)
            r = self.check(p, template.format(code=code))
            self.assertEqual(r.returncode, 2, template)
            self.assertIn("REFUSED", r.stdout)
            self.assertEqual(self.status(p).returncode, 2)  # still only issued
            # The refusal did not use the approval up: the exact reply still works.
            self.assertEqual(self.check(p, "yes, code " + code).returncode, 0, template)

    def test_reply_file_never_runs_anything(self):
        p = self.write_pack()
        code, _ = self.make(p)
        sentinel = self.path("ran")
        text = 'yes, code {} "$(touch {})" `touch {}`'.format(code, sentinel, sentinel)
        r = self.check(p, text)
        self.assertEqual(r.returncode, 2)
        self.assertFalse(os.path.exists(sentinel))


class OneLedger(GateTest):
    def test_copy_to_new_name_refused_after_approval(self):
        p = self.write_pack("a.json")
        code, _ = self.make(p)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)
        copy = self.path("b.json")
        shutil.copyfile(p, copy)
        r = self.check(copy, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("already approved once", r.stdout)

    def test_copy_into_another_folder_refused(self):
        p = self.write_pack("a.json")
        code, _ = self.make(p)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)
        os.makedirs(self.path("elsewhere"))
        copy = self.path(os.path.join("elsewhere", "a.json"))
        shutil.copyfile(p, copy)
        self.assertEqual(self.check(copy, "yes, code " + code).returncode, 2)

    def test_copy_made_before_approval_cannot_be_approved_after(self):
        p = self.write_pack("a.json")
        code, _ = self.make(p)
        copy = self.path("b.json")
        shutil.copyfile(p, copy)
        self.assertEqual(self.check(copy, "yes, code " + code).returncode, 0)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 2)

    def test_record_and_status(self):
        p = self.write_pack()
        code, _ = self.make(p)
        r = self.status(p)
        self.assertEqual((r.returncode, r.stdout.split(":")[0]), (2, "ISSUED"))
        r = run("record", p, "--ledger", self.ledger)
        self.assertEqual(r.returncode, 2)
        self.assertIn("no approval", r.stdout)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)
        r = self.status(p)
        self.assertEqual((r.returncode, r.stdout.split(":")[0]), (0, "APPROVED"))
        self.assertEqual(run("record", p, "--ledger", self.ledger).returncode, 0)
        r = self.status(p)
        self.assertEqual((r.returncode, r.stdout.split(":")[0]), (2, "DONE"))
        self.assertEqual(run("record", p, "--ledger", self.ledger).returncode, 2)
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("already acted on", r.stdout)
        copy = self.path("copy.json")
        shutil.copyfile(p, copy)
        self.assertEqual(self.status(copy).returncode, 2)
        self.assertEqual(self.check(copy, "yes, code " + code).returncode, 2)

    def test_status_of_unknown_pack(self):
        p = self.write_pack()
        r = self.status(p)
        self.assertEqual(r.returncode, 2)
        self.assertTrue(r.stdout.startswith("UNKNOWN"))

    def test_deleting_the_ledger_approves_nothing(self):
        p = self.write_pack()
        code, _ = self.make(p)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)
        os.remove(self.ledger)
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 2)
        self.assertIn("no record of make issuing", r.stdout)
        # Running make again gives a new code, so the old reply matches nothing.
        new_code, _ = self.make(p)
        self.assertNotEqual(new_code, code)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 2)
        self.assertEqual(self.check(p, "yes, code " + new_code).returncode, 0)

    def test_deleting_the_ledger_before_the_yes_approves_nothing(self):
        p = self.write_pack()
        code, _ = self.make(p)
        os.remove(self.ledger)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 2)

    def test_another_ledger_approves_nothing(self):
        p = self.write_pack()
        code, _ = self.make(p)
        other = os.path.join(self.dir, "other", "ledger.jsonl")
        r = self.check(p, "yes, code " + code, ledger=other)
        self.assertEqual(r.returncode, 2)
        self.assertIn("no record of make issuing", r.stdout)

    def test_make_notes_content_already_done(self):
        p = self.write_pack("a.json")
        code, _ = self.make(p)
        self.assertEqual(self.check(p, "yes, code " + code).returncode, 0)
        self.assertEqual(run("record", p, "--ledger", self.ledger).returncode, 0)
        again = self.write_pack("again.json")  # the same content, written afresh
        _, r = self.make(again)
        self.assertIn("NOTE the same content was already approved and done", r.stdout)
        fresh = self.write_pack("fresh.json", dict(PACK, subject="Other"))
        _, r = self.make(fresh)
        self.assertNotIn("NOTE", r.stdout)

    def test_broken_ledger_fails_closed(self):
        p = self.write_pack()
        code, _ = self.make(p)
        with open(self.ledger, "a", encoding="utf-8") as f:
            f.write("{not json\n")
        r = self.check(p, "yes, code " + code)
        self.assertEqual(r.returncode, 1)
        self.assertIn("not valid JSON", r.stderr)

    def test_default_ledger_lives_in_the_home_folder(self):
        home = self.path("home")
        os.makedirs(home)
        env = dict(os.environ, HOME=home, USERPROFILE=home)
        p = self.write_pack()
        r = run("make", p, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(os.path.exists(os.path.join(home, ".approval-gate", "ledger.jsonl")))
        code = re.search(r"^CODE ([A-Z]{6})$", r.stdout, re.M).group(1)
        copy_dir = self.path("other-folder")
        os.makedirs(copy_dir)
        copy = os.path.join(copy_dir, "renamed.json")
        shutil.copyfile(p, copy)
        r = run("check", p, "--words", "yes, code " + code, env=env)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(run("check", copy, "--words", "yes, code " + code, env=env).returncode, 2)


class Parallel(GateTest):
    def run_parallel(self, packs, reply):
        procs = [subprocess.Popen([sys.executable, "-I", SCRIPT, "check", p, "--words-file", reply,
                                   "--ledger", self.ledger],
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
                 for p in packs]
        results = [(proc.communicate(timeout=120), proc.returncode) for proc in procs]
        return [code for _, code in results], [out for (out, _), _ in results]

    def test_four_parallel_checks_approve_once(self):
        for round_ in range(3):
            p = self.write_pack("p{}.json".format(round_), dict(PACK, subject="round " + str(round_)))
            code, _ = self.make(p)
            reply = self.reply_file("yes, code " + code, "reply{}.txt".format(round_))
            codes, outs = self.run_parallel([p] * 4, reply)
            self.assertEqual(sorted(codes), [0, 2, 2, 2], outs)

    def test_four_copies_checked_in_parallel_approve_once(self):
        p = self.write_pack("orig.json")
        code, _ = self.make(p)
        copies = []
        for n in range(4):
            c = self.path("copy{}.json".format(n))
            shutil.copyfile(p, c)
            copies.append(c)
        codes, outs = self.run_parallel(copies, self.reply_file("yes, code " + code))
        self.assertEqual(sorted(codes), [0, 2, 2, 2], outs)
        with open(self.ledger, encoding="utf-8") as f:
            approved = [line for line in f if '"approved"' in line]
        self.assertEqual(len(approved), 1)

    def test_check_waits_for_the_lock(self):
        p = self.write_pack()
        code, _ = self.make(p)
        reply = self.reply_file("yes, code " + code)
        with approval.ledger_lock(self.ledger):
            proc = subprocess.Popen([sys.executable, "-I", SCRIPT, "check", p, "--words-file", reply,
                                     "--ledger", self.ledger],
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            time.sleep(1.5)
            self.assertIsNone(proc.poll(), "check ran while another process held the ledger lock")
        out, err = proc.communicate(timeout=60)
        self.assertEqual(proc.returncode, 0, out + err)


if __name__ == "__main__":
    unittest.main()
