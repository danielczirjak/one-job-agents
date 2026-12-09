# Chapter 8. Where your usage goes

Long chats with AI feel free. They are not.

When I counted on 19 November 2026, 33 of my chats had used 73 percent of my usage. That was out of 352 chats since early October, and all 33 had grown past 400,000 tokens. About a tenth of my chats, nearly three quarters of the cost. Counted again on 24 November 2026, it was 39 chats out of 387, and still 73 percent.

This chapter is about how I found that out, the four habits that drove most of it, and what I changed. Every number here comes from my own logs, counted on the date given. Your numbers will differ. The habits probably will not.

## How I counted

A small script reads the session logs Claude Code keeps on my computer. For every request it takes the four kinds of tokens the log records: input, output, writing to the cache and reading from the cache. It prices each kind at the published list price and adds them up per chat, per model and per helper agent.

I am on a subscription, so those figures are not a bill. They rank where my usage goes. How a subscription's limits weigh each kind of token is not published, so treat the shares as a guide, not an exact measure of your plan. That is also why this chapter gives shares and never dollar amounts. When I checked the script against the running cost Claude Code itself writes into some logs, 12 of the 20 chats I could check agreed within 5 percent, and the others differed for reasons visible in the logs, such as a chat that had been resumed.

If you want to know where your own usage goes, counting it once is worth an afternoon. Everything below came out of that one count. My counting script is not included with this guide: it reads Claude Code's own log files, and their format is not something I would ask you to depend on. The four kinds of tokens above are what to add up.

## Habit 1: letting chats grow long

Here is the catch with a long chat: every reply reads the whole chat again.

The model has no memory between replies. Each time you send a message, the entire conversation so far is sent with it. A cache, a short lived store of what the model has already read in this chat, makes this much cheaper while the conversation is warm, because the parts already read can be reused at a lower price. But the cost of every reply still grows with the length of the chat, so a chat at 400,000 tokens costs far more per reply than the same question asked in a chat at 40,000.

Then there is the pause. On my plan the cache keeps a chat for up to an hour. On other plans, or with an API key, it can be much shorter, so check what yours does. Step away for longer than that, come back, and the whole conversation is written to the cache again, at the higher price for writing. In my logs, those reloads after a pause were about 15 percent of all my usage, on their own.

**What I changed.** Near 200,000 tokens, I start a fresh chat with a short brief. And when I come back to a long chat after a pause longer than my cache lasts, I start fresh then too, instead of waking the old one. My global instructions file asks every chat to offer this, so I do not have to remember.

## Habit 2: switching models inside a long chat

The cache is per model. If you switch to a different model halfway through a long chat, the new model has none of the conversation cached, and reads all of it from scratch.

**What I changed.** I never switch models inside a long chat. When I want a different model, usually a stronger one for a review, I start a fresh chat for it with a brief and the files it needs. Chapter 7 covers why that also gives a better review.

## Habit 3: helpers on the wrong model

The third habit was the one I least expected.

31 percent of my usage went to helper agents, the agents my chats call to do a job and report back. Of that helper usage, only 4 percent ran on a cheaper model. That was across 379 chats since 2 October 2026, counted on the morning of 24 November 2026, the same share as five days earlier. A recount that afternoon, with a few more chats in it, said 33 percent.

Most of the helper usage, 86 percent of it, came from the general purpose helper that is built into Claude Code, over 362 runs. My own agents were a small part of the picture.

And my own agents showed the problem in miniature. My task desk is set to the small model. My audit agent has no model line at all, so it runs on the model of whichever chat calls it, usually my biggest. Per run, the audit cost about 700 times what the desk did. That is not a fair race: the audit is a much bigger job, with dozens of steps a run against a handful for the desk. But it shows how quickly a helper with no model set can become one of your largest costs without anyone deciding it should.

**What I recommend.** Set a model on every agent you write; the starter version of the audit agent has one. Then check which model every helper runs on, the built in ones too. Small is not free. Count a helper like a chat.

## Habit 4: second opinions everywhere

Chapter 7 covers this in full, with the numbers. The short version: each ask to a stronger second model reads the whole chat again with nothing reused, so ask at the moments that matter, and keep the chat short when you do.

## The fresh chat with a brief

Most of the fixes above come down to one move: end the long chat and start a short one with a good brief. That only works if the brief is good. A bad brief costs you the time to explain everything again, which is why people keep long chats alive.

A good brief fits on one screen and answers five questions:

1. **What are we doing?** The goal in one or two sentences, in the owner's words where possible.
2. **What is already decided?** The choices made, so the new chat does not reopen them.
3. **Where are the files?** The paths that matter, and which one is the current version.
4. **What is left?** The next steps, in order, with what "done" looks like.
5. **What not to redo.** Things already checked, and approaches already tried and dropped.

The starter files include `fresh-chat-brief.md`, a template with those five headings and a few lines of guidance under each. My own habit is simpler: at the end of a working day the chat writes a short handover file, and the next morning starts from that file instead of from yesterday's conversation. The template turns that habit into five fixed questions.

## Model by job

The last change is a standing rule rather than a habit:

- **Research, reading and screening** run on a cheaper model. They read a lot and decide little.
- **Building** runs on a strong model.
- **Reviews of what goes out in my name** run on the strongest one, and only at the moments that matter.
- **Small desk jobs**, filing a task, looking something up in the map, run on the smallest.

Written down, it looks obvious. Before I counted, almost all of my helper usage ran on the biggest models.

## What it costs

A fresh chat loses things. Some detail that lived only in the long conversation will not make it into the brief, and now and then you will have to explain something twice. In return, every reply is cheaper and faster, and the new chat is less tangled in the false starts of the old one. I take that trade.

## Checklist
- I have counted my usage once, by chat, model and helper, as shares rather than a bill.
- Near 200,000 tokens, or after a pause longer than my cache lasts, I start fresh with a brief.
- I never switch models inside a long chat; a different model gets a fresh chat.
- Every agent I write has a model line, and I know which model the built in helpers use.
- Second opinions happen before building and before calling it done, not throughout.
- My briefs answer five questions: what, decided, files, left, not to redo.
- Cheaper models for reading, strong for building, strongest only for reviews that matter, smallest for desk jobs.
