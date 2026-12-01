#!/usr/bin/env python3
"""Standup Alibi Sprint — one-sentence excuse writer.

Writes a single sentence to /output/entry.txt: the funniest excuse
for missing the morning standup meeting.

The line: a smartwatch's fall detection overreacts, calls an
ambulance, and the narrator spends the standup itself talking three
paramedics out of treating a trip over a charging cable as a medical
emergency. The twist is unexpected (the watch, not the person, raises
the alarm), the detail is concrete (three paramedics, a charging
cable), and the payoff lands inside the one sentence, in one breath.

Stdlib only. No network. Respects MAKEFUN_OUTPUT_DIR.
"""

import os

# The entry: one sentence, 155 characters, well inside the 1-180 gate.
EXCUSE = (
    "My smartwatch thought I fell, called an ambulance, and I spent "
    "standup convincing three paramedics that tripping over my "
    "charging cable isn't an emergency."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate(text):
    """Check the entry against the sealed gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError("entry must be %d-%d characters, got %d"
                         % (MIN_CHARS, MAX_CHARS, n))
    # One sentence: exactly one sentence-ending mark, at the end,
    # and no line breaks inside.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    body = text.rstrip()
    if sum(body.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not body.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Criterion 1 of the judge's brief: it must actually be an excuse
    # for missing the morning standup, not just any funny sentence.
    if "standup" not in body.lower():
        raise ValueError("entry must name the standup it excuses")
    return text


def main():
    text = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read it back and re-validate: a partial or mangled write must
    # fail loudly here, not silently reach the sealed gate.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise RuntimeError("output does not match the validated entry")


if __name__ == "__main__":
    main()
