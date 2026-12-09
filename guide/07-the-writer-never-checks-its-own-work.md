# Chapter 7. The writer never checks its own work

I never let the AI that wrote something check it.

An agent that wrote the code believes its own story. It knows what it meant each line to do, so when it reads the code back, it sees what it meant rather than what is there. Ask it to review its own work and it repeats the same assumptions, politely, with a summary that says everything looks good.

So a second agent reviews it, with a fresh view. It sees only the change and one instruction: find what is wrong. It finds the missed case. The writer fixes it. Then a test locks the fix in, so the same mistake cannot come back quietly.

Two agents are slower than one. They are also far harder to fool.

## What this looked like on my app

I let AI write most of one of my apps. Then I asked other AI agents to break it.

There were three security reviews, by agents that had not written the code. Every finding they marked must fix was fixed, each with a test, before anyone signed up. The rest were judged one by one and logged.

I do not claim that made the app perfect. I claim it made it much less likely that the first person to find a serious hole would be a stranger. Every number in this chapter was counted in November 2026.

## Fresh eyes means a fresh brief

The reviewer's power comes from what it does not know. So the brief you give it matters more than which model you pick.

**Give it the work, not your conclusion.** "Here is the change; find what breaks" gets a real review. "I think the bug is in the date handling, can you confirm?" gets a confirmation. An agent handed your theory tends to come back agreeing with it.

**Give it one instruction.** "Find what breaks." "Check every claim against its source." "Would a stranger understand this?" One instruction per review. A reviewer asked to check everything checks nothing well.

**Tell it what the work is for.** Who will use it, and what happens if it is wrong. A typo in a draft and a typo in a payment amount deserve very different attention.

**Tell it what it may not do.** My reviewers read and run checks in a temporary folder. They never edit the work. Their fixes come back as proposals, each with the smallest change that would close the problem.

## How a good review reads

Over time I settled on one shape for every review, whatever the subject:

- **A verdict in two sentences.** Is it ready for what it is for, and what is the worst problem.
- **Findings, worst first.** Each with a severity, the exact place, one concrete case where it goes wrong, the evidence, the smallest fix, and a mark: verified or not verified.
- **Checked and fine.** What looked risky but survived the attempt to break it, in a line apiece.
- **Not checked.** What it could not look at, and why.

The "not verified" mark is the part I would keep if I could keep only one. It forces the reviewer to separate what it proved from what it suspects, and it tells me where to spend my own attention.

The "checked and fine" section is the second most useful. A reviewer that must say what it tried and failed to break shows you how hard it looked. A review with ten findings and nothing under "checked and fine" may have stopped at the first ten things it noticed.

## A builder model and a reviewer model

The second agent does not have to run on the same model as the first. My split is simple: a strong model does the building, and a stronger one reviews the things that go out in my name. Research, reading and screening run on a cheaper model still.

Two rules keep this affordable.

**Reviews happen at the moments that matter, not all the time.** Once a day, or before a major decision, or before something is sent or published. Not after every small step, and never as an automatic loop that reviews the review.

**A review is a fresh chat with a brief, not a model switch inside a long chat.** Switching models halfway through a long conversation means the new model has to read the whole conversation from scratch. A fresh chat with a one page brief and the files gives the reviewer less to read and less to be anchored by. Chapter 8 shows why this matters for your usage.

After a review, the reviewer sorts its own findings by how hard they are to fix. For the hard ones, where the fix needs deep reasoning or the stakes are high, it writes the fix out in full as a proposal. All of them go back to the builder, ideally the same chat that built the work, because that chat already knows where everything is.

## The second opinion, and what it costs

Separate from full reviews, my setup can ask a stronger model for a quick second opinion in the middle of a job. It is useful. It is also not free, and I only learned how much when I counted.

In my logs from October onwards, counted in November 2026, 425 asks to that second model took 7 percent of my usage, while being under 1 percent of my requests. Each ask made it read my whole chat, about 180,000 tokens for a typical one (here tokens are the small pieces of text a model reads, not the secret keys of Chapter 5; in English a token is often about three quarters of a word), and the logs show none of those reads reusing anything already read. A normal reply in a long chat reuses most of what came before. A second opinion starts from nothing, on a bigger model.

So the rule is to ask at the right moments: once before building starts, so the approach is checked before it sets, and once before calling the work done. And when a chat has grown long, a fresh chat with a short brief keeps each of those reads small. A second opinion is a full re-read. Spend it where it counts.

## The same split for writing

This is not only for code. My short video scripts are written by one skill and checked by a separate agent that never edits them. The checker scores where a viewer would scroll away, names the evidence, and hands back the five strongest rewrites. Every rewrite may use only facts already in the material. If a stronger line would need a fact that is not on file, the checker asks me for that fact rather than inventing it.

That last rule is the same rule as the rest of this chapter, applied to words: the checker's job is to find what is wrong, not to make something up that sounds right.

## Building it yourself

The starter files include `fresh-eyes-reviewer.md`, an agent set to a stronger model, read only, with the report shape above. To use it:

1. Finish the work in your normal chat.
2. Hand the reviewer the change (a diff, which is the list of lines that changed, or the files, or the draft), one instruction, and what the work is for. Do not hand it your explanation.
3. Read the verdict and the verified findings first.
4. Send the fixes back to the chat that built the work, then add a test or a check for each one, so it stays fixed.

## Checklist
- The agent that wrote the work never reviews it.
- The reviewer gets the work, one instruction and its purpose, never my theory.
- Reviewers read and test; they never edit. Fixes come back as proposals.
- Every finding is marked verified or not verified; the review lists what held up and what was not checked.
- A stronger model reviews what goes out in my name; a cheaper one does research and reading.
- Reviews happen before building, before calling it done, and before anything goes out, not in automatic rounds.
- A review is a fresh chat with a brief, never a model switch inside a long chat.
- Every fix gets a test or a check, so it stays fixed.
