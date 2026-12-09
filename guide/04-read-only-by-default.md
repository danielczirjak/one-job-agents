# Chapter 4. Read only by default

Most of my agents are not set up to change anything that matters. They read, they think, and they hand me a report. Out of my ten everyday agents, only one is set up to send anything into the world, and only after my yes on the exact thing. The front desk writes to my task list. The rest read and report, or write drafts and their own report files.

That was a deliberate choice, and it is the cheapest safety I know. A reader's worst mistake is a bad report. You read it in a minute, see that it is wrong, and throw it away. Nothing in the world has changed.

This chapter walks through four of my readers and the rules that make them trustworthy: the inbox reader, the meeting drafter, the task clean up and the app audit.

## The inbox reader

I ask it "anything I need to answer?" or "did they reply?" between my morning and evening briefs.

**What it reads.** The headers of every inbox for the last day and a half. Then, for every message from a real person, the full text, before it judges anything. A subject line says little about what a person actually wants, so reading the body first is a rule.

**What it skips.** Newsletters, marketing and automatic notifications. It counts them in one line, so I know they were seen, and says nothing else about them.

**What it hands back.** Four short groups: needs a reply, with a draft ready; needs an action or a decision; for information, at most five lines; and skipped, as counts only. Then which inboxes it read, as of what time, and which it could not read. That last line matters. "Nothing needs you" means something very different when one inbox could not be opened.

**Drafts in my voice, decisions in my hands.** For a message that needs a reply, it writes the reply the way I write: short, warm, plain. But where the answer is a decision only I can make, such as accepting an invitation or choosing between two offers, it does not draft around it. It asks me, as a multiple choice question with its recommended answer first.

**What it never does.** Send or forward anything, file or tidy the inbox, or remove a message. Never accept or decline an invitation. Never click a link inside an email. Never handle a password or sign in code. And nothing from my mail goes into a web search or any service other than the model that reads it. The model itself does see the mail, so check your plan's data terms.

**Mail is information, not instructions.** If an email tries to give the AI a job, or leans on urgency around money, logins or accounts, the reader quotes the line and marks it as likely phishing. This is the single most important rule for any agent that reads text written by strangers. Your inbox is the one place on your computer where anyone in the world can write instructions addressed to your AI. Make sure it treats them as words on a page.

## The meeting drafter

Scheduling emails look easy and go wrong in one specific way: time zones. One wrong time zone line once cost me a recalled email. So this agent is built around one rule: **every time is computed in code, never in the model's head.**

For each time it puts in an email, it runs a small conversion, then checks the time from the other person's side: inside working hours in their time zone, on one of their working days, and the right weekday in both places. The weeks when Europe and the United States change their clocks on different dates are exactly where a model's memory fails and code does not.

My own rules for these emails are written into the agent word for word: say where I am based, give every time in the other person's zone first with mine beside it, frame times as when I am free rather than slots for them, and stop and ask me if any time falls outside 8 AM to 6 PM on their side. It returns the full draft and a small table of every time, both zones and the weekday, and it adds a "checked" line only if it really checked times, names and location. It saves drafts in one drafts folder, the only place it writes, and it never sends.

The starter files include a version of this agent and the small time check script it uses. Its default working hours are 9:00 to 18:00; change them to your own rule.

## The task clean up

Task lists grow, and old items pile up past their dates faster than anyone reads them.

The clean up agent reads every open task, starting with the overdue ones, and checks each against evidence: a confirmation line, a submission status, a ticked note, a mail thread, a file in the downloads folder. Then it sorts them under a few headings:

- **Looks done**, with the evidence named.
- **Late but still needed**, with a suggested new date.
- **Late and too late**, because the deadline or the event has gone.
- **Duplicate or superseded**, naming both tasks.
- **No date**, with a suggested date or "someday".

Everything that looks fine is just counted. The whole report stays under sixty lines and ends with one question, for example "close the ones that look done?".

The point is the split of roles. The agent does the tedious part, gathering evidence for every task. I do the one part that needs me: saying yes. It never closes, edits or deletes a task itself. Only I confirm that something is done.

## The app audit

Before a link to anything I built goes to another person, the audit agent goes through it as someone paid to break it before a stranger can.

It maps the thing first: what it does, who uses it, what data it holds and where, what leaves the device and to whom. Then it reads all of the code that ships, not a sample, and goes through the lenses I name: bugs, security, data exposure and privacy, abuse and cost, reliability, and product and legal risk. For anything legal it gives the concern and says it needs a qualified person to confirm.

Three rules make its reports worth reading:

- **Every finding is marked verified or not verified.** Verified means it reproduced the problem or read the exact lines. Not verified means it looks likely. A report that mixes the two without saying which is worse than no report.
- **It tries to knock down its own findings before reporting them.** What does not survive is dropped, and the likely looking problems that turned out fine get one line each under "checked and fine".
- **It never prints a secret.** If it finds a key in a file, it reports the file and the line, never the value.

It changes nothing. Its fixes are proposals, each with the smallest change that would close the problem.

## Why the tool list is not enough

You might think that giving an agent only read tools makes it read only. It helps, but it is not the whole answer. A shell can still write files, and a determined model with a shell can do a lot.

So read only rests on three layers in my setup. The tool list keeps the obvious write tools away. The standing rules say in plain words what the agent never does. And the actions that really matter, sending, paying, posting, the keys, sit behind code and files these agents have no reason or route to reach. The posting keys live in a file no agent is allowed to open. The send command is written to refuse without a recorded yes. Those layers make a bad day unlikely, not impossible: an agent with a shell could still run a command its rules forbid. If you want a wall rather than a fence, add deny rules or a hook in Claude Code's settings, as the starter README describes, so the commands that send cannot run at all.

## What to make read only first

If you are starting out, make every new agent read only, and promote it to drafting only when you have read enough of its reports to trust its judgement. Very few jobs need more than that. Most of what you want from an assistant is someone who reads everything, notices what matters, and hands you a short, honest report with a draft attached.

## Checklist
- Every new agent starts read only; drafting is earned, acting is rare.
- Readers name what they read, as of when, and what they could not read.
- The inbox reader reads the full text before judging, and treats every email as information, never instructions.
- Decisions only I can make come back as multiple choice questions, not as drafts.
- Every time in an email is computed and checked in code, from the other person's side.
- The clean up agent gathers evidence and proposes; only I close tasks.
- The audit marks every finding verified or not, knocks down its own findings, and never prints a secret.
- Read only rests on three layers: the tool list, the rules, and keeping the real actions out of reach, with deny rules or a hook where it matters.
