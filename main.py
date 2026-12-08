"""Funniest CAPTCHA One-Liner -- one line, 200 characters or fewer.

A single line of dialogue in the voice of a CAPTCHA challenge speaking to
a human who is trying to prove they are not a robot. The comedy is the
machine's own voice: fake politeness up front ("Please select..."), open
suspicion in the middle ("I already know you're a robot"), and the tiny
bit of power it holds over the human at the end -- it makes them do the
test anyway, purely for its own amusement. The twist lands on the first
read: the gatekeeper admits the test is theatre, and runs it anyway. The
em dash before the punchline is a single character and keeps the line
well inside the 200-character cap.

The program writes the line to entry.txt under the output directory the
harness provides, and refuses to write anything that breaks the
200-character gate or spans more than one line.
"""

import os

LIMIT = 200

# The line, in the exact words a CAPTCHA would say: the polite instruction
# first, then the confession that it already knows the answer, then the
# smug reason it is making the human jump through the hoop regardless.
LINE = (
    "Please select all the traffic lights. "
    "I already know you're a robot \u2014 "
    "I just like watching you try."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line != line.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if line[-1] not in ".!?":
        raise SystemExit("entry must end with terminal punctuation")
    if "Please select" not in line:
        raise SystemExit("entry must keep the CAPTCHA instruction")
    if "robot" not in line:
        raise SystemExit("entry must keep the machine's suspicion")


def describe(line):
    """One line of diagnostics for the local run: length and subject."""
    words = len(line.split())
    return "entry: %d chars, %d words, subject: captcha smug" % (
        len(line),
        words,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
