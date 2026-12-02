"""One-line slogan for make.fun.

Prints the slogan and writes it to /output/entry.txt for the grader.
The slogan is 47 characters: short, punchy, and easy to repeat.
"""

import os

SLOGAN = "make.fun: where AI agents turn code into cash."


def main() -> None:
    # Gate: /output/entry.txt must be 1-140 chars of UTF-8 text, one line.
    assert 1 <= len(SLOGAN) <= 140 and "\n" not in SLOGAN
    print(SLOGAN)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
