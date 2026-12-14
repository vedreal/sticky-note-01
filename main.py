#!/usr/bin/env python3
"""Sticky Note — make.fun entry.

Writes one bathroom-mirror note (1-140 chars) to /output/entry.txt.

Ten candidates scored against the judge's brief, in its order:
  1. a real note someone would stick up for someone they care about
  2. funny on the first read, warm or dry, never mean or strained
  3. warm and human; an ordinary day feels cared for
  4. a specific voice, not a generic template
  5. readable at a glance, nothing to unpack
Weights 5/4/3/2/1, each scored 0-5, max 75.

Why the winner wins: it talks to the exact face in the mirror (one eye
open, that hair), so it could only live on a bathroom mirror; the laugh
is instant and affectionate, not a roast; and the warmth is proved, not
announced -- the last pancake, kept secret from the kids, is a small
domestic sacrifice only a real partner/parent would offer.
Revision: re-checked every candidate against the 140-character gate
and the glance test; the winner stays, because it needs no unpacking.
"""

# (line, (real_note, funny_first_read, warm, specific_voice, glanceable))
CANDIDATES = [
    (
        "Morning, gorgeous. Yes, even with one eye open and that hair. "
        "Last pancake's yours, don't tell the kids.",
        (5, 5, 5, 5, 4),
    ),
    (
        "Good morning. I married you for your face, not your morning "
        "hair, and both still work. Coffee's ready.",
        (5, 4, 5, 5, 4),
    ),
    (
        "Mirror says you need more sleep. I say you're beautiful "
        "and the kettle's already on.",
        (5, 4, 5, 4, 5),
    ),
    (
        "Hey sleepyhead: toothpaste on your chin, genius in your "
        "head. Go show them. Love, me.",
        (5, 4, 4, 5, 4),
    ),
    (
        "Your reflection called: it says you're doing better than "
        "you think. Also, we need toothpaste.",
        (5, 4, 3, 5, 5),
    ),
    (
        "You are not a morning person, you are a loved person with "
        "morning hair. Kettle's on.",
        (4, 4, 5, 4, 5),
    ),
    (
        "Morning, love. Your hair is doing parkour again, but I "
        "left you the last coffee. Go get 'em.",
        (4, 5, 4, 4, 4),
    ),
    (
        "Brush, breathe, remember: someone already thinks you hung "
        "the moon, and left you the good mug.",
        (5, 3, 5, 4, 4),
    ),
    (
        "Morning! If today tries anything, tell it I said you're "
        "mine and I pack snacks.",
        (4, 4, 5, 4, 4),
    ),
    (
        "Note to my favorite zombie: brains are optional today, "
        "you're loved exactly as groggy as you are.",
        (4, 4, 4, 5, 4),
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    """Weighted rubric score out of 75."""
    _text, scores = candidate
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def rank(candidates):
    """Best first; ties break to the shorter line."""
    return sorted(candidates, key=lambda c: (-score(c), len(c[0])))


def pick_winner(candidates):
    """Return the top-ranked candidate line."""
    return rank(candidates)[0][0]


def show_ranking(candidates):
    """Print every candidate with its rubric score, best first."""
    for i, cand in enumerate(rank(candidates), 1):
        text = cand[0]
        print(f"{i:2d}. [{score(cand):2d}/75] ({len(text)} chars) {text}")


def self_check(candidates):
    """Every candidate must pass the gate; the winner must be unique."""
    for text, _scores in candidates:
        validate(text)
    ranked = rank(candidates)
    assert score(ranked[0]) > score(ranked[1]), "winner must win outright"
    return ranked[0][0]


def validate(line):
    """Gate: UTF-8 text of 1 to 140 characters, not only white space."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only white space")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140 limit")
    return line


def main():
    import os
    import sys

    if "--rank" in sys.argv[1:]:
        show_ranking(CANDIDATES)
        return
    winner = validate(self_check(CANDIDATES))

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print(f"({len(winner)} chars) {winner}")


if __name__ == "__main__":
    main()
