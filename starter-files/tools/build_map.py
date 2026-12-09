#!/usr/bin/env python3
"""Build one map of your Claude Code agents, skills and helper scripts.

Reads the header block at the top of every agent file and every skill's
SKILL.md, plus the first comment line of each script in the folders you name,
and writes MAP.md: one line each, with the model, what it is for, where it
lives and when it last changed. It flags agents with no model line and files
with no description. It reads only; the one file it writes is the map.

Example:
  python3 -I build_map.py --tools ~/assistant/tools --out ~/assistant/MAP.md

It does not count how often each one is used; see the guide, chapter 9.
Standard library only.
"""

import argparse
import glob
import os
import re
import sys
from datetime import datetime

HOME = os.path.expanduser("~")


def short(path):
    """Show paths from ~ so the map never carries your user name."""
    path = os.path.abspath(path)
    return "~" + path[len(HOME):] if path.startswith(HOME) else path


def header(path):
    """Read the block between the first two lines of three dashes."""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return {}
    m = re.match(r"\A---\s*\n(.*?)\n---\s*(\n|\Z)", text, re.S)
    if not m:
        return {}
    fields, key = {}, None
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if kv:
            key, value = kv.group(1).lower(), kv.group(2).strip()
            if value in (">", "|", ">-", "|-"):
                value = ""
            fields[key] = value.strip("\"'")
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    return fields


def first_sentence(text, limit=160):
    text = " ".join(text.split())
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    s = m.group(1) if m else text
    return s if len(s) <= limit else s[:limit - 3].rstrip() + "..."


def changed(path):
    return datetime.fromtimestamp(os.path.getmtime(path)).strftime("%d %b %Y")


def script_purpose(path):
    try:
        lines = open(path, encoding="utf-8", errors="replace").read().splitlines()[:15]
    except OSError:
        return ""
    for line in lines:
        s = line.strip()
        if not s or s.startswith("#!") or s.startswith("# -*-"):
            continue
        s = s.lstrip("#/*\"' ").rstrip("*/\"' ")
        if s:
            return first_sentence(s)
    return ""


def main(argv=None):
    p = argparse.ArgumentParser(description="Write one map of your agents, skills and scripts.")
    p.add_argument("--agents", default=os.path.join(HOME, ".claude", "agents"))
    p.add_argument("--skills", default=os.path.join(HOME, ".claude", "skills"))
    p.add_argument("--tools", action="append", default=[], help="a folder of helper scripts; repeat for several")
    p.add_argument("--out", default="MAP.md")
    a = p.parse_args(argv)

    out = ["# Map", "", "Built " + datetime.now().strftime("%d %b %Y %H:%M") +
           " by build_map.py. Read on demand; nothing here loads by itself.", ""]
    flags = []

    agents = sorted(glob.glob(os.path.join(a.agents, "*.md")))
    out += ["## Agents (" + str(len(agents)) + ")", ""]
    for path in agents:
        h = header(path)
        name = h.get("name") or os.path.splitext(os.path.basename(path))[0]
        model = h.get("model") or "no model set"
        desc = h.get("description", "")
        if not h.get("model"):
            flags.append(name + ": no model line, so it runs on the calling chat's model unless you set a default.")
        if not desc:
            flags.append(name + ": no description, so chats cannot tell when to call it.")
        line = "- **{}** ({}): {} Tools: {}. Where: {}. Changed {}.".format(
            name, model, first_sentence(desc) or "(no description)", h.get("tools") or "all", short(path), changed(path))
        out.append(line)
    out.append("")

    skills = sorted(glob.glob(os.path.join(a.skills, "*", "SKILL.md")))
    out += ["## Skills (" + str(len(skills)) + ")", ""]
    for path in skills:
        h = header(path)
        name = h.get("name") or os.path.basename(os.path.dirname(path))
        desc = h.get("description", "")
        if not desc:
            flags.append(name + " (skill): no description, so chats cannot tell when to load it.")
        scripts = [os.path.basename(s) for s in sorted(glob.glob(os.path.join(os.path.dirname(path), "**", "*.*"), recursive=True))
                   if os.path.splitext(s)[1] in (".py", ".sh", ".js", ".mjs")]
        extra = " Scripts: " + ", ".join(scripts) + "." if scripts else ""
        out.append("- **{}**: {}{} Where: {}. Changed {}.".format(
            name, first_sentence(desc) or "(no description)", extra, short(os.path.dirname(path)), changed(path)))
    out.append("")

    for folder in a.tools:
        files = sorted(f for f in glob.glob(os.path.join(folder, "*")) if os.path.isfile(f) and not os.path.basename(f).startswith("."))
        out += ["## Helper scripts in " + short(folder) + " (" + str(len(files)) + ")", ""]
        for path in files:
            out.append("- **{}**: {} Changed {}.".format(
                os.path.basename(path), script_purpose(path) or "(no comment at the top)", changed(path)))
        out.append("")

    out += ["## Flags", ""] + (["- " + f for f in flags] if flags else ["- None."]) + [""]

    with open(a.out, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("Wrote {}: {} agents, {} skills, {} flags.".format(short(a.out), len(agents), len(skills), len(flags)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
