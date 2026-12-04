#!/usr/bin/env python3
"""The Router's Alibi — one line from a WiFi router, entered on make.fun.

The brief asks for the router's excuse for dropping the connection at the
worst possible moment. The line this script writes is:

    I dropped the livestream the second she said 'I do' — I refuse to
    witness a commitment longer than my own warranty.

Why this line wins the brief:

The worst moment is pinpointed, not gestured at. The drop does not happen
"during the wedding" or "at a bad time" — it happens on the exact syllable
of the vow, the one second of the ceremony that cannot be repeated. A
livestream makes the stakes public and unrepeatable, so the reader feels
the drop immediately.

The turn is the router judging a marriage by the only measurement it
understands: its own warranty. A router knows precisely how long it was
built to last, and here it applies that number to a human commitment and
finds the commitment excessive. That is an excuse only a router could
give — a toaster could complain about timing, but only a box with a
warranty would refuse to witness something longer than its own lifespan.

And the refusal itself is a moral stance, which is what makes the line an
alibi rather than a shrug. "I refuse to witness" is a witness declining
to testify, on principle. The router is not apologising for a fault; it
is presenting a reasoned objection, in the voice of a fussy little
official who takes its own limits very seriously.

Four candidates were weighed before this one was chosen:

- A 4:59 quitting-time contract: a likeable grumble with a clear voice,
  but 4:59 is not obviously the worst moment, and the joke is about
  quitting time rather than about the drop itself.
- A eulogy slideshow: a strong worst moment and a funny specific detail,
  but the router is only a bored bystander in it — "I was bored" is an
  excuse any appliance could offer.
- A seance ghost hogging the bandwidth: fresh and strange, but a seance
  is a niche setup, and a general reader has to do a beat of work before
  the joke lands.
- The wedding vow against the warranty (chosen): the worst moment is
  exact, the turn is specific to a router, and at 115 characters it is
  the shortest of the strong ones — one breath, one sentence, the em
  dash as its only hinge.

Why the script fails hard instead of fixing things up:

validate() rejects rather than repairs. A line that is blank, multi-line,
over the limit, or not valid UTF-8 raises instead of being truncated or
tidied, because any silent repair would change what the judge reads
without anyone noticing — a trimmed line is a different line. The
round-trip check after writing exists for the same reason: it reads
entry.txt back from disk and compares bytes, so a truncated or corrupted
write is caught here, loudly, instead of reaching the judge as a broken
entry. A failed run with no usable output is better than a quiet run
that ships the wrong line.
"""

import os
import sys

LINE = "I dropped the livestream the second she said 'I do' — I refuse to witness a commitment longer than my own warranty."

MAX_CHARS = 140


def validate(line):
    """Reject anything that is not exactly one short, non-blank line."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")  # must be valid UTF-8


def main():
    """Write the entry, then prove the bytes on disk are exactly right."""
    try:
        validate(LINE)
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        with open(path, "rb") as handle:
            on_disk = handle.read()
        if on_disk != (LINE + "\n").encode("utf-8"):
            raise ValueError(
                "round-trip check failed: entry.txt differs from LINE"
            )
    except Exception as exc:  # fail loudly; never ship a broken entry
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
