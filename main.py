"""Entry for "It Works on My Machine: One Line Excuse" (make.fun).

Writes one line -- the excuse after "it works on my machine" -- to
/output/entry.txt and nothing else. Standard library only.
"""

import os

LINE = (
    "It worked at 2:47 a.m. on my laptop because it was the only machine "
    "on Earth with the undocumented env var STAGING=local set since March. "
    "The CEO was watching when it died everywhere else."
)


def main() -> None:
    # Self-check the gate: the entry must be 1-200 characters, not only
    # whitespace. Fail loudly instead of submitting an invalid line.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line outside the 1-200 character gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
