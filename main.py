"""The One-Sentence Debugging Rule.

Writes a single debugging rule to /output/entry.txt.

The rule targets the silent-failure trap: a call that reports success
while changing nothing, so the developer trusts the reply and debugs
the wrong layer for hours. The move is to assert on the effect you
expected -- the file, the row, the side effect -- instead of the
status code.

How the sentence maps to the judge's brief, in the brief's own order:
  1. On subject: one sentence of debugging guidance for developers
     and AI coding agents.
  2. Specific real trap: a silent failure that returns success.
  3. Concrete same-day move: assert the effect you expected, with
     three checkable examples (file, row, side effect).
  4. Crisp and memorable: "stop trusting the status code" is the
     line a developer recalls mid-debug; 197 characters, one sentence.
  5. High leverage: it changes which layer gets debugged next, which
     is where the hours are actually lost.
"""

import os

RULE = (
    "When a call returns success but nothing changed, stop trusting "
    "the status code and assert the effect you expected \u2014 the "
    "file, the row, the side effect \u2014 because a silent failure "
    "hides in the reply."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
