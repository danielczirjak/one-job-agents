# One Job Agents

A small AI team in Claude Code that drafts, checks, and is built to stop and ask for your yes. A free guide and starter files.

[![tests](https://github.com/danielczirjak/one-job-agents/actions/workflows/test.yml/badge.svg)](https://github.com/danielczirjak/one-job-agents/actions/workflows/test.yml)

## What it is

Most AI assistants are one big helper that tries to do everything. This is a different setup: a small team of Claude Code agents, each with one job. Most of them only read and report. Some draft. Anything that cannot be taken back (sending, posting, paying, deleting) waits for one yes, with a code, on one exact version of the action.

- **The guide:** ten chapters in plain English, each ending in a checklist. Read it as a PDF, [`One-Job-Agents.pdf`](One-Job-Agents.pdf) (47 pages), or chapter by chapter in [`guide/`](guide/). It is built from the setup I use every day for my admin and for posting short videos, including what went wrong and what I changed after.
- **The starter files,** in [`starter-files/`](starter-files/): seven agents, two skills and two templates in Claude Code's own format, four small Python scripts (standard library only) with tests, and two example folders.

The numbers in the guide are counts from my own logs, each with the date it was counted. Nothing here promises views, income or hours saved.

| Chapter | |
|---|---|
| 1 | [One job per agent](guide/01-one-job-per-agent.md) |
| 2 | [Anatomy of an agent file](guide/02-anatomy-of-an-agent-file.md) |
| 3 | [A front desk for your tasks](guide/03-a-front-desk-for-your-tasks.md) |
| 4 | [Read only by default](guide/04-read-only-by-default.md) |
| 5 | [One yes, one exact thing](guide/05-one-yes-one-exact-thing.md) |
| 6 | [Check against something that worked](guide/06-check-against-something-that-worked.md) |
| 7 | [The writer never checks its own work](guide/07-the-writer-never-checks-its-own-work.md) |
| 8 | [Where your usage goes](guide/08-where-your-usage-goes.md) |
| 9 | [One map of everything](guide/09-one-map-of-everything.md) |
| 10 | [Putting it together](guide/10-putting-it-together.md) |

## Who it is for

People who use Claude Code, or are about to, and want agents that read, draft and check for them, and that stop and ask before they act. Solo founders and one person teams who run their own admin, write a lot of email or post content will get the most from it.

Not for anyone looking for a finished app, live support, or a course.

## Quick start (about 10 minutes)

You need Claude Code and Python 3.9 or newer (`python3 --version`). The commands below are for a macOS or Linux shell. On Windows, copy the files by hand, use `py` instead of `python3`, and install time zone data once with `py -m pip install tzdata`.

**1. Get the files and copy them into place (2 minutes).** The `-n` flag never overwrites a file you already have. On some Linux systems `cp -n` prints a warning or an error when it skips a file; that is harmless.
```
git clone https://github.com/danielczirjak/one-job-agents.git
cd one-job-agents/starter-files
mkdir -p ~/.claude/agents ~/.claude/skills ~/assistant/tools ~/assistant/drafts ~/assistant/notes ~/assistant/pending
cp -n agents/*.md ~/.claude/agents/
cp -Rn skills/approval-gate skills/compare-to-winner ~/.claude/skills/
cp -n tools/*.py ~/assistant/tools/
cp -n fresh-chat-brief.md ~/assistant/
```

**2. Your instructions file (2 minutes).** If you have no `~/.claude/CLAUDE.md`, run `cp -n CLAUDE.md ~/.claude/CLAUDE.md`. If you have one, paste in only the sections you want. Fill in the `<...>` fields, then the Setup section of `~/.claude/agents/front-desk.md`.

**3. Try the approval gate (3 minutes).**
```
cd ~/assistant/pending
printf '{"action":"send_email","to":"friend@example.com","subject":"Test","body":"Hello."}\n' > test.json
python3 -I ~/.claude/skills/approval-gate/approval.py make test.json --valid-hours 1
python3 -I ~/.claude/skills/approval-gate/approval.py check test.json --words "yes, code ABCDEF"
```
Refused: ABCDEF is not the code. Run the check with the code `make` printed and a condition added (`"yes, code <CODE>, but only after 5"`): refused, because only the exact reply `yes, code <CODE>` counts. Run it with exactly that reply: approved. Run it again, or on a copy of the pack under a new name: refused, because the approval is used up. Change one letter in `test.json`: refused, because the pack changed.

**4. Try the time check and build your map (2 minutes).**
```
python3 -I ~/assistant/tools/tz_check.py --me Europe/London --them America/New_York --at "2026-12-01 15:00" --at "2026-12-01 10:00"
python3 -I ~/assistant/tools/build_map.py --tools ~/assistant/tools --out ~/assistant/MAP.md
```
The second time is 5:00 AM in New York, so it is marked NO.

**5. Use it (1 minute).** Start a new Claude Code chat and type "remind me to call the bank tomorrow at 10", then "what is due this week", then "done with the bank call". Open `~/assistant/tasks.md` and `~/assistant/done-log.md` to see what the front desk wrote.

[`starter-files/README.md`](starter-files/README.md) has every step in more detail, what each file does, and how to make the approval gate hold.

To run the scripts' tests: `cd starter-files && python3 -m unittest discover -s tests -v`.

## What was tested, and what was not

- **Tested by hand (9 December 2026, macOS, Python 3.9.6 and 3.15.2):** the 59 tests in `starter-files/tests/`, and the quick start commands for copying the files, the approval gate, the time check and the map, run in a throwaway home folder. The gate's tests include replies with a condition, a change or a question in them (all refused), a pack copied to a new name (refused after the first approval), four checks of the same pack at the same moment (exactly one passes), and a deleted ledger (approves nothing).
- **Run by a workflow, not by hand:** the GitHub workflow in `.github/workflows/test.yml` runs the same tests on macOS, Linux and Windows, with Python 3.9 and 3.13. The badge at the top and the Actions page show its latest result.
- **Not tested:** the agents and skills inside a live Claude Code chat. They follow Claude Code's documented format, but none has been run in a clean setup. Try each one on a small real case before you rely on it, and read what it wrote.

## The approval gate is a habit until you wire it in

The gate stops an agent that follows it. It cannot stop a tool that sends on its own, or an agent that never runs the check. Until you connect it to the way things leave your computer, with deny rules, a hook or a send script of your own, treat it as a strong habit, not a lock. Chapter 5 and the starter README show three ways to do that.

## Licences

- **Starter files and scripts** (`starter-files/`): MIT License, see [`LICENSE`](LICENSE).
- **Guide text** (`guide/`) **and the PDF:** Creative Commons Attribution 4.0 (CC BY 4.0), see [`LICENSE-GUIDE`](LICENSE-GUIDE).

Everything here is provided as is, with no warranty of any kind. Read each file before you rely on it, and test it on something small first.

## How it was made

Written with AI agents, from my own files and logs.

## Independent

Not affiliated with or endorsed by Anthropic. Claude and Claude Code are trademarks of Anthropic.

## Credit

Chapter 3 describes, but this repository does not include, the open source chief of staff command line tool at [github.com/cmills-dev/chief-of-staff](https://github.com/cmills-dev/chief-of-staff). Its page states its licence; read it there. The front desk here works without it, from a plain task file.

Copyright (c) 2026 Daniel Czirjak.
