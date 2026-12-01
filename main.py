"""Release Notes From Real Life — make.fun entry.

Writes a single brutally honest changelog line to /output/entry.txt.
Uses only the Python standard library.

The line is exactly 98 characters: a v2.0 fix for the classic
"I'll be there in 5 minutes" bug, now honestly displaying 45 minutes.
"""

import os

ENTRY = "v2.0: Fixed a bug where I said 'I'll be there in 5 minutes.' It now correctly displays 45 minutes."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
