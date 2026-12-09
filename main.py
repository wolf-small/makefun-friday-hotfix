#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit subject for a Friday 5 PM
production hotfix -- to <output>/entry.txt. The output directory comes
from MAKEFUN_OUTPUT_DIR when the harness sets it, otherwise /output.

The line names what broke (the Friday deploy) and that it is fixed
(revert), in as few hard words as possible; the wit comes from the hour
itself -- checkout has to survive a weekend with nobody around to fix
it again. No filler, no ticket noise, no exclamation marks.
"""

import os
import stat

# One line, 59 characters: a real commit subject a tired engineer can
# read at a glance in the log at 5 PM on a Friday.
ENTRY = "hotfix: revert Friday deploy, checkout survives the weekend"


def main() -> None:
    # Gate check, mirroring the scorer: one line, 1-100 chars, not blank.
    line = ENTRY.strip()
    assert "\n" not in line and 1 <= len(line) <= 100, "entry violates gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
