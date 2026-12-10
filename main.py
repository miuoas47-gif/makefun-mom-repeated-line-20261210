"""Write one line -- the sentence Mom texts in all caps every single time.

Reads no files, uses no network, no randomness, no timestamps: the output
is byte-identical on every run.
"""

import os

LINE = "CALL ME WHEN YOU GET THERE. I DON'T CARE IF IT'S 2AM, I WILL NOT SLEEP UNTIL I HEAR YOUR VOICE."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
