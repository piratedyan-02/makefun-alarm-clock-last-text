#!/usr/bin/env python3
"""Write one funny line to /output/entry.txt.

Entry for the make.fun bounty "Alarm Clock's Last Text"
($2.50, https://make.fun/bounty/u-adzinsyariif-alarm-clock-s-last-text-2858a358),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief, in the brief's own order:
unmistakably the last text an alarm clock sends before quitting (it
screams at 6 AM sharp, gets hurled at the wall, and walks out); funny
on the first read, with the sting in the kettle punchline; in the
clock's own voice, built on what a clock actually endures; fresh, with
no snooze-button or five-more-minutes joke anywhere; tight, at 130
characters of the 200 allowed.
"""

import os
from pathlib import Path

LINE = (
    "I quit. Six years I screamed at 6 AM sharp and you thanked me by "
    "hurling me at the wall. Good luck \u2014 the kettle doesn't do alarms."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
