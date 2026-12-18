"""Cat's Out-of-Office — make.fun text entry.

Prints the entry line and also writes the exact same text to
/output/entry.txt, which is where the grader reads it.
"""

# Construction notes:
# - The joke lands in three beats: bureaucratic opener, physical evidence
#   of the review (desk, keyboard, 14 minutes), then the flat refusal.
# - "I do not." mirrors "The human returns Tuesday." so the last three
#   words do all the work; nothing after them would help.

import os

ENTRY = (
    "Out of office: I have reviewed your email, knocked it off the desk, "
    "and sat on the keyboard for 14 minutes. The human returns Tuesday. "
    "I do not."
)

OUTPUT_PATH = "/output/entry.txt"


def char_count():
    """Return the entry length, for a quick self-check against the cap."""
    return len(ENTRY)


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY to path, creating the directory; tolerate OSError."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local runs may not have a writable /output; printing still counts.
        pass


def main():
    print(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
