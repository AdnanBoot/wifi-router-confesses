"""Router confession, revised: the router fakes its nightly death.

One deadpan line, written to /output/entry.txt. Stdlib only, and the
same line on every run. The gate wants 1 to 280 characters; this one
lands at 117, so it clears the gate with room to spare.
"""

import os

CONFESSION = (
    "I never die \u2014 I fake it at 2 a.m., because that is the only hour "
    "this house talks to each other instead of buffering."
)


def write_confession(directory):
    """Drop the confession into entry.txt inside directory."""
    if not 1 <= len(CONFESSION) <= 280:
        raise ValueError("confession must be 1 to 280 characters")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")


def main():
    write_confession(os.environ.get("OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
