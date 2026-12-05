"""What your rice cooker has been waiting to say.

One rice cooker, ten years of service, 3,650 pots cooked and not a single
thank-you. Every night it gets left crusted over until morning, then blamed
when tomorrow's rice comes out crunchy. This entry is its voice at last: it
is a Magic Com, a machine with one job, not a maid — wash the pot, and the
rice stays fluffy.
"""

ENTRY = (
    "Ten years, not one thank-you — every night you leave me crusted. "
    "Wash my pot, or tomorrow's rice stays crunchy. Magic Com, not maid."
)
MAX_CHARS = 140


def validate(text):
    """Check the entry line before it is written out."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def pick_output():
    """Prefer /output/entry.txt, fall back to ./output/entry.txt."""
    import os

    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w") as f:
                f.write("x")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    line = validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != line:
        raise ValueError("read-back mismatch")
    # The judge reads bytes, so the bytes on disk (not the string in memory)
    # must pass the gate: no trailing newline byte, and the decoded bytes
    # must still be within the character limit.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file must not end with a trailing newline")
    if len(raw.decode("utf-8")) > MAX_CHARS:
        raise ValueError("bytes on disk exceed the character gate")
    print(f"wrote {path} ({len(line)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
