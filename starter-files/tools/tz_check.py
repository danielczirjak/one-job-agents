#!/usr/bin/env python3
"""Time zone check for scheduling emails: compute every time, never guess it.

For each time you want to offer, it prints the time in the recipient's zone
first and yours beside it, the weekday in both places, and whether it falls
inside the recipient's working hours on one of their working days. It also
prints a line ready to paste into the email, with the weekday and date in
the recipient's zone. Working hours count the start and not the end: with
the default 9-18, 9:00 is inside and 18:00 is outside.

Example (times given in your own zone):
  python3 -I tz_check.py --me Europe/London --them America/New_York \
      --at "2026-12-01 15:00" --at "2026-12-02 10:00"

Times given in the recipient's zone instead: add --given-in them.
Exit codes: 0 every time is inside their hours, 2 at least one is not, 1 error.
Standard library only (Python 3.9 or newer, for zoneinfo). On Windows,
Python has no time zone data of its own: install it once with
py -m pip install tzdata
"""

import argparse
import sys
from datetime import datetime

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
except ImportError:  # Python 3.8 and older
    sys.exit("ERROR this script needs Python 3.9 or newer (zoneinfo)")

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def place(zone_name, label):
    if label:
        return label
    return zone_name.split("/")[-1].replace("_", " ")


def clock(t):
    return t.strftime("%I:%M %p").lstrip("0")


def parse_days(text):
    a, _, b = text.partition("-")
    i, j = DAYS.index(a), DAYS.index(b or a)
    return set(DAYS[i:j + 1]) if i <= j else set(DAYS[i:] + DAYS[:j + 1])


def main(argv=None):
    p = argparse.ArgumentParser(description="Check meeting times from the recipient's side.")
    p.add_argument("--me", required=True, help="your time zone, for example Europe/London")
    p.add_argument("--them", required=True, help="their time zone, for example America/New_York")
    p.add_argument("--at", action="append", required=True, help='a time, "YYYY-MM-DD HH:MM"; repeat for several')
    p.add_argument("--given-in", choices=["me", "them"], default="me", help="which zone the --at times are in")
    p.add_argument("--hours", default="9-18", help="their working hours, start-end in whole hours (default 9-18)")
    p.add_argument("--days", default="Mon-Fri", help="their working days (default Mon-Fri)")
    p.add_argument("--me-label", default="", help="how to name your place in the email line")
    p.add_argument("--them-label", default="", help="how to name their place in the email line")
    a = p.parse_args(argv)

    try:
        me, them = ZoneInfo(a.me), ZoneInfo(a.them)
        start, _, end = a.hours.partition("-")
        start, end = int(start), int(end)
        workdays = parse_days(a.days)
    except ZoneInfoNotFoundError as e:
        print("ERROR no time zone found: " + str(e) + ". Use a name such as America/New_York or "
              "Europe/London. On Windows, install the time zone data once: py -m pip install tzdata", file=sys.stderr)
        return 1
    except ValueError as e:
        print("ERROR " + str(e), file=sys.stderr)
        return 1

    all_ok = True
    print("their time | your time | their day | your day | inside their hours")
    for raw in a.at:
        try:
            naive = datetime.strptime(raw.strip(), "%Y-%m-%d %H:%M")
        except ValueError:
            print('ERROR "' + raw + '" is not "YYYY-MM-DD HH:MM"', file=sys.stderr)
            return 1
        given = naive.replace(tzinfo=me if a.given_in == "me" else them)
        t_them, t_me = given.astimezone(them), given.astimezone(me)
        minutes = t_them.hour * 60 + t_them.minute
        in_hours = start * 60 <= minutes < end * 60 and t_them.strftime("%a") in workdays
        all_ok = all_ok and in_hours
        print("{} {} | {} {} | {} | {} | {}".format(
            t_them.strftime("%a %d %b"), clock(t_them), t_me.strftime("%a %d %b"), clock(t_me),
            t_them.strftime("%a"), t_me.strftime("%a"), "yes" if in_hours else "NO, ask before using it"))
        my_day = "" if t_them.date() == t_me.date() else " on {} {} {}".format(
            t_me.strftime("%A"), t_me.day, t_me.strftime("%B"))
        print('  email line: "{} {} {}, {} {} time ({}{} {} time)"'.format(
            t_them.strftime("%A"), t_them.day, t_them.strftime("%B"),
            clock(t_them), place(a.them, a.them_label), clock(t_me), my_day, place(a.me, a.me_label)))

    if not all_ok:
        print("At least one time is outside their working hours or days. Ask the owner before putting it in an email.")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
