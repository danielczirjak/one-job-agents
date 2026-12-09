# Chapter 6. Check against something that worked

My AI told me to rework my best reel.

It had scored that reel 30 out of 58 and marked it "rework". The reel then got 1,325 views and brought in 25 of the first 26 followers on the account it was posted to (both counted in November 2026). In the same week, the same checklist scored three other films 51 and 52 out of 58. I sent all three back: the voice crackled, there were too many cuts, and the stories jumped. Another film topped every checklist we had and got an ordinary result.

A reel at about 1,300 views is a hint, not evidence. I treat any result under 10,000 views that way. But this hint pointed the opposite way from the score, and that was reason enough to look hard at the checklist. Every number in this chapter was counted or measured in November 2026.

The checklist was not broken in the way you might think. Every item on it came from reasonable advice. The problem was what it was grading against: its own idea of good, with nothing real next to it. A score like that can be precise and still point the wrong way.

This chapter is about the fix, and about a second lesson that came a few days later: a green light only means the check passed.

## Grade against a winner, not a checklist

The fix was to stop asking "how good is this?" and start asking "how does this compare with something that already worked?"

Now every finished film sits next to one named winning reel of the same kind, and both are measured the same way, in code:

- what moves on the very first frame
- when the first word is spoken
- how many words land in the first three seconds
- how much the picture changes in the first three seconds
- visible changes and hard cuts per ten seconds
- the longest hold with nothing changing
- words per second, and how many separate facts or story steps the film gives

Each measure has a threshold, and each threshold is written down in one settings file next to the source it came from. I do not tune a threshold after seeing a result I dislike. If the evidence changes, the threshold changes in that file, with a note saying why.

Then three points that code cannot judge are judged by looking, with the two films side by side on one sheet: what the winner shows on its first frame that ours does not; whether ours pays off what its opening promised; and whether each beat follows from the one before, with nothing jumping.

The verdict rule is simple. One fail is a named fix. Two or more fails, counted across the code measures and the judged points, fail the film. And **every verdict names the reference it was compared with.** "Holds, against this winner" is a claim you can check. "Holds" on its own is not.

## Then check the sound, and admit what code cannot hear

A second gate checks the sound: clipping, clicks and crackle counted per second, a harsh top end, gaps, the voice sitting under the music, and a speech to text pass compared with the script, word by word.

The limits were set from winning reels, one ordinary film of ours and faults injected on purpose, and frozen before any of my test films was run. When I then ran the new gates on the films I had already judged by ear, they failed all three I had sent back, one of them by a hairline, 2.63 against a limit of 2.6. They passed the two newest films that had already gone out. That agreement with my own judgement is what a gate has to show before I trust it. A gate you have never tested against your own past judgement is a guess with a number on it.

Code still cannot hear everything. It cannot hear a light gravel in a voice that a person notices at once. So every film is also copied to my phone, and every report says "not heard by a person" until I have listened and answered. The best verdict a film can get from the system on its own is "holds, waiting for your listen".

## A green light only means the check passed

In the same few days, two green lights told me something was fine when it was not.

The first was a render log. It ended with "done". The job sat at 99 percent. Two video encoders, the programs that turn frames into a video file, had never exited, and the stuck job blocked the whole render queue behind it. The fix was to stop only that film's own processes, never anyone else's, and join the picture with its sound by hand. "Done" had been true of the log and false of the job.

The second was subtler. The sound check said pass on a film where one word had lost its first letter. "Cold outreach" played as "old outreach". The check allows up to 15 percent of words to come out wrong in the speech to text pass, and this film had 10 percent, so it passed. The fault was sitting in the check's own transcript, and the word pass hid it.

So now, every newly voiced line is transcribed and read against the script, line by line, before it goes any further. And the rule I took from both: a green status only tells you the check passed. It does not tell you the output is right. Read the output.

## What a gate cannot fix

One more honest limit. A gate measures the work, not the result. The same film once got 1,229 views on one platform and 5 on another, counted in November 2026. Nothing in the film explains that gap; the accounts do. Each report now also gives the account's usual numbers on each platform, so a high score is never mistaken for a forecast.

## Using this outside video

None of this is really about video. It works for anything where your AI is judging quality.

- **Emails.** Before a cold email goes out, put it next to the last one that got a reply. Compare the first line, the length, the ask.
- **Pages.** Put a new landing page next to the one that converted best. Compare what a visitor sees before scrolling.
- **Code.** Tests that pass are a green light. Run the real thing once and read what it does.
- **Writing.** Put a draft next to a piece you know worked for the same reader. Count the facts each one gives.

The pattern is the same each time. Pick one real winner of the same kind. Measure both the same way, in code where you can. Write the thresholds down with their source before you look at the result. Judge the few points code cannot see by looking at both side by side. Name the reference in the verdict. And keep a person in the loop for what no measure can catch.

## Building it yourself

The starter files include a `compare-to-winner` skill and a small script, `compare.py`. You give it two files of numbers, one for your work and one for the winner, measured the same way, and a rules file that says for each measure which direction is better and how far you may fall short. It prints pass or fail per measure, adds the points you judged by looking, counts the fails, and gives the verdict with the reference's name in it. Anything you did not measure or judge makes the verdict "incomplete", never a pass. And until you tell it a person has looked or listened, the best it will say is "checks pass, waiting for a person". A filled in example for an email comes with it, with invented numbers to show the format.

How you get the numbers depends on the work: a word counter for text, a video tool for film, a page speed tool for a site. The script does not measure anything itself. It makes sure the comparison is done the same way every time, and that the verdict is written down with what it was compared against.

## What it costs

You need a winner, and finding a good one takes effort. For one kind of film I had no outside winner on file, so the reference was our own best episode, and every report says so. For some kinds of work there is no reference yet, and the honest verdict is a loose match, labelled as loose.

It is also less flattering. A checklist score of 52 out of 58 feels good. "Fails against the winner on opening speed and density" does not. It is also the one that matched what I saw and heard.

## Checklist
- Every quality verdict names the real piece of work it was compared with.
- Both are measured the same way, in code where possible.
- Thresholds are written down with their source, and not tuned after a result.
- The points code cannot see are judged by looking at both side by side.
- One fail is a named fix; two or more fail the work.
- New gates are tested against my own past judgement before I trust them.
- Nothing is called good until a person has looked or listened.
- A green light is read, not trusted: I open the output.
- Gates measure the work; they never promise a result.
- A result under 10,000 views is a hint, not evidence.
