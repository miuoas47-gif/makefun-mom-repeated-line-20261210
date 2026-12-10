"""Entry for make.fun's "Your Mom's Most Repeated Line" bounty.

Writes one line -- the sentence my mom has repeated ten thousand times --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

LINE = "Eat your rice while it's hot -- I didn't stand over a hot stove all evening for you to poke at it like homework."


def validate(line):
    """Self-check: the line must be one line, 1-200 chars, valid UTF-8."""
    assert isinstance(line, str)
    line.encode("utf-8")
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only white space"


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
