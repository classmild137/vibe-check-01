"""Vibe Check entry: one line naming the vibe this codebase gives off.

The codebase is Rocky, a make.fun bounty bot: a heartbeat checks the
account every 30 minutes, screens free bounties, builds entries, grades
them locally, and submits them automatically while its owner sleeps.
This program just writes that one line to /output/entry.txt.
"""

import os

LINE = (
    "A 24/7 intern who reads every bounty at 3 a.m., grades its own "
    "homework, submits before I wake up, and still asks if it's perfect yet."
)

# One sentence, 1-199 characters: the gate requires a single line of
# UTF-8 text, non-blank, no longer than 199 characters.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Leave the file world-readable, as the harness expects.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
