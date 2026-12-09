#!/usr/bin/env python3
"""Approval gate: one yes, one exact thing.

Makes a short code from a pack (a JSON file that holds everything an action
will do), checks a reply against the pack as it is now, and keeps one ledger
for every pack, so the same pack is never approved or acted on twice.
Standard library only. Run it with `python3 -I approval.py ...`.

Commands
  make   PACK [--valid-hours N]      stamp the pack with a new issue id, add
                                     an expiry if it has none, record it in
                                     the ledger as issued, print the code
  check  PACK --words-file FILE      approve only if the reply is exactly
                                     "yes, code ABCDEF" with the current
                                     code, make issued this exact pack, no
                                     check approved it before, and it has
                                     not expired; the approval is used up
                                     at once
  check  PACK --words "EXACT WORDS"  the same, for a person typing by hand
  record PACK                        after acting, mark the pack as done
  status PACK                        say where the pack stands; exit 0 only
                                     when it is approved and not yet done

The reply
  Only "yes, code ABCDEF" counts. Any mix of upper and lower case is fine,
  and so are spaces around it and one full stop at the end. Anything else
  is refused, a yes with a condition, a change, a cancel or a question in
  it included, so the owner is asked again instead of being guessed at.

The ledger
  One file for all packs: ~/.approval-gate/ledger.jsonl, or the file named
  with --ledger (use the same one on every command). Entries are keyed by
  the pack's fingerprint, a SHA-256 of its contents, never by its file
  name, so a copy of a pack under another name or in another folder is the
  same pack. Every read and write of the ledger happens under an exclusive
  lock (fcntl on macOS and Linux, msvcrt on Windows), so two checks at the
  same moment cannot both approve. Deleting the ledger approves nothing:
  check refuses any pack the ledger has no record of issuing, and make
  always stamps a new issue id, so its new code cannot match an old reply.

Agents should save the owner's reply to a file and pass --words-file (or
--words-file - to read it from stdin), so quote marks, $(...) or backticks
in the reply are never seen by a shell.

This script only decides. It cannot stop a tool that sends without asking
it; see the README section "Making the gate hold".

Exit codes: 0 ok, 2 refused (or, for status, not approved), 1 usage or
file error.
"""

import argparse
import hashlib
import json
import os
import re
import secrets
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
try:
    import msvcrt
except ImportError:  # macOS and Linux
    msvcrt = None

# 24 letters: no I and no O, so the code cannot be misread as 1 or 0.
ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ"
CODE_LENGTH = 6
ISSUE_FIELD = "issue_id"
DEFAULT_LEDGER = os.path.join("~", ".approval-gate", "ledger.jsonl")
LOCK_WAIT_SECONDS = 30

# The one reply that approves. ASCII only, so no look-alike letter from
# another alphabet can stand in for a plain one.
REPLY = re.compile(r"yes, code ([a-z]{%d})\.?" % CODE_LENGTH, re.IGNORECASE | re.ASCII)
REPLY_START = re.compile(r"yes, code [a-z]{%d}" % CODE_LENGTH, re.IGNORECASE | re.ASCII)
EXACT = '"yes, code ABCDEF", using the code shown with the pack (any case; one full stop at the end is fine)'


def load_pack(path):
    with open(path, encoding="utf-8") as f:
        pack = json.load(f)
    if not isinstance(pack, dict):
        raise ValueError("the pack must be a JSON object")
    return pack


