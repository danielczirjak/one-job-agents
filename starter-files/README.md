# One Job Agents: starter files

Eleven starter files for Claude Code that go with the guide, plus two small example folders and tests for the helper scripts. Each one is a plain text file you can read in a few minutes before you use it. Nothing here runs by itself. The scripts make no network calls and need no account; the agents run inside Claude Code, which needs both.

An independent guide. It is not affiliated with or endorsed by Anthropic. Claude and Claude Code are trademarks of Anthropic.

The starter files and scripts are under the MIT License (`LICENSE` at the top of the repository); the guide text is under CC BY 4.0 (`LICENSE-GUIDE`). Everything here is provided as is, with no warranty of any kind: read each file before you rely on it.

| File | What it does | Chapter |
|---|---|---|
| `CLAUDE.md` | A starter for the instructions file that loads into every chat: who you are, your style, what needs your yes, your agents. | 1, 2 |
| `agents/front-desk.md` | Files, closes and blocks tasks in one plain task file, and answers "what is due". | 3 |
| `agents/inbox-reader.md` | Reads your mail and says what needs you, with drafts. Never sends. | 4 |
| `agents/meeting-drafter.md` | Drafts meeting emails with every time checked in code. Never sends. | 4 |
| `agents/task-cleanup.md` | Proposes a tidy task list with evidence. Changes nothing. | 4 |
| `agents/app-audit.md` | Tries to break your app before a stranger does. Changes nothing. | 4 |
| `skills/approval-gate/` | One yes, one exact thing: a pack, a six letter code, an expiry, and a check in code. | 5 |
| `skills/compare-to-winner/` | Judges work against one named winner, measured the same way. | 6 |
| `agents/fresh-eyes-reviewer.md` | Reviews work it did not write and returns findings worst first. | 7 |
| `fresh-chat-brief.md` | A one screen brief for moving a long chat into a fresh one. | 8 |
| `agents/map-desk.md` | Answers "which agent fits" and "where does X live" from your map. | 9 |

Helper scripts, standard library Python only: `skills/approval-gate/approval.py`, `skills/compare-to-winner/compare.py`, `tools/tz_check.py` (time zones for the meeting drafter) and `tools/build_map.py` (the map). Their tests are in `tests/`; run them from this folder with `python3 -m unittest discover -s tests -v`.

Examples, with invented content to show the format: `skills/approval-gate/example/email-pack.json` (a pack for one email) and `skills/compare-to-winner/example-email/` (numbers, rules and judged points for comparing an email with one that got a reply).

Not included: a usage counter. Chapter 8 explains how I count mine; the log format it reads is not something a starter script should depend on.

**Needs:** Claude Code, and Python 3.9 or newer (check with `python3 --version`). The quick start commands are for a macOS or Linux shell. On Windows, copy the files by hand, run the scripts with `py` instead of `python3`, and install time zone data once for the time check: `py -m pip install tzdata`.

## What was tested, and what was not
- **Tested by hand (9 December 2026, macOS, Python 3.9.6 and 3.15.2):** the 59 tests in `tests/`, and quick start steps 1, 2 and 4 to 6 below, run in a throwaway home folder (step 3 is filling in your own details, so there was nothing to run). For the approval gate the tests cover: the right reply approved once; a wrong code, a changed pack, an expired pack and a pack `make` never issued, each refused; a second check of the same pack refused, also after copying it to a new name or another folder; four checks of the same pack at the same moment, of which exactly one passes; a check that waits while another holds the ledger lock; a deleted ledger, which approves nothing; and replies with a condition, a change or a question in them, all refused, such as `yes, code ABCDEF. Actually cancel that.` and `Yes? code ABCDEF`. A reply holding quote marks and `$(...)` is read from a file without running anything.
- **Run by a workflow, not by hand:** the repository's GitHub workflow runs the same tests on macOS, Linux and Windows, with Python 3.9 and 3.13. Linux and Windows were not tested by hand; the repository's Actions page shows the latest result.
- **Not tested:** step 7, and every agent and skill inside a live Claude Code chat. The agent files follow Claude Code's documented format, but none of them has been run in a clean setup. Try each one on a small real case before you rely on it, and read what it wrote.

## Quick start (about 10 minutes)

Open a terminal in the folder that holds this README.

**1. Copy the files (1 minute).** The `-n` flag never overwrites a file you already have with the same name. On some Linux systems `cp -n` prints a warning or an error when it skips a file; that is harmless.
```
mkdir -p ~/.claude/agents ~/.claude/skills ~/assistant/tools ~/assistant/drafts ~/assistant/notes ~/assistant/pending
cp -n agents/*.md ~/.claude/agents/
cp -Rn skills/approval-gate skills/compare-to-winner ~/.claude/skills/
cp -n tools/*.py ~/assistant/tools/
cp -n fresh-chat-brief.md ~/assistant/
```

