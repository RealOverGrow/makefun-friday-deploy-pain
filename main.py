#!/usr/bin/env python3
"""Friday-deploy one-liner: writes the entry line to $OUTPUT_DIR/entry.txt."""
import os

# Authored line: canonical late-Friday ship, named person and time,
# exact system and blast radius, ending on the action it forced.
LINE = (
    "At 4:47 Friday Dave shipped checkout v2.4.1; by 5:03, 3,812 carts "
    "were charged twice, so I cancelled my flight and took his on-call pager."
)


def main() -> None:
    # Gate: one line, 1-140 characters.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
