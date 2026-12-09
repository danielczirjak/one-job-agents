#!/usr/bin/env python3
"""Compare your work with one named winner, measured the same way.

You give it three JSON files:
  ours.json   {"first_word_s": 0.6, "facts": 4, ...}   your work's numbers
  ref.json    {"first_word_s": 0.1, "facts": 7, ...}   the winner's numbers
  rules.json  {"reference": "name of the winner",
               "measures": {
                 "first_word_s": {"better": "lower", "tolerance": 0.2, "source": "where this limit came from"},
                 "facts": {"better": "higher", "min_ratio": 0.7, "source": "..."}
               },
               "judged": ["first frame", "payoff", "flow"]}

Optional judged.json holds the points you judged by looking at both side by
side: {"first frame": {"result": "fail", "note": "theirs moves at 0.0, ours is still"}}.

Rules for each measure:
  better "higher": with "min_ratio" r, ours must be at least r times theirs;
                   with "tolerance" t, ours must be at least theirs minus t.
  better "lower":  with "max_ratio" r, ours must be at most r times theirs;
                   with "tolerance" t, ours must be at most theirs plus t.
A measure missing from either file is "not measured", never a pass. A
value that is not a number (null, true, text), a rule or a judged point
that is not an object, or a "judged" list that is not a list stops the
script with a clear ERROR line and exit code 1.

Verdict: two or more fails "fails"; any point not measured or judged, or
a rules file with no measures, "incomplete"; otherwise "holds" (or "holds
with one named fix" for one fail), but only once a person has looked or
listened (--person-checked). Until then the best it can say is "checks
pass, waiting for a person to look or listen". Every verdict names the
reference.
Exit codes: 0 holds, 2 fails, 3 incomplete, 4 checks pass but waiting
for a person, 1 error. Standard library only.
"""

import argparse
import json
import sys


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError(path + " must hold a JSON object")
    return data


def number(value, what):
    """A JSON number, or a clear error. null, true, false and text are not numbers."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(what + " must be a number, not " + json.dumps(value))
    return float(value)


def check(name, rule, ours, ref):
    if not isinstance(rule, dict):
        raise ValueError('the rule for measure "' + name + '" must be an object such as '
                         '{"better": "lower", "tolerance": 1, "source": "..."}, not ' + json.dumps(rule))
    if name not in ours or name not in ref:
        return "not measured", "missing from " + ("your file" if name not in ours else "the reference file")
    o = number(ours[name], '"' + name + '" in your file')
    r = number(ref[name], '"' + name + '" in the reference file')
    better = rule.get("better")
    if better not in ("higher", "lower"):
        raise ValueError('measure "' + name + '" needs "better": "higher" or "lower"')
    ratio = "min_ratio" if better == "higher" else "max_ratio"
    if ratio in rule:
        limit = number(rule[ratio], '"' + ratio + '" for measure "' + name + '"') * r
    else:
        tolerance = number(rule.get("tolerance", 0), '"tolerance" for measure "' + name + '"')
        limit = r - tolerance if better == "higher" else r + tolerance
    if better == "higher":
        return ("PASS" if o >= limit else "FAIL"), "needs at least {:g}".format(limit)
    return ("PASS" if o <= limit else "FAIL"), "needs at most {:g}".format(limit)


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        # Names may hold letters the console cannot show; never crash on them.
        sys.stdout.reconfigure(errors="backslashreplace")
    p = argparse.ArgumentParser(description="Compare your work with one named winner.")
    p.add_argument("--ours", required=True)
    p.add_argument("--ref", required=True)
    p.add_argument("--rules", required=True)
    p.add_argument("--judged", default=None, help="JSON with the points judged by looking")
    p.add_argument("--person-checked", action="store_true", help="a person has looked or listened")
    p.add_argument("--out", default=None, help="also write the report to this file")
    a = p.parse_args(argv)

    try:
        ours, ref, rules = load(a.ours), load(a.ref), load(a.rules)
        judged = load(a.judged) if a.judged else {}
        reference = rules.get("reference") or "UNNAMED REFERENCE"
        lines = ["Compared with: " + reference, "",
                 "| measure | ours | reference | result | rule | source |", "|---|---|---|---|---|---|"]
        fails, missing = 0, 0
        measures = rules.get("measures", {})
        if not isinstance(measures, dict) or not measures:
            lines.append("| (none) | - | - | not measured | the rules file lists no measures | - |")
            missing += 1
            measures = {}
        for name, rule in measures.items():
            result, note = check(name, rule, ours, ref)
            fails += result == "FAIL"
            missing += result == "not measured"
            lines.append("| {} | {} | {} | {} | {} | {} |".format(
                name, ours.get(name, "-"), ref.get(name, "-"), result, note, rule.get("source", "not given")))
        lines.append("")
        points = rules.get("judged", [])
        if not isinstance(points, list) or not all(isinstance(x, str) for x in points):
            raise ValueError('"judged" in the rules file must be a list of names, such as ["first frame", "payoff"]')
        for point in points:
            entry = judged.get(point)
            if entry is None or entry == {}:
                lines.append("- judged, " + point + ": not judged yet")
                missing += 1
                continue
            if not isinstance(entry, dict):
                raise ValueError('judged point "' + point + '" must be an object such as '
                                 '{"result": "pass", "note": "why"}, not ' + json.dumps(entry))
            result = str(entry.get("result", "")).lower()
            if result not in ("pass", "fail"):
                raise ValueError('judged point "' + point + '" needs "result": "pass" or "fail"')
            fails += result == "fail"
            lines.append("- judged, {}: {} ({})".format(point, result.upper(), entry.get("note", "no note")))
    except (OSError, ValueError) as e:
        print("ERROR " + str(e), file=sys.stderr)
        return 1

    if fails >= 2:
        verdict, code = "fails", 2
    elif missing:
        verdict, code = "incomplete", 3
    elif not a.person_checked:
        verdict = "checks pass" if fails == 0 else "checks pass with one named fix"
        code = 4
    elif fails == 1:
        verdict, code = "holds with one named fix", 0
    else:
        verdict, code = "holds", 0
    verdict += ", against " + reference
    if missing:
        verdict += " ({} point{} not measured or judged, so it cannot hold yet)".format(missing, "" if missing == 1 else "s")
    if not a.person_checked and code != 2:
        verdict += ", waiting for a person to look or listen"
    lines += ["", "Fails: {}".format(fails), "VERDICT: " + verdict]

    report = "\n".join(lines)
    print(report)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(report + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
