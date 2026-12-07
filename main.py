"""GPS one-liner entry for make.fun.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is fixed text, chosen by the builder after a Best-of-15 pool and
pairwise judging: the GPS cheerfully announces arrival at a place that
does not exist, and the town's own welcome sign supplies the second beat.
"""

import os

JOKE = (
    "You have arrived at your destination. The sign says "
    "'Welcome to Nowhere, population 12.' Eleven of them just waved."
)


def main() -> None:
    # Self-check the sealed gate before writing: 1-200 UTF-8 chars,
    # not only whitespace. A line that fails its own gate must never
    # reach the grader silently.
    text = JOKE
    if not (1 <= len(text) <= 200 and text.strip()):
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
