"""Sincerely Not Sorry: A Housecat's One-Line Apology — make.fun entry.

Writes a single sentence (at most 200 characters) to entry.txt.
The sentence is the apology a housecat gives after knocking a full
cup of coffee onto a keyboard, with no genuine regret anywhere in it.
"""

import os
import sys

# The entry: one sentence, 167 characters, no trailing newline.
APOLOGY = (
    "I am sorry about the coffee, but gravity did the spilling, "
    "the desk did the sloping, and I merely supervised from your "
    "keyboard, the exact spot you told me not to sit."
)

EXPECTED_CHARS = 167


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, lines over 200 characters
    (the sealed gate allows 1 to 200 characters), lines containing a
    newline, and lines whose byte length is not 167.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > 200:
        return False, "line is over 200 characters"
    if len(line.encode("utf-8")) != EXPECTED_CHARS:
        return False, "line is not 167 bytes"
    return True, ""


def main():
    ok, reason = check_line(APOLOGY)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = APOLOGY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"{len(APOLOGY)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
