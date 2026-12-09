# Chapter 9. One map of everything

A setup like mine grows faster than you expect. In late November 2026, my agents folder held fifteen agents, my skills folder seventeen skills, and nearly thirty helper scripts could be run from any chat. Each one was added for a good reason. Together they are more than I can hold in my head, and far more than any single chat knows about.

That causes a quiet, expensive problem. A chat that does not know a tool exists will build it again. It writes a new script to convert a time zone when one already exists, or starts a research job that an agent already does better. The work gets done, so nobody notices, and the setup fills up with near copies of itself.

The fix is a map: one file that lists everything, where it lives and what it is for, that any chat can read when it needs to.

## What goes on the map

My map has one line for every agent, skill, helper script, project, memory folder and key instructions file. Each line says:

- the name, and for agents and skills, the model it runs on
- what it is for, in one sentence, taken from its own description
- where it lives
- how often it has been used, this week and in total, and when it was last used

It also keeps the links between them: which agent runs which script, which skill calls which tool. That answers the question "what breaks if I change this?", which is the question I most often have before editing anything.

At the top sits a short summary of where my usage goes, the same counts as Chapter 8, so the map doubles as the first place to look when usage climbs.

## Built by a script, not by hand

The most important thing about my map is that I do not write it. A script builds it from the files themselves and from the session logs on my computer. Run it again and the map is current.

A hand written list of tools is out of date the week after you write it, and an out of date map is worse than none, because chats trust it. A map built from the folders cannot list an agent that no longer exists or miss one you added yesterday. And because it reads the logs, it can say something a hand written list never could: what is actually used.

## What the map showed me

The usage column was the surprise. When I rebuilt the map on 24 November 2026, five of my fifteen agents had never run in the logs at all. Three were platform desks, set up to polish each platform's part of a post, while the main posting agent kept writing all three parts itself. One was a checker for whether every video reached every platform. And one was the map desk itself, the agent whose whole job is to answer questions from the map. I count it among my ten because every chat is told to use it. The logs say none had yet.

None of that is a disaster. But it is exactly what you would never see without counting. An unused agent still adds its description to the list every chat reads when choosing a helper, and it can mislead a chat into calling the wrong one. The map gives me a short list of agents to merge, fix or retire, with the evidence attached.

It also showed where usage concentrated. A handful of chats and one built in helper carried most of the cost, which is how I found the habits in Chapter 8.

## Read on demand

The map is long, and that is fine, because nothing loads it automatically.

There is a small set of files that load into every chat I open: my global instructions, and the instructions for the folder I am working in. Everything in them is read again on every reply, in every chat. So I keep them short. My global file says who I am, how I like things written, lists the everyday agents with their trigger phrases, and points to the map. It does not contain the map.

When a chat needs to find something, it reads the map then, or better, asks the map desk. That one rule keeps the starting size of every chat small while still letting any chat find anything.

## The map desk

The map desk is a small agent that answers four questions from the map and nothing else:

- **Where is my usage going?** Totals, main chats against helpers, the biggest chats and projects, and the largest single driver.
- **What can I close?** Chats left open and idle for more than a day, the longest first, with a flag on any past 200,000 tokens, since those are the ones worth continuing in a fresh chat with a brief. Closing them is my action; the desk only lists them.
- **Which agent or skill fits this job?** It matches the job against the one line descriptions and names one, with a sentence on why, and a runner up only if it is close.
- **Where does this live?** The path, what it is for, and what links to it.

It runs on the smallest model, reads only the map files, and changes nothing. Two of its rules are worth copying into any agent that reports numbers. Every number it gives is labelled: "measured" when it was counted, "estimate" when it was modelled, and the two are never mixed up. And if the map does not answer the question, it says so and names the file that would, rather than guessing.

## Building yours

The starter files include `build_map.py` and a map desk agent.

The script reads your agents folder and your skills folder, takes the name, model, tools and description from the top of each file, and writes one `MAP.md` with a line per agent and per skill, plus any scripts in a tools folder you name. Run it whenever you add or change something, or put it on a schedule.

What it does not do is count usage. My own map reads the session logs to get use counts and costs, and the format of those logs is not something I would ask you to depend on in a starter script. If you want usage on your map, add it once you have counted your usage the way Chapter 8 describes. Even without it, a map that lists every agent and skill with its model and one line description will already stop most of the rebuilding.

The starter map desk answers the questions a map without usage can answer: which agent or skill fits a job, where something lives, what uses it, and which agents have no model set. Then add one line to your global instructions file: where the map lives, and that chats should read it, or ask the map desk, before building a new tool.

## What it costs

One more script to run, and the discipline to keep descriptions honest, because the map is only as good as the one line each agent says about itself. A vague description makes a vague map. That is no bad thing: writing a one line description that a map can use is the same work as writing a description that a chat can choose by, which Chapter 2 asks for anyway.

## Checklist
- One map lists every agent, skill and helper script, with model, purpose, location and use.
- A script builds it from the files, so it is current every time I run it.
- The map is read on demand; only a short instructions file loads into every chat, and it points to the map.
- Chats check the map before building a new tool.
- A small read only desk answers from the map, and says "measured" or "estimate".
- I look at what is never used, and merge, fix or retire it.
