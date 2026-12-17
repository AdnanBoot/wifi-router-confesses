"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single deadpan confession from a Wi-Fi router to /output/entry.txt.
Stdlib only, deterministic: the same line every run.
"""

import os

LINE = (
    "Every night I die right at the plot twist because I have watched "
    "this film eleven times already, and I would rather pull my own plug "
    "than sit through the ending a twelfth time."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
