# Chapter 1. One job per agent

I run ten everyday agents. They are built to stop and ask before anything goes out, and only one of them is set up to send anything at all.

They are not clever. Each one does a single job and nothing else. One reads my inbox and drafts replies. One files my tasks. One writes meeting emails and checks the time zones in code. Two more do research and prep work that fits only my own week. One packs my videos for three platforms, and another checks those videos before they get that far. One audits my apps before anyone else touches them, one sorts out my task list when it gets long, and one keeps a map of where everything lives.

This chapter is about why I split the work that way, and how you can decide where your own lines go.

## Why one big assistant gets confused

The obvious setup is one assistant that does everything. You open a chat, tell it about your life, and ask it to handle your mail, your calendar, your tasks and your writing. It is where most people start.

It goes wrong in quiet ways. The instructions for mail sit next to the instructions for posting, so a rule written for one leaks into the other. The chat grows long, and the assistant starts to lose the early parts. It has every tool, so a job that should only read can also write, send or delete. And when something goes wrong, you cannot tell which part of a long set of instructions caused it.

None of this is dramatic. That is the problem. A big assistant fails a little, often, in ways that look finished.

## What a single job agent fixes

An agent with one job has a short file you can read in two minutes. When it does something odd, the cause is in that file, not in a history of a hundred other jobs.

It gets only the tools its job needs. My inbox agent can read mail and write a draft as text. It has no send command set up, and its rules forbid sending, archiving and deleting. It does have a shell, which could in principle do more, so the tool list is only one of the fences. Chapter 4 covers the others.

It runs on a model that fits the job. My task desk runs on the smallest model, because filing a task takes seconds and needs no deep thought. My reviewers run on bigger ones, because finding what is wrong is where a stronger model earns its cost.

It starts fresh. When a chat calls a helper agent, the helper gets its own short brief, does the job, and hands back a report. It does not carry my whole long conversation into a job that needs one line of it.

And it is easy to check. One small job is easy to check. One agent doing everything is not. That sentence is the whole argument of this guide in one line.

## The shape of my team

Looking at my ten from a distance, they fall into five kinds. You will probably need the same kinds, even if your jobs are different.

**A front desk.** One agent that takes the small requests from any chat: add a task, mark something done, what is due this week. It means no other chat has to load my whole setup just to file a reminder. Chapter 3 covers it.

**Readers.** Agents that read and report and change nothing: the inbox reader, the task clean up, the app audit, the map desk. Their worst mistake is a bad report, which I can throw away. Chapter 4.

**Drafters.** Agents that write something for me to send myself: reply drafts, meeting emails, prep notes. They hand me text. I decide what happens to it.

**Gates.** Agents whose job is to say no: the video check that compares each film with a real winner, the reviewer that attacks work it did not write. They never fix anything themselves. Chapters 6 and 7.

**One agent that acts.** Out of the ten, only the posting agent is set up to send anything into the world, and it is built to do that only after my yes on the exact post, with a code. It has the strictest rules of all of them. Chapter 5.

Notice how the risk is spread. Nine agents are told never to act on the world and have no send command set up, so their usual worst case is a bad report or a bad file. The one that can act is fenced harder than all the others put together.

## How to find your own lines

Start from the work, not from the agents. Write down the jobs you would hand to a capable assistant this week. Then sort each one by two questions.

**What is the verb?** Reading, drafting, checking and acting are different jobs, even on the same subject. "Handle my email" is four jobs: read the inbox, draft replies, check the drafts against my rules, and send. The first three can live in one or two agents. The fourth should not live in any of them.

**What can go wrong, and can it be undone?** If the worst case is a bad draft, the agent can work freely. If the worst case is a message to the wrong person or a post at the wrong time, it goes behind the approval gate, and it gets its own agent with its own rules.

Then apply one test to every agent you sketch: can you describe its job in one sentence without the word "and"? "Reads my inbox and tells me what needs a reply" is fine; the second half is the report, not a second job. "Reads my inbox and replies to the easy ones" is two jobs, and the second one acts.

## When not to make an agent

Not everything needs one.

A job you do once is a chat, not an agent. Write the agent when you notice you are giving the same instructions for the third time.

A method you use inside other work is often better as a skill than as an agent. A skill is a set of instructions, sometimes with a script, that loads into the chat that needs it. My script writing method is a skill, because it runs inside a bigger job. The approval gate in the starter files is a skill, because any agent that acts can use it. An agent is for a job you can hand off whole and get a report back. Chapter 2 goes into the difference.

And a job that changes every time, where the judgement is the work, may be better in your own hands for now. Agents are good at the parts of a job that repeat.

## Telling every chat about the team

Agents only help if your chats use them. I keep one short file that loads into every chat I open. It says who I am, how I like things written, and lists the everyday agents with the phrases that should trigger each one: "remind me" or "what is due" goes to the front desk, "check my mail" goes to the inbox reader, and so on.

Two lines in that file matter more than the rest. The first tells every chat to use the agents for that work instead of doing it inline. The second tells it to pass the agent my exact words, not a summary. An agent that receives "the owner wants a reminder" has to guess what I meant. An agent that receives what I actually typed does not.

The starter files include a version of that file, `CLAUDE.md`, with the agent list left for you to fill in.

## What it costs

More files. Ten agents is ten files to keep up to date, and when a rule changes, it may need changing in several of them. I keep dated backup copies before I edit an agent, and Chapter 9 covers the map that keeps track of them all.

It also takes some discipline at the start, because one big assistant feels faster for the first week. It stops feeling faster the first time it does the wrong thing with the wrong tool and you cannot tell why.

## Checklist
- I have written down the jobs I want to hand off, each with its verb: read, draft, check or act.
- Every job that acts on the world is separate from the jobs that read and draft.
- Each agent's job fits in one sentence without "and".
- Each agent has only the tools its job needs, and a model that fits the job.
- Methods used inside other work are skills, not agents.
- One short file, loaded into every chat, lists the agents, their trigger phrases, and the rule to pass them my exact words.
- I keep a backup copy before I change an agent.
