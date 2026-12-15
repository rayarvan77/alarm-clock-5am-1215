"""The 5 A.M. Alarm Clock Text-Off — one line, ending with a period.

Drafting notes:
- Rejected: every snooze-button joke. The brief names that material
  as the familiar stuff to beat, so touching it loses on freshness.
- Rejected: the alarm clock threatening or insulting the owner.
  Funny once, but half the field will send a mean alarm clock.
- Rejected: motivational-poster voice ("rise and grind"). It reads
  as the thing being mocked, not the mockery itself.
- Kept: future-self guilt. The clock is not the enemy — it is just
  reporting that another version of you already did the run and is
  annoyed about it. That angle is fresh, it is relatable to anyone
  who set a 5 a.m. alarm with evening optimism, and it lands
  without explaining itself.
- Hard rules from the kit: 1-140 characters and the line must end
  with a period, so both are asserted before writing.
"""

import os

# Gate: 1-140 UTF-8 characters, not only whitespace, ends with ".".
MAX_CHARS = 140

# Revision after a first local run: "them" instead of "him" so every
# reader's future self fits, and the line still ends with a period.
LINE = (
    "It's 5 a.m. — your future self already went for that run "
    "and is furious you made them do it alone."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    assert text.endswith("."), "line must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
