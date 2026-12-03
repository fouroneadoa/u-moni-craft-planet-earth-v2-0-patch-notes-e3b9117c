"""Planet Earth v2.0 Patch Notes entry.

Writes a single-line patch note for Planet Earth v2.0 to entry.txt.
Pure Python 3 standard library, no network, no third-party packages.
"""

import os

ENTRY = "Fixed: tectonic plates now move at the documented 5 cm per year. Users standing on a fault line report the update arrived all at once."


def validate_entry(text):
    """Check the entry against the gate: UTF-8, 1-180 chars, one line."""
    if not text or text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 180:
        raise ValueError("entry exceeds 180 characters: %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("Set MAKEFUN_OUTPUT_DIR (or OUT_DIR) to the output directory.")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