**2. Your instructions file (2 minutes).** If you have no `~/.claude/CLAUDE.md` yet, copy the starter: `cp -n CLAUDE.md ~/.claude/CLAUDE.md`. If you already have one, do not replace it: paste in the sections you want. Then fill in the `<...>` fields.

**3. The front desk (1 minute).** Open `~/.claude/agents/front-desk.md` and fill in its Setup section: your name, areas and time zone. Do the same for the meeting drafter and the inbox reader when you are ready to use them.

**4. Try the approval gate (2 minutes).**
```
cd ~/assistant/pending
printf '{"action":"send_email","to":"friend@example.com","subject":"Test","body":"Hello."}\n' > test.json
python3 -I ~/.claude/skills/approval-gate/approval.py make test.json --valid-hours 1
python3 -I ~/.claude/skills/approval-gate/approval.py check test.json --words "yes, code ABCDEF"
```
The check is refused, because ABCDEF is not the code. Try the code that `make` printed with a condition added, for example `--words "yes, code <CODE>, but only after 5"`: refused, because only the exact reply `yes, code <CODE>` counts. Now run it with exactly that reply, and it is approved. Run that same check a second time: refused, because an approval is used up the moment it is given. Copy the pack with `cp test.json copy.json` and check the copy: refused too, because there is one ledger for all packs (`~/.approval-gate/ledger.jsonl`), keyed by what is in a pack, not its file name. Now change one letter of the subject in `test.json` and run the check again: refused, because the pack changed. That is the whole idea of chapter 5.

Typing `--words` by hand is fine for this test. Agents pass the reply in a file instead (`--words-file`), as the skill explains, so quote marks or `$(...)` in a reply can never break or run a command.

**5. Try the time check (1 minute).** Put in your own zone and someone else's:
```
python3 -I ~/assistant/tools/tz_check.py --me Europe/London --them America/New_York --at "2026-12-01 15:00" --at "2026-12-01 10:00"
```
The second time is 5:00 AM in New York, so it is marked NO and the script exits with a warning. Each line also prints an email line with the weekday and date on their side.

**6. Build your map (1 minute).**
```
python3 -I ~/assistant/tools/build_map.py --tools ~/assistant/tools --out ~/assistant/MAP.md
```
Open `~/assistant/MAP.md`. Its Flags section lists any agent with no model line.

**7. Use it (2 minutes).** Start a new Claude Code chat, so it picks up the new files, and type: "remind me to call the bank tomorrow at 10". Then "what is due this week". Then "done with the bank call". Open `~/assistant/tasks.md` and `~/assistant/done-log.md` to see what the desk wrote.

## Making the gate hold
The approval gate is a skill: instructions plus a checking script. An agent that follows it stops and asks. But nothing in these files stops a tool that sends on its own, and the agent is the one that hands your words to the script. Until you connect the gate to the way things actually get sent on your computer, treat it as a strong habit, not a lock.

Three ways to make it hold, strongest last. Check the current Claude Code documentation for the exact settings, because they change.
- **Deny rules.** Claude Code's settings let you block tools and commands outright. Block the commands and connector tools that send, post, pay or delete, so no chat can use them at all, and do those things yourself.
- **A hook.** Claude Code can run a small script of yours before a tool is used, and that script can block the call. A hook can refuse any sending command unless `approval.py status <pack>` exits 0, which it does only when the one ledger shows that exact pack approved and not yet done. The ledger is keyed by the pack's contents, so renaming or copying a pack does not get it past the hook, and once `record` marks it done, the same pack cannot go out twice.
- **A send tool that checks for itself.** Write your own small send script that reads the pack, calls `approval.py check` with your reply file, sends only on APPROVED (exit 0), and runs `approval.py record` after. Then make it the only route out, with the deny rules above.

Agents with the shell (`Bash`) in their tool list can run commands their rules forbid. The rules and the tool list are fences, not walls; the deny rules and the hook are what make them walls.

## Models
- `front-desk`, `task-cleanup` and `map-desk` use `haiku`: small jobs.
- `inbox-reader` and `meeting-drafter` use `sonnet`.
- `fresh-eyes-reviewer` and `app-audit` use `opus`: a review is where a stronger model pays.

Change any `model:` line to fit your plan. Keep one on every agent, so none quietly runs on your biggest model.

## Make them yours
- Edit the list of actions that need your yes, in `CLAUDE.md` and `approval-gate/SKILL.md`.
- Replace the `<...>` fields and the example rules with your own words.
- Keep each agent to one job. When you want it to do a second job, write a second agent.
- Keep a dated backup copy before you edit an agent.
- Rebuild the map after every change.

## Credit
The guide describes, but does not include, the open source chief of staff command line tool at github.com/cmills-dev/chief-of-staff, which my own setup uses for tasks, decisions and evidence. Its page states its licence; read it there. The front desk here works without it, from a plain task file.
