#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Final-round polish. Round 2 placed 86 of 5875 (~67.6%), so this keeps the
proven structure -- the alarm texting like a fed-up accomplice, a specific
time/meeting detail, and a duvet betrayal twist -- with fresh wording and a
harder final turn: the clock has already lied for its owner once.

Three original candidates drafted in-session:
  A. "7:45, fifth snooze. I told your 9am you're 'parking now' -- from under
     the duvet, in yesterday's shirt. Don't make me lie twice."
  B. "That's five. The duvet has full custody now, your 8:30 train left
     without you, and I'm renaming myself 'five more minutes' out of shame."
  C. "7:12, snooze five: I've drafted 'sorry, traffic' to your boss, but
     you're still horizontal and the duvet just renewed its lease on you."

Chosen: A. It stacks three concrete morning details (7:45, the 9am, the
duvet plus yesterday's shirt), escalates from snooze to an outright lie
already sent, and lands on a short final twist that makes the clock the
victim. B was rejected: custody/renaming is two jokes competing, and the
train detail is less universal than a meeting. C was rejected: "renewed
its lease" is cute but softer, and a drafted text is weaker than a lie
already delivered.

Output contract (program/v1): write one line, 1-139 characters, to
entry.txt inside MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = (
    "7:45, fifth snooze. I told your 9am you're 'parking now' "
    "— from under the duvet, in yesterday's shirt. "
    "Don't make me lie twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate: UTF-8 text of 1-139 characters, one line, not only whitespace.
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
