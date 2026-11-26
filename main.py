#!/usr/bin/env python3
"""Five Seconds to Explain the Glass.

Writes the single sentence a house cat would say in the five seconds
after sweeping a glass off the table, to /output/entry.txt.

Pure Python standard library, deterministic: the same text every run.
"""

import os

# The cat's defence: one sentence, 132 characters, in the cat's own
# voice. No apology, no confession -- the glass was squatting in the
# sunbeam and got evicted, with the floor's full cooperation.
TEXT = (
    "The glass parked itself in my sunbeam and refused to move, "
    "so I served the eviction notice with one paw and the floor "
    "signed for it."
)


def main() -> None:
    # Self-check the gate before writing: the sealed scorer requires
    # UTF-8 text of 1 to 200 characters, not only white space, and the
    # judge reads a single sentence. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    if not 1 <= len(TEXT) <= 200 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-200 character gate")
    if TEXT.count(".") != 1 or not TEXT.endswith("."):
        raise SystemExit("entry text is not exactly one sentence")
    # The grader runs this in a sandbox and reads /output/entry.txt.
    # Locally, /output may not be writable, so fall back to a
    # ./output directory next to the working directory.
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
