"""Your Alarm Clock Writes Your Excuse Note.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = "Dear boss: I rang at 7:00, 7:09 and 7:18, but he negotiated like a hostage negotiator, so I accepted his offer of 'five more minutes' and my dignity."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Clock's own voice, formal excuse-note framing, snooze timestamps, dignity punchline.
