---
name: compare-to-winner
description: Judges a piece of work (an email, a page, a script, a video, a post) by putting it next to one named real winner of the same kind and measuring both the same way, instead of scoring it against a checklist. Use when the owner asks "is this ready", "is this good", "will this work", "compare with the one that worked", or before anything is sent or published that has a known good example to learn from. Every verdict names the reference it was compared with.
---

# Compare to a winner

A checklist can score work precisely and still point the wrong way, because it grades against its own idea of good. This skill grades against something that already worked.

## Rules
1. **One named reference.** Pick one real piece of work of the same kind that did what this one needs to do: the email that got a reply, the page that converted, the video that held viewers. Never an invented ideal. If no reference exists, say so, and label any verdict "loose match, no reference".
2. **Measured the same way.** Every number for our work and for the reference comes from the same tool or the same counting rule. Use code wherever a number can be counted (words, sentences, seconds, facts listed, links, load time). Never estimate a number by eye.
3. **Thresholds written first.** Before comparing, write each measure's rule and where the rule came from into `rules.json`. Do not change a threshold after seeing the result. If the evidence changes, change the rule with a note.
4. **Look at what code cannot count.** Two or three judged points, decided by reading or watching both side by side, for example: does the opening say what this is; does it pay off what it promised; does each part follow from the one before.
5. **The verdict rule.** One fail is a named fix. Two or more fails, across measured and judged points, fail the work. Anything not measured or judged makes the verdict "incomplete", never "holds".
6. **A person checks last.** No verdict is "holds" until a person has read, watched or listened. Until then the script says "checks pass, waiting for a person to look or listen".
7. **Read the output.** A pass from a tool only means the check passed. Open what the check produced and look at it.
8. **No promises.** The comparison judges the work, not the result. Never predict views, replies or sales from it.

## Steps
A filled in example for an email is in `example-email/` (`ours.json`, `ref.json`, `rules.json`, `judged.json`). Its numbers are invented to show the format; replace them with your own.

1. Choose the reference and say why in one line.
2. Measure both, with the same tool, into `ours.json` and `ref.json`, for example `{"words": 118, "facts": 4, "seconds_to_first_point": 2.5}`.
3. Write `rules.json`:
   ```
   {"reference": "<name of the winner>",
    "measures": {
      "words": {"better": "lower", "max_ratio": 1.2, "source": "<why this limit>"},
      "facts": {"better": "higher", "min_ratio": 0.7, "source": "<why>"}
    },
    "judged": ["opening says what this is", "pays off its promise", "no jumps"]}
   ```
4. Read or watch both side by side and write `judged.json`:
   `{"opening says what this is": {"result": "fail", "note": "theirs names the reader's problem in line one, ours starts with background"}}`
5. Run the comparison:
   ```
   python3 -I ~/.claude/skills/compare-to-winner/compare.py --ours ours.json --ref ref.json --rules rules.json --judged judged.json --out report.md
   ```
   Add `--person-checked` only after the owner has looked or listened. Exit codes: 0 holds, 2 fails, 3 incomplete, 4 checks pass but waiting for a person.
6. Read `report.md` yourself before reporting.

## Report back
- First line: the verdict as the script printed it, with the reference's name.
- The table of measures, and the judged points with their notes.
- For each fail, the smallest change that would close it, using only facts already in the material.
- What was not measured or judged, and why.
