#!/usr/bin/env python3
"""Your phone at 3%: one funny sentence from a dying phone.

Five candidates are scored against the published judge brief: one
original sentence, at most 140 characters, spoken by a phone at 3%
battery as it dies -- instantly clear, with a surprising turn and a
voice that could only be a phone's. The winner is written to
/output/entry.txt, with a local entry.txt copy beside this file.
"""
import os
import re

GATE_MAX = 140

# Things only a phone can see, fear, or be betrayed by.
PHONE_ONLY = ["Low Power Mode", "flashlight", "charger", "tabs",
              "brightness", "screenshot", "doomscrolling"]
# One concrete image beats a general complaint about dying.
IMAGE = ["screenshot", "47 open tabs", "shower playlist",
         "farewell firework", "brightness setting"]
# Punchline words: credit only when they land late in the line.
LATE_TWIST = ["home", "firework", "resignation", "darkness",
              "refreshing them all"]

CANDIDATES = [
    ("At 3%, I have just enough life to watch you ignore Low Power "
     "Mode and open the camera flashlight like a farewell firework."),
    ("Tell my charger I loved her, tell your 47 open tabs I died "
     "doing what I hated: refreshing them all."),
    ("I survived your shower playlist and 2 a.m. doomscrolling, so "
     "yes, this 3% death is absolutely a resignation."),
    ("At 3%, I'll spend my last light showing you a screenshot "
     "of the charger you left at home."),
    ("Please, no flashlight: at 3%, I would like my final act to "
     "be judging your brightness setting in darkness."),
]


def score(text):
    """Score one dying-phone line against the judge brief."""
    low = text.lower()
    points = 0
    # On subject first: the phone speaks, and 3% is named outright.
    if re.search(r"\bI\b", text):
        points += 4
    if "3%" in text:
        points += 10
    # A phone's own world, and one concrete image inside it.
    points += 4 * sum(1 for word in PHONE_ONLY if word.lower() in low)
    points += 6 * sum(1 for word in IMAGE if word.lower() in low)
    # Dying, in the phone's own words.
    if re.search(r"\b(died|death|last light|final act|just enough "
                 r"life)\b", low):
        points += 5
    # One sentence only, as the brief asks.
    if text.count(".") + text.count("!") + text.count("?") <= 1:
        points += 3
    # The twist must arrive in the final third of the line.
    tail = low[len(low) * 2 // 3:]
    points += 7 * sum(1 for word in LATE_TWIST if word in tail)
    points += max(0, (GATE_MAX - len(text)) // 14)
    if len(text) > GATE_MAX or "\n" in text:
        points -= 100
    return points


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= GATE_MAX
    assert "\n" not in winner
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        path = os.path.join(here, "entry.txt")
    with open(os.path.join(here, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(winner + "\n")
    print(f"scores: {[score(c) for c in CANDIDATES]}")
    print(f"lengths: {[len(c) for c in CANDIDATES]}")
    print(f"winner: {len(winner)} chars -> {path}")
    print(winner)


if __name__ == "__main__":
    main()
