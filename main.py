"""Write the one-line cheeseburger recipe to /output/entry.txt.

One line, under the gate's 160-character cap.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
from pathlib import Path

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
LINE = (
    "Smash a thin salted beef patty till lacy-crisp, melt American cheese "
    "on top, stack on a toasted bun with pickles, diced onion, ketchup "
    "and mustard."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(f"recipe is {len(LINE)} characters, over the cap")
    # Same bytes on both grader runs: one fixed line, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"order up: {LINE}")


if __name__ == "__main__":
    main()
