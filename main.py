#!/usr/bin/env python3
"""One-line Yelp review from a single pack of instant noodles.

The line was chosen by blind duels against the previous best entry:
one scene (eaten over the sink), one exact hour, and a payoff that is
still running (the empty packet back in the fridge, still fooling the
roommate) rather than a metaphor that explains itself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "★☆☆☆☆ He ate me over the sink at 2:11am, then put my empty packet "
    "back in the fridge so his roommate still thinks dinner is coming."
)


def check_gate(text):
    """Sealed gate: UTF-8 text of 1 to 199 characters, not only space."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry length %d outside gate 1-199" % len(text))
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")
    return text


def check_voice(text):
    """Judge's first criteria: star rating in the noodle's own voice."""
    if "★" not in text and "star" not in text:
        raise ValueError("no star rating worked into the voice")
    if " me " not in text and " my " not in text:
        raise ValueError("not spoken by the packet itself")
    return text


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; OUT_DIR is the local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def main():
    line = check_voice(check_gate(ENTRY))
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
