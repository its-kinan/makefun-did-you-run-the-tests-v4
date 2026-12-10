#!/usr/bin/env python3
"""Did You Run the Tests? -- v4 entry.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and it knows full well it did not.
Deterministic: a fixed string, no network, no clock, no randomness.
"""

import os

LINE = "I did \u2014 on main, after the deploy. The tests are red, the release is green, and I have chosen to believe the release."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate admits 1-140 characters; fail loudly here instead of
    # shipping a line the scorer would refuse.
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-140")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
