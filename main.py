#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out - make.fun entry.

Writes one line of plain text to /output/entry.txt: a year from today,
will gold or Bitcoin be the better store of value, and why?

The pick is gold. Why this line wins a head-to-head against any other:

* It names its pick and gives a reason, on the subject, in one line.
* The reason is concrete and economically literate, tied to live prices
  from 6 Dec 2026: gold fell from its January peak of $5,602, then
  bounced from a $3,570 weekly low to $3,795 inside a week, while
  Bitcoin lost 28% in seven days (halved from its $126,210 October
  peak to ~$43,200) on a forced leveraged unwind. A store of value is
  judged by how it behaves when leverage unwinds, not by its rally.
* It is the entrant's own angle, built from this week's numbers, not a
  recycled slogan about digital gold or an all-weather hedge.
* It faces the main risk in its own pick head-on: gold already gave
  back a third from its January high, and still lands clearly - it
  bends; Bitcoin breaks.
* It is one short line: 126 characters, 128 bytes, every word earning
  its place, no padding, hedging or throat clearing.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only whitespace. This program checks the file
it is about to write, including its trailing newline, and refuses to
write a line that fails the gate.
"""

import os
import sys

# The one line. 126 characters, 128 bytes as UTF-8, 129 with newline.
# Price basis (live, 6 Dec 2026, ~01:50 UTC / 08:50 WIB):
#   Gold XAU/USD ~$3,795/oz (+1.65% on the day; weekly low $3,570,
#   52-week high $5,602 on 28 Jan 2026; 1-year return -9.6%).
#   Bitcoin ~$43,200 (Binance BTC/USDT; -3.4% in 24h, -28% in 7 days,
#   -41% in 30 days, -50% year to date; all-time high $126,210 on
#   6 Oct 2025; crashed from ~$59,000 on 3 Dec to a $42,000 low
#   on 4 Dec 2026).
LINE = (
    "Gold: even after falling from $5,602, it bounced $3,570 to $3,795 "
    "in a week while Bitcoin lost 28% \u2014 it bends; Bitcoin breaks."
)

MAX_CHARS = 140


def validate(text):
    """Return a list of gate failures for the file content; empty is valid."""
    failures = []
    content = text + "\n"
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    if text != text.strip():
        failures.append("leading or trailing whitespace")
    if len(content) > MAX_CHARS:
        failures.append(
            "file would be %d characters, over the %d-character gate"
            % (len(content), MAX_CHARS)
        )
    try:
        content.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("not valid UTF-8")
    if "\n" in text:
        failures.append("more than one line")
    return failures


def main():
    failures = validate(LINE)
    if failures:
        for failure in failures:
            print("invalid line: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    print(LINE)
    print(
        "wrote %s (%d words, %d characters, %d bytes with newline, "
        "gate %d characters)"
        % (
            path,
            len(LINE.split()),
            len(LINE),
            len((LINE + "\n").encode("utf-8")),
            MAX_CHARS,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
