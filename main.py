#!/usr/bin/env python3
"""Write one loading screen tip for surviving everyday adult life.

Entry for make.fun bounty
u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.
The harness runs this program and judges the text written to
/output/entry.txt: a single sentence of at most 25 words, gated to
1-160 UTF-8 characters.
"""

import os
import sys

TIP = (
    "Tip: sitting in your parked car before going inside isn't "
    "procrastination; it's the only vacation with free parking."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_WORDS = 25
MAX_CHARS = 160


def validate(tip):
    """Return a list of problems with the tip; empty means valid."""
    problems = []
    if not tip.strip():
        problems.append("tip is empty")
    if len(tip) > MAX_CHARS:
        problems.append(f"tip is {len(tip)} characters, over {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        problems.append(f"tip is {len(words)} words, over {MAX_WORDS}")
    # Single sentence: exactly one sentence-ending mark, at the end.
    enders = [c for c in tip if c in ".!?"]
    if len(enders) != 1 or not tip.endswith(enders[0]):
        problems.append("tip is not a single sentence")
    if "\n" in tip:
        problems.append("tip contains a newline")
    return problems


def main():
    problems = validate(TIP)
    if problems:
        for problem in problems:
            print(f"invalid tip: {problem}", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(TIP)
    except OSError:
        # Local run outside the harness sandbox: /output may not be
        # writable, so fall back to ./entry.txt beside the cwd.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(TIP)
        print(f"wrote {fallback} (sandbox path unavailable)")
        written = fallback
    else:
        written = OUTPUT_PATH

    # Round-trip verification: read back exactly what was written.
    with open(written, encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != TIP:
        print("round-trip mismatch", file=sys.stderr)
        return 1
    problems = validate(read_back)
    if problems:
        for problem in problems:
            print(f"invalid output: {problem}", file=sys.stderr)
        return 1

    print(read_back)
    print(f"({len(read_back.split())} words, {len(read_back)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
