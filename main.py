"""The Worst Sentence in a Code Review.

Writes one line -- the single worst sentence someone could hear in a
code review -- to /output/entry.txt, exactly as the competition's gate
requires: UTF-8 text of 1 to 280 characters, not only white space.

Standard library only; deterministic (same output on every run).
"""

import os

LINE = "This TODO says 'fix later', and git blame says you wrote it in 2021."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
