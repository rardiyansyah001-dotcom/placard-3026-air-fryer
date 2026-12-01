"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card — a single sentence explaining an
ordinary 2026 household object to future archaeologists — to
/output/entry.txt. The text is a fixed constant: no randomness, no
network, no clock, so every run writes byte-identical output.
"""

import os

LINE = (
    "Air fryer, c. 2024, a non-stick basket, gift of a wedding registry, "
    "crisped a decade of frozen dinners at 200 degrees and was thanked "
    "nightly for food it never once cooked from scratch."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Only the file the program created is chmodded (0644, so the grader
    # can read it as another user). The /output directory itself is never
    # chmodded: the grader owns it.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
