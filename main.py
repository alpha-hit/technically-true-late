"""Technically True: The Late Excuse Open - one-line entry writer.

Candidates drafted in-session:
1. "Sorry I'm 11 minutes late - I spent 9 of them searching my flat for
   keys that were in my left hand, and 2 explaining that to the cat."
   CHOSEN: exact minute arithmetic (9+2=11), a claim anyone can truly
   make, concrete objects (keys, left hand, cat), and the twist lands
   in the last three words.
2. "Sorry I'm late - I set 6 alarms and every one worked; I just
   out-negotiated all 6 of them." Rejected: funny, but alarms are the
   most overused late-excuse prop a judge has seen.
3. "Sorry I'm late - I wasn't stuck in traffic, I WAS traffic; the 40
   cars behind me can confirm." Rejected: sharp twist, but the claim
   is a metaphor, so its literal truth is weaker than candidate 1.

The program writes the chosen line to entry.txt in the output
directory (argv[1], else /output, else the current directory).
Deterministic: same line every run, no randomness, no network.
"""

import os
import sys

LINE = (
    "Sorry I'm 11 minutes late \u2014 I spent 9 of them searching my flat "
    "for keys that were in my left hand, and 2 explaining that to the cat."
)


def output_dir() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output"
    return "."


def validate(line: str) -> str:
    # Gate rules: UTF-8 text, 1-180 characters, one line, not blank.
    if not line.strip() or "\n" in line or not 1 <= len(line) <= 180:
        raise ValueError(f"invalid entry line: {len(line)} chars")
    return line


def main() -> None:
    line = validate(LINE)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