def save_pack(path, pack):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(pack, f, indent=2, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    os.replace(tmp, path)


def fingerprint(pack):
    """Same content, same fingerprint, whatever the key order or spacing."""
    canonical = json.dumps(pack, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def content_fingerprint(pack):
    """The fingerprint without the issue id and the expiry: what the action does."""
    return fingerprint({k: v for k, v in pack.items() if k not in (ISSUE_FIELD, "expires_at")})


def code_for(fp):
    n = int(fp, 16)
    letters = []
    for _ in range(CODE_LENGTH):
        n, r = divmod(n, len(ALPHABET))
        letters.append(ALPHABET[r])
    return "".join(letters)


def read_reply(words):
    """Return (code, None) for the one accepted reply, else (None, reason)."""
    text = (words or "").strip()
    if not text:
        return None, "the reply is empty"
    m = REPLY.fullmatch(text)
    if m:
        return m.group(1).upper(), None
    if REPLY_START.match(text):
        return None, ("the reply goes on after the code; words there can add a condition, a change or a cancel, "
                      "so only the exact reply counts: " + EXACT + ", with nothing after it")
    return None, "the reply is not in the one accepted form: " + EXACT + ", with nothing before or after it"


def parse_time(text):
    t = datetime.fromisoformat(str(text).replace("Z", "+00:00"))
    if t.tzinfo is None:
        raise ValueError("expires_at needs a time zone, for example 2026-12-01T18:00:00+01:00")
    return t


def now():
    return datetime.now(timezone.utc)


def stamp():
    return now().replace(microsecond=0).isoformat()


def ledger_path(arg):
    return os.path.abspath(os.path.expanduser(arg or DEFAULT_LEDGER))


@contextmanager
def ledger_lock(ledger):
    """Hold an exclusive lock on the ledger while reading, deciding and writing."""
    os.makedirs(os.path.dirname(ledger), exist_ok=True)
    lock_path = ledger + ".lock"
    deadline = time.monotonic() + LOCK_WAIT_SECONDS
    busy = "the ledger stayed locked for {} seconds ({}); try again".format(LOCK_WAIT_SECONDS, lock_path)

    if fcntl is None and msvcrt is None:
        # Neither lock is available: fall back to creating the lock file atomically.
        while True:
            try:
                fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                break
            except FileExistsError:
                if time.monotonic() > deadline:
                    raise OSError(busy + "; if no other check is running, delete the lock file")
                time.sleep(0.05)
        try:
            yield
        finally:
            os.close(fd)
            os.remove(lock_path)
        return

    fd = os.open(lock_path, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        while True:
            try:
                if fcntl is not None:
                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                else:
                    os.lseek(fd, 0, os.SEEK_SET)
                    msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                if time.monotonic() > deadline:
                    raise OSError(busy)
                time.sleep(0.05)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(fd, fcntl.LOCK_UN)
            else:
                os.lseek(fd, 0, os.SEEK_SET)
                msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    finally:
        os.close(fd)


def read_ledger(ledger):
    entries = []
    if not os.path.exists(ledger):
        return entries
    with open(ledger, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
            except ValueError:
                raise ValueError("line {} of the ledger is not valid JSON ({}); nothing was approved".format(n, ledger))
            if isinstance(entry, dict):
                entries.append(entry)
    return entries


def states(entries, fp):
    return {e.get("status") for e in entries if e.get("fingerprint") == fp}


def append(ledger, entry):
    with open(ledger, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def read_words(args):
    if args.words_file is not None:
        if args.words_file == "-":
            return sys.stdin.read()
        with open(args.words_file, encoding="utf-8") as f:
            return f.read()
    return args.words


def refuse(reasons):
    print("REFUSED")
    for r in reasons:
        print("- " + r)
    print("Nothing was approved. Show the pack again and ask.")
    return 2


def cmd_make(args):
    pack = load_pack(args.pack)
    if "expires_at" not in pack:
        expiry = now() + timedelta(hours=args.valid_hours)
        pack["expires_at"] = expiry.replace(microsecond=0).isoformat()
    parse_time(pack["expires_at"])
    pack[ISSUE_FIELD] = secrets.token_hex(8)
    fp = fingerprint(pack)
    code = code_for(fp)
    content = content_fingerprint(pack)
    ledger = ledger_path(args.ledger)
    with ledger_lock(ledger):
        earlier = sorted({e.get("status") for e in read_ledger(ledger)
                          if e.get("content") == content and e.get("status") in ("approved", "done")})
        save_pack(args.pack, pack)
        append(ledger, {"at": stamp(), "code": code, "content": content, "fingerprint": fp, "status": "issued"})
    print("PACK " + args.pack)
    print(json.dumps(pack, indent=2, ensure_ascii=False, sort_keys=True))
    print("CODE " + code)
    print("EXPIRES " + pack["expires_at"])
    print('TO APPROVE reply exactly: "yes, code ' + code + '"')
    print("Any other words are refused. Any change to the pack, or another run of make, makes a new code.")
    if earlier:
        print("NOTE the same content was already " + " and ".join(earlier) + " under an earlier code. "
              "A yes to this code acts on it again. Show this note to the owner with the pack.")
    return 0


def cmd_check(args):
    pack = load_pack(args.pack)
    fp = fingerprint(pack)
    current = code_for(fp)
    reasons = []

    code, problem = read_reply(read_words(args))
    if problem:
        reasons.append(problem)
    elif code != current:
        reasons.append("code " + code + " does not match the pack as it is now: the pack changed after make, "
                       "make was run again, or the code was mistyped")

    if "expires_at" not in pack:
        reasons.append("the pack has no expiry; run make first")
    elif now() > parse_time(pack["expires_at"]):
        reasons.append("the approval window closed at " + str(pack["expires_at"]))

    ledger = ledger_path(args.ledger)
    with ledger_lock(ledger):
        seen = states(read_ledger(ledger), fp)
        if "done" in seen:
            reasons.append("this exact pack was already acted on")
        elif "approved" in seen:
            reasons.append("this exact pack was already approved once, under this or another file name, and that "
                           "approval is used up; to ask again, run make, which gives a new code that needs a new yes")
        elif "issued" not in seen:
            reasons.append("the ledger has no record of make issuing this exact pack (it changed after make, or the "
                           "ledger was moved or reset); run make and ask again")
        if reasons:
            return refuse(reasons)
        # Use the approval up now, before anything is sent, so no other check
        # of this pack, under any file name, can approve it again.
        append(ledger, {"at": stamp(), "code": current, "content": content_fingerprint(pack), "fingerprint": fp,
                        "status": "approved"})
    print("APPROVED code " + current + " for " + args.pack)
    print("This approval is now used up. Act once, then run: approval.py record " + args.pack)
    return 0


def cmd_record(args):
    pack = load_pack(args.pack)
    fp = fingerprint(pack)
    ledger = ledger_path(args.ledger)
    with ledger_lock(ledger):
        seen = states(read_ledger(ledger), fp)
        if "done" in seen:
            return refuse(["already recorded as done"])
        if "approved" not in seen:
            return refuse(["the ledger holds no approval for this exact pack: it was never approved, "
                           "or it changed after the approval"])
        append(ledger, {"at": stamp(), "code": code_for(fp), "content": content_fingerprint(pack), "fingerprint": fp,
                        "status": "done"})
    print("RECORDED " + args.pack)
    return 0


def cmd_status(args):
    pack = load_pack(args.pack)
    fp = fingerprint(pack)
    ledger = ledger_path(args.ledger)
    with ledger_lock(ledger):
        seen = states(read_ledger(ledger), fp)
    if "done" in seen:
        print("DONE: approved and already acted on")
        return 2
    if "approved" in seen:
        print("APPROVED: not yet recorded as done")
        return 0
    if "issued" in seen:
        print("ISSUED: waiting for a yes")
        return 2
    print("UNKNOWN: the ledger has no record of this exact pack")
    return 2


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        # A pack may hold letters the console cannot show; never crash on them.
        sys.stdout.reconfigure(errors="backslashreplace")

    p = argparse.ArgumentParser(description="One yes, one exact thing.")
    sub = p.add_subparsers(dest="cmd", required=True)
    ledger_help = "the ledger file (default ~/.approval-gate/ledger.jsonl); use the same one on every command"

    m = sub.add_parser("make", help="stamp a new issue id, add an expiry if missing, and print the code")
    m.add_argument("pack")
    m.add_argument("--valid-hours", type=float, default=24.0, help="hours until the yes runs out, used only when the pack has no expires_at (a negative number makes a pack that has already expired, for testing)")
    m.add_argument("--ledger", default=None, help=ledger_help)
    m.set_defaults(func=cmd_make)

    c = sub.add_parser("check", help="check a reply against the pack as it is now")
    c.add_argument("pack")
    w = c.add_mutually_exclusive_group(required=True)
    w.add_argument("--words-file", default=None, help="a file holding the reply exactly as the person typed it, or - for stdin")
    w.add_argument("--words", default=None, help="the reply exactly as typed, for a person running this by hand")
    c.add_argument("--ledger", default=None, help=ledger_help)
    c.set_defaults(func=cmd_check)

    r = sub.add_parser("record", help="after acting, mark the pack as done")
    r.add_argument("pack")
    r.add_argument("--ledger", default=None, help=ledger_help)
    r.set_defaults(func=cmd_record)

    s = sub.add_parser("status", help="say whether the pack is issued, approved or done")
    s.add_argument("pack")
    s.add_argument("--ledger", default=None, help=ledger_help)
    s.set_defaults(func=cmd_status)

    args = p.parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError) as e:
        print("ERROR " + str(e), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
