"""Best One Line of Python -- entry program (standard library only).

Writes the final one-liner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The one-liner rotates a 3x3 matrix 90 degrees clockwise without any
rotation code at all: it reverses the rows, then transposes with zip(*...).
Reverse + transpose composes into a rotation -- the line never rotates,
it flips and transposes, and the rotation is the punchline.
"""

import os

LINE = "print(list(zip(*[[1,2,3],[4,5,6],[7,8,9]][::-1])))"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Self-check: the entry must be exactly one valid Python line, 1-500 chars.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 500, "entry must be 1-500 characters"
    compile(LINE, "<entry>", "exec")  # raises SyntaxError if the line is invalid
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
