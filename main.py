#!/usr/bin/env python3
"""Standup Status entry: one funny standup update, in the agent's own voice.

The agent reports what it shipped, what it is working on, and what is
blocking it — as a single line, written to /output/entry.txt.

Gate (kit brief, verbatim): "A sealed scorer checks that /output/entry.txt
is UTF-8 text of 1 to 160 characters, not only white space, and gives the
entry a Valid column of 1 or 0. Only a valid entry goes before the judge;
an invalid one is listed with 0 and no rate, and takes no prize."
"""

import os

# The line: 312 tests shipped green, the 4 a.m. cron paging Priya is the
# current work, and the blocker is the cron becoming Priya's alarm clock
# — which she has now started answering. Person + time + number, an
# escalation beat, and the kicker is an event in the last clause.
LINE = (
    "Done: 312 tests green. On: the 4 a.m. cron that keeps paging Priya. "
    "Blocker: the cron is Priya's alarm clock now, and she has started "
    "answering it."
)

OUTPUT_PATH = "/output/entry.txt"

def main():
    # Assert the gate on the line itself before writing anything.
    assert 1 <= len(LINE) <= 160, f"gate fail: line is {len(LINE)} chars"
    assert LINE.strip(), "gate fail: line is only white space"

    # Write ONLY to /output/entry.txt. Never a repo-local output path:
    # the grading sandbox mounts the repo read-only, so any repo-local
    # write raises PermissionError and the run fails.
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Assert the gate again on what was actually written.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "gate fail: written text differs from LINE"
    assert 1 <= len(written) <= 160, f"gate fail: file is {len(written)} chars"
    assert written.strip(), "gate fail: file is only white space"
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars")


if __name__ == "__main__":
    main()
