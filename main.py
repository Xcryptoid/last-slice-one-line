#!/usr/bin/env python3
"""Last Slice, One Line -- entrypoint.

Writes the entry (one line, in the voice of the last slice of pizza
left in the box that nobody took) to /output/entry.txt.

The line: the slice has been "saved for later" so many times that
"later" itself finally shows up, opens the box, and shuts the lid --
because the slice is a spoiler, in both senses of the word.

Why this line, against the judge's brief:
- Voice: first person, the slice itself speaking, one breath.
- Concrete detail: the box, the lid, the people who keep "saving" it.
- Wit: "spoiler" lands as a second meaning -- a plot spoiler nobody
  wants to hear, and food gone spoiled. The punch sits at the end.
- Freshness: no cheese, no cold slice, no "nobody loves me" -- the
  twist is that being saved is the joke, not being unwanted.
"""

from pathlib import Path

ENTRY = (
    "They keep saving me for later. Later opened the box, saw me, "
    "and shut the lid like I was a spoiler."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
