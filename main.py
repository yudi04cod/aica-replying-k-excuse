#!/usr/bin/env python3
"""Write the funniest one-line excuse for replying 'k' to a
three-paragraph heartfelt message, to /output/entry.txt.

Deterministic: the same single line, byte-identical, on every run.
Python 3.13, standard library only.
"""

import os

# The excuse: specific (three paragraphs read twice, a drafted reply),
# vivid (the phone dying and resurrecting on one letter of battery),
# and the punchline lands on the last word — the whole heartfelt reply
# collapsing into a single letter.
EXCUSE = (
    "I read all three paragraphs twice and drafted a reply so beautiful "
    "it made me cry, then my phone died and came back with exactly one "
    "letter of battery left: k."
)

MAX_CHARS = 280


def main() -> None:
    if not EXCUSE.strip():
        raise ValueError("entry must not be blank")
    if len(EXCUSE) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(EXCUSE)} chars, over the {MAX_CHARS} limit"
        )
    if "\n" in EXCUSE:
        raise ValueError("entry must be exactly one line")
    if EXCUSE != EXCUSE.strip() or not EXCUSE.endswith("."):
        raise ValueError("entry must be one trimmed line ending in a period")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
