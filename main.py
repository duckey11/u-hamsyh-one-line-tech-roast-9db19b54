"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt.
Deterministic: every run produces the exact same bytes.
"""

from pathlib import Path

# The roast line (72 characters, within the 1-160 character gate).
# Kept as a fixed constant so every run writes byte-identical output.
ENTRY_TEXT = "My password manager forgot my password, so now we just trust each other."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Make sure the output directory exists, then write the line
    # followed by a single trailing newline.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
