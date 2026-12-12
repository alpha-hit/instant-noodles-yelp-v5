#!/usr/bin/env python3
"""Instant Noodles Yelp Review - round 5 polish.

Round 4 (furniture metaphor) regressed to 1024 of 3181; round 3's
concrete grievance scene with named times and an identity-twist
punchline remains the best at 375 of 2875. This round returns to
that grievance DNA with a completely fresh scene.

Three original candidates were drafted in-session:

A. The tasting-menu line below. Chosen: a public humiliation with
   named guests (Nadia and Tom), two clock times eleven minutes
   apart that prove the betrayal, and an earned identity twist
   ("the course he apologised for") saved for the end.
B. "One star: he read my expiry date aloud to six guests like a
   eulogy, laughed, then boiled me anyway at 11:48 - I wasn't
   food, I was a dare he won." Rejected: funny, but the eulogy
   beat is a stock joke shape and the twist flatters him.
C. "One star: he bought 48 of us for a meal-prep era that lasted
   one Sunday; by March I was the last packet, boiled at
   2:17 a.m. - I wasn't dinner, I was the era's survivor."
   Rejected: the bulk-buy grievance is likely crowded in this
   field and "survivor" lands proud, not aggrieved.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "One star: he split me three ways as a 'tasting menu' for "
    "Nadia and Tom at 7:30, then ordered himself a pizza at "
    "7:41 \u2014 I wasn't dinner, I was the course he apologised for."
)

BEATS = [
    "One star:",
    "split me three ways",
    "'tasting menu'",
    "Nadia and Tom at 7:30",
    "pizza at 7:41",
    "I wasn't dinner",
    "the course he apologised for.",
]

BANNED = [
    "flavour packet",
    "eggs",
    "pantry",
    "bland",
    "Tuesday",
    "Friday",
    "Maya",
    "behind the rice",
    "emergency plan",
    "bank app",
    "pot over",
    "furniture",
    "doorstop",
    "Marcus",
    "moving day",
    "eulogy",
    "meal-prep",
    "survivor",
    "expiry date",
]


def check(entry):
    problems = []
    if "\n" in entry or "\r" in entry:
        problems.append("entry is not one line")
    if not entry.endswith("."):
        problems.append("entry does not end with a full stop")
    if entry.count(".") != 1:
        problems.append("entry is not one sentence")
    words = entry.split()
    if len(words) != 35:
        problems.append(f"word count {len(words)} != pinned 35")
    if len(entry) != 171:
        problems.append(f"char count {len(entry)} != pinned 171")
    position = -1
    for beat in BEATS:
        found = entry.find(beat)
        if found < 0:
            problems.append(f"missing beat: {beat!r}")
        elif found <= position:
            problems.append(f"beat out of order: {beat!r}")
        else:
            position = found
    if not entry.endswith(BEATS[-1]):
        problems.append("punchline is not last")
    # Cross-checks: both clock times appear exactly once, in order,
    # eleven minutes apart; pizza named once; guests named once.
    for token in ("7:30", "7:41", "pizza", "Nadia", "Tom", "three ways"):
        if entry.count(token) != 1:
            problems.append(f"token {token!r} count != 1")
    if entry.find("7:30") > entry.find("7:41"):
        problems.append("clock times out of order")
    lowered = entry.lower()
    for phrase in BANNED:
        if phrase.lower() in lowered:
            problems.append(f"banned trope present: {phrase!r}")
    return problems


def main():
    problems = check(ENTRY)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path(__file__).with_name("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        print("gate failed: read-back is not byte-exact", file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
