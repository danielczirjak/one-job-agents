# Chapter 10. Putting it together

The earlier chapters each took one piece. This one puts them back together: what a normal day looks like with the whole system running, what still goes wrong, and how to add the next agent when you are ready.

## A normal day

**08:00, the morning brief.** A scheduled job on my computer opens a terminal and runs Claude without a chat window, with one prompt file. It reads all my calendars, my inboxes and my task list, and writes one page into a folder my phone can read. A second, spoken version is read aloud on my phone by a shortcut. The brief does some of the prep work too: a one page prep for what is due next, and reply drafts for mail that needs me. It drafts replies; it sends none of them.

**During the day, a chief of staff chat.** I keep one chat for personal admin, work and planning, which I can reach from my phone. I often talk to it by voice, so it expects run on sentences and typos. It hands small jobs to the agents: the front desk for tasks, the inbox reader when I ask whether someone replied, the meeting drafter when I want a call with someone.

**A watcher, every five minutes.** A small script checks for three things: a task due within the hour, a deadline within the hour that is not yet handed in, and a call starting within fifteen minutes. When it finds one, it puts an event with an alert in my calendar, because, as Chapter 3 says, a message to myself does not ring my phone.

**Video work, behind the gates.** For a short video, the loop runs in order: the account's numbers are read first; an idea and a script, modelled on a named winning reel; the script gate; picture and voice; sound; the film gate against the winner; a copy to my phone for a listen; then a pack with its code. Nothing is posted until I reply yes with that code. A runner sends approved posts at their time and reads back each result. Two days later, the numbers come back into the same file the next script starts from.

**22:00, the evening report.** The same job as the morning, looking at what happened and what is due tomorrow.

**End of the working day, a handover.** If a working chat has grown long, it writes a short handover brief, and tomorrow starts fresh from that file.

Written out like that, it sounds like a lot. In practice most of it is invisible. What I see is one page in the morning, a few short reports during the day, a handful of yes or no questions, and an alert when something is about to slip.

## What still goes wrong

The system is not finished, and it would be dishonest to sell it as if it were. Here are real failures from my own logs, and what each one changed.

**The morning brief failed because the computer had no internet.** One morning the brief failed to build: the step that calls the model could not reach the server. Now that step retries up to three more times, two minutes apart, and if it still fails, the alert says "failed to build" instead of "ready". The lesson is wider than the fix: an alert must say what actually happened, not what was supposed to happen.

**A messaging app renamed a conversation overnight.** A script that found one conversation by its display name lost it the next morning, because the app had changed the name. It now finds the conversation by a stable id that does not change, and it refuses to send at all if it cannot find it, rather than trying again and risking the same message going out three times.

**Two agents edited the same file minutes apart.** Another process rewrote a shared document about three minutes before my own write, answering the same feedback and reaching the opposite conclusion. A straight overwrite would have thrown its reasoning away without anyone knowing. The rule now: check the file's modified time before writing, merge rather than replace when another version has landed, give the two versions different names, keep a dated backup, and say plainly that a parallel version existed.

**A connection was missing one permission.** The step that reads a platform's numbers back was refused, because the access I had granted did not include reading statistics. No agent can fix that, and none should: connecting accounts and granting permissions is my job, and agents never handle the keys. The agent's part was to say exactly which permission was missing and which command I need to run.

**The ones you have already read.** A checklist that ranked my films backwards, in Chapter 6. A render that said done and was stuck at 99 percent, and a sound check that passed a clipped word, also in Chapter 6. Six approvals that went void when the post times moved, so nothing went out on them, in Chapter 5. Long chats and helper models, in Chapter 8.

Every one of these was found because something reported honestly that it had failed, or because I counted. That is the part to copy: not a system that never fails, but one that tells you when it does.

## Adding your next agent

When you notice you are giving the same instructions for the third time, it is time for a new agent. The steps:

1. **Write the job in one sentence**, without "and". If it acts on the world, decide now that it goes through the approval gate.
2. **Write the description** with the phrases you actually say, what to pass in, and what it never does.
3. **Choose the tools**, as few as the job allows, and **set the model** for the job.
4. **Write the standing rules first**: what it never does, where instructions come from, no guessing.
5. **List the commands it should reuse**, and tell it not to write new scripts. Check the map for tools that already exist.
6. **Write the steps**, each job starting with a check, and say what to do when a request does not fit.
7. **Fix the report shape** and its length.
8. **Add it to your global instructions file** with its trigger phrases, and rebuild the map.
9. **Test it on one real case** from a fresh chat, and read every file it wrote.
10. **Keep it read only** until you have read enough of its reports to trust it.

## A first week

If you are starting from nothing, this is the order I would build in, knowing what I know now. It is a suggestion, not a schedule.

- **Day 1.** Write your global instructions file: who you are, how you write, your list of actions that cannot be taken back. Install the front desk and file a few real tasks through it.
- **Day 2.** Install the approval gate and try it on a test pack until the refusals make sense to you. Then decide how you will wire it to the way things get sent, as Chapter 5 describes.
- **Day 3.** Add the inbox reader, read only. Read its reports for a few days before trusting its drafts.
- **Day 4.** Add the fresh eyes reviewer, and use it once on something you built.
- **Day 5.** Count your usage once, by chat, model and helper, and set a model on every agent. No counter comes with the guide; Chapter 8 says what to add up.
- **Day 6.** Build the map and add the map desk.
- **Day 7.** Read every agent file again, cut what is not used, and write down what surprised you.

## What I would tell myself on day one

Start with agents that only read. Write down the short list of things that cannot be undone before you build anything that could do them. Make every yes about one exact thing. Check work against something that worked, not against a list of what good should look like. Never let the writer review itself. Count your usage once, early. And keep a map, because the setup will grow faster than your memory of it.

None of this needs to be clever. It needs to be small, honest and checked.

## Checklist
- My day has a brief, a desk, a watcher and a handover, and I see reports, not process.
- Every failure alert says what actually happened.
- Scripts find things by stable ids, and refuse rather than retry blindly.
- Shared files are checked for newer versions before writing, merged, and backed up.
- Accounts, permissions and keys stay mine; agents say exactly what I need to do.
- New agents follow the ten steps and start read only.
- I build in the order of the first week, or in my own order, on purpose.
