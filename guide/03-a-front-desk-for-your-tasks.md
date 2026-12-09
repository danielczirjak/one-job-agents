# Chapter 3. A front desk for your tasks

Tasks arrive from everywhere. A thought in the middle of a coding session. A deadline mentioned in an email the inbox reader just summarised. A follow up an agent suggests at the end of a report. If each of those lands in a different chat, none of them lands anywhere.

So the first agent I would build again, before any of the clever ones, is a front desk: one small agent that any chat can call to file a task, close one, mark one as stuck, or answer "what is due this week". Mine runs on the smallest model there is, because the job takes seconds.

## Why a desk, and not just a list

You could tell every chat to edit your task file directly. I tried to avoid that for three reasons.

First, size. My full chief of staff setup has a lot of rules about calendars, mail, deadlines and posting. A chat that only needs to file a reminder should not have to load all of that. The desk carries just enough to do its one job, so the calling chat hands it the request and gets a two line answer back.

Second, consistency. If ten chats edit a task file, you get ten slightly different formats. The desk writes every task the same way, which is what makes the list readable later and lets other agents, like the clean up agent in Chapter 4, sort it.

Third, control. The desk has rules about whose words count, and those rules live in one place.

## Whose words count

This is the rule that took me longest to get right: **a task goes on my list only because I asked for it.**

Agents are generous with suggestions. At the end of a report, an agent will often say "you should follow up with them on Thursday". That may be a good idea. It is not my decision yet.

So my desk works in two steps. When the calling chat passes my own words, "remind me to send the form on Thursday at ten", the desk files the task and makes it live. When the request sounds like the calling chat's suggestion rather than mine, the desk files it as a draft and says it is waiting for my yes. A draft does not show up in "what is due" until I promote it.

The calling chat is told to pass my exact words for the same reason. "The owner wants a reminder about the form" leaves the desk guessing at the date, the time and which form. What I actually typed does not.

## The shape of a task

Every task line on my list has the same parts:

- **An area in brackets**, from a short fixed set. I use four: main work, career, side projects and personal. Yours will differ. Four or five is enough; more and you will spend time deciding where things go.
- **What to do**, starting with a verb.
- **The due date and time in the title itself**, as `(due YYYY-MM-DD HH:MM)`. Putting the date in the title means every view of the list shows it, even a plain text file on a phone. If I give no date, the desk leaves it out and tells me, rather than inventing one.
- **An id**, so other agents and I can refer to one task without ambiguity.

The desk works out the date from my words and today's date. "Thursday" said on a Friday means next Thursday, and a good desk says which date it chose.

## Before filing: check it is not there already

The first step of the "add" job is to read the list and look for the same task. If it is already there, the desk says so and stops. This one check removes most of the clutter a task list collects when several chats feed it. Without it, the same reminder gets filed three times by three chats that each noticed it.

## Done needs evidence

When I say "done with the form", the desk does two things. It writes one line to a dated confirmations file: the date, the time, and my words. Then it closes the task and points it at that line as the evidence.

That sounds like bureaucracy for a to do list. It pays off later. When I ask "did I actually send that?", there is a line with my own words and a time. And when the clean up agent reviews old tasks, it can tell the difference between "the owner said this was done" and "this looks done because the date passed".

The rule underneath: only I confirm that something is done. Other agents may say "looks done" and show why. They never close the task themselves.

## Stuck is a state, not a failure

"I can't do that until they send the file" is useful information. The desk moves the task to blocked with two notes: why it is stuck, and what would unblock it. A blocked task stays visible, so it does not get lost, but it stops nagging me about a date I cannot meet.

## Reminders that actually ring

A task with a time on it needs to reach me at that time. I learned the hard way that a message I send to myself does not ring my phone. It arrives quietly, already marked as read.

So when I give a clock time, the desk also puts an event in my calendar at that time with an alert, and the calendar is what rings. For alerts the system sends on its own, the event now starts a few minutes ahead with two alarms, after a single alert once failed to ring.

Your phone may behave differently. Test it once: set a reminder for two minutes from now, put the phone down, and see whether it rings.

## What is due

"What is due" and "what is on this week" are the questions I ask the desk most. It lists open tasks by date and merges in the calendar, with times first, so meetings and deadlines sit in one view. Overdue items go in their own short list at the end, not at the top, because the top of the answer should be what I can still act on today.

## The tool underneath mine

My own desk sits on top of an open source chief of staff command line tool, published at github.com/cmills-dev/chief-of-staff. Its own page describes it as keeping tasks, decisions and evidence in a hidden folder inside a project, with no network or model calls of its own, and marking a task as confirmed only when told that the owner gave the instruction. It also offers protected decisions, email drafts that it saves but never sends, and an attention report. Its page states its licence; check that, and those details, there, because they can change. I use it every day. It is not included with this guide, and it is not mine to include; if you want it, get it from its own page and read its licence there.

The front desk in the starter files does not need it. It works from one plain text task file with three sections: open, blocked and proposed. You can read and edit that file yourself in any editor, which is a good property for something this central to your week.

## Setting it up

1. Copy `front-desk.md` into your agents folder.
2. Fill in its setup section: your name, the folder for the task file, your areas, your time zone.
3. Add a line for it in the file that loads into every chat, with the phrases that should reach it: "remind me", "put this on my list", "I finished", "what is due".
4. If you have a way to create calendar events with an alert from the command line, add it to the reminder step. If not, the desk says "no phone reminder set" every time, so you never assume one exists.
5. Test it from a fresh chat: file a task with a date, ask what is due, mark it done, and look at the files it wrote.

## Checklist
- One agent files, closes and blocks tasks; other chats call it rather than editing the list.
- Only the owner's own words make a task live; suggestions from agents are drafts.
- Every task has an area, a verb, a due date in the title and an id.
- The desk checks for duplicates before filing.
- Done means a dated line with the owner's words; other agents can only say "looks done".
- Blocked tasks record why and what would unblock them.
- Reminders at a time ring through something that actually rings, tested once.
- "What is due" puts what I can act on today at the top.
