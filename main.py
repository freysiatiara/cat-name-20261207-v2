"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That.

Writes a single line of plain text — the cat's name and the real reason
behind it — to /output/entry.txt (or the path resolved below).
Standard library only.
"""

import os

ENTRY_TEXT = (
    "My cat is called Domino because he cleared a whole shelf of glasses "
    "in one sitting, left to right, then sat down to watch them fall."
)


def resolve_output_path():
    """Resolve where entry.txt goes.

    Priority: ENTRY_OUTPUT env var, then OUTPUT_DIR / MAKEFUN_OUTPUT_DIR
    joined with entry.txt, then /output/entry.txt, falling back to the
    directory holding this script if /output is not writable.
    """
    direct = os.environ.get("ENTRY_OUTPUT")
    if direct:
        return direct

    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")

    default = os.path.join(os.sep, "output", "entry.txt")
    try:
        os.makedirs(os.path.dirname(default), exist_ok=True)
        probe = os.path.join(os.path.dirname(default), ".write_probe")
        with open(probe, "w") as handle:
            handle.write("")
        os.remove(probe)
        return default
    except OSError:
        return os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )


def validate_entry_text(text):
    """Validate the generated entry text before it is written.

    The entry must be encodable as UTF-8, 1-280 characters long, and not
    whitespace only. Raises SystemExit with a clear message otherwise.
    """
    if not isinstance(text, str) or not text.strip():
        raise SystemExit("entry text must be non-empty plain text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit("entry text is not valid UTF-8: %s" % exc) from exc
    if len(text) > 280:
        raise SystemExit(
            "entry text is %d characters, over the 280 limit" % len(text)
        )


def main():
    validate_entry_text(ENTRY_TEXT)
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
