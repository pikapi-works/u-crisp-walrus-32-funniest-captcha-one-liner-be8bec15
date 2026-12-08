#!/usr/bin/env python3
"""Entry program for make.fun bounty "Funniest CAPTCHA One-Liner".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: gate 200 characters; the joke must come from the
machine's own voice - suspicion, tiny power, fake politeness.
Researched CAPTCHA humor first: the known angles are the pole-
sliver ambiguity and humans training self-driving cars for free.
This line fuses both into the CAPTCHA's confession: it insists on
the sliver, then admits the real purpose is training its
replacement, then adds the character beat - it has standards.
The machine is not testing humanity, it is supervising its own
succession, which gives the tiny power a motive. First-read
landing, one mechanism, kicker last.
Revision note: length checked against the 200-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Select all squares with traffic lights - yes, even the pole, even the sliver; "
    "I am not testing if you are human, I am training my replacement and I have "
    "standards.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
