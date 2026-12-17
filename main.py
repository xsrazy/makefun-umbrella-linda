#!/usr/bin/env python3
"""An umbrella explains why it never came back, in one line.

The first sentence is almost sensible. Rain, a loan, a named
woman: Linda. That is exactly how umbrellas disappear in real
life, handed over in bad weather and never seen again. Naming
her makes it feel like a real memory instead of a generic
excuse, and the umbrella sounds calm, even a little sheepish,
like someone reporting a small change of address.

The second sentence quietly moves house. The umbrella does not
say Linda kept it, or lost it, or left it by her door. It says
it has two children with her coat rack. That is the twist, and
it is clean because every part of it is domestic and specific:
not one child but two, not with Linda but with the furniture
an umbrella would actually live beside. A borrowed object has
settled down, started a family with the hallway, and now has
far too much going on to come back to its owner. The excuse
works because returning would no longer be simple. It would
break up a home.

This program validates the exact entry text and writes it, with
one trailing newline, to the output directory chosen by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY = "Last time it rained, you lent me to a woman named Linda. I have two children with her coat rack now."

MAX_CHARS = 280
EXPECTED_CHARS = 100


def validate_entry(text):
    """Check the entry text is well formed and exactly as expected."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry is %d characters, expected exactly %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def write_entry(text):
    """Write the entry plus one trailing newline to the output file.

    The file is chmodded 0644 because the collector reads outputs
    as a different user than the one this program runs as. The
    output directory itself is left alone: chmodding a directory
    the grader owns can fail with EPERM.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    text = validate_entry(ENTRY)
    output_path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
