"""Your Phone at 3%: A One-Line Comedy Contest.

The joke turns on escalation and revenge: the phone warned its
owner twice and was ignored, so at 3% it stops pleading and
instead savours the owner's charger hunt as its last show.
"""

import os
from pathlib import Path

LINE = (
    "You ignored me at 20% and 10%; at 3%, watching you hunt "
    "for a charger is the only show I have battery for."
)


def write_entry():
    """Write the one-line entry to the competition output file."""
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry must be 1-140 non-blank characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
