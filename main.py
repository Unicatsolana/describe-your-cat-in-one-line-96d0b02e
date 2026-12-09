"""Describe Your Cat in One Line — judged-text entry.

Writes exactly one line to entry.txt in the output directory
(default /output, or the directory given as the first argument).
Deterministic, standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "Miso is a one-fanged tabby with a kinked tail who drowns stolen "
    "hair ties in her water bowl, then yowls through the dark to "
    "deliver the wet corpse to my pillow."
)


def main() -> None:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
