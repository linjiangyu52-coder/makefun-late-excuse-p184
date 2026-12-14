"""Write one funny single-sentence excuse for being late.

Design notes, from studying past winning one-liners: they tend to
pair a concrete everyday object with a small, specific cost, then
end on a clause that raises the stakes instead of explaining the
joke. This entry follows that shape with a fresh angle: a shoe
hidden in the freezer, a two-cookie ransom, and a pea-scented foot
as the lingering evidence. It avoids the crowded clusters (alarm
clocks, traffic, robot vacuums, car keys) so it reads as its own
excuse rather than a variation on a familiar one.

The competition gate requires /output/entry.txt to hold UTF-8 text
of 1 to 160 characters, so the line is validated before writing.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late: my daughter hid my left shoe in the freezer, "
    "charged me two cookies to reveal it, and now my foot smells "
    "faintly of peas."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Fail loudly if the line would miss the gate or the brief."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be a single sentence ending in a period")


def write_entry(path: str = OUTPUT_PATH) -> str:
    validate(EXCUSE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    return EXCUSE


def main() -> int:
    line = write_entry()
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
