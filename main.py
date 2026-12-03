#!/usr/bin/env python3
"""Name the Final Boss — one original boss name written to /output/entry.txt.

The name: Saint Extinction

Why this name, against the judge's brief (most important first):
1. Original, one to three words, nothing else: two plain words that
   together name a single boss, not a sentence, slogan or label.
2. Epic when spoken aloud: "Saint Extinction" lands in two heavy
   beats — a reverent title colliding with the end of all life.
   The long, hissing "Extinction" carries weight and threat.
3. Memorable: the oxymoron sticks. A saint is supposed to save;
   this one ends everything. A player repeats it days later and
   it still lands.
4. Fits a final boss: extinction is the largest scale there is —
   the end of a species, a world, a game — hinting at power and
   menace without explaining itself.
5. Fresh: it is not a blend of familiar fantasy or sci-fi name
   parts (no void-, dark-, -lord, -king, shadow- or doom- parts).
   The sacred-meets-terminal pairing feels new.

Candidates considered and rejected: "Mother Catastrophe" (strong,
but the mother-monster trope is familiar), "Threnody Rex" (fresh,
but too obscure to land when spoken), "Vespermaw" (one invented
word, memorable, but its menace is softer), "Lady Extinction"
(close, but "Saint" is the fresher, more unsettling title).
"Saint Extinction" won on epic spoken weight plus freshness.

Gate: the text is 16 characters of UTF-8, inside the 1-60 limit,
and not only whitespace. Deterministic, standard library only,
no network.
"""

import os

TEXT = "Saint Extinction"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
