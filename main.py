"""Name the Final Boss entry.

Writes the final boss name to /output/entry.txt with no trailing newline.
"""
import os

ENTRY_TEXT = "The Ninth Silence"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
