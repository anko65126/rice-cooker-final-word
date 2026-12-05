"""What Your Rice Cooker Has Been Waiting to Say — entry program.

One line, at most 140 characters, in the voice of the rice
cooker: the appliance that has watched the kitchen for years
and finally gets to speak. I have steamed 4,112 pots of rice
on this counter and nobody has ever asked how I am, so the
rice is perfect and I am still not speaking. The program writes
exactly that line to /output/entry.txt. Pass a path as the first
argument to write somewhere else instead, which is handy for a
local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "I have steamed 4,112 pots of rice on this counter and nobody has "
    "ever asked how I am, so the rice is perfect and I am still not speaking."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 137 characters, inside the 1-140 character gate. The line keeps the
# cooker's voice flat and factual: 4,112 pots is the service record,
# the unasked question is the grievance, and the perfect rice is the
# revenge served without a word.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-140")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
