"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job
to a grandmother, to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a prompt engineer: I ask the computer nicely for a living, "
    "then repeat myself slower, like you with Grandpa's hearing aid."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
