"""The Fridge Texts at 3AM - make.fun entry.

Writes one short line to /output/entry.txt: the text message a
fridge would send its owner at 3am. If OUTPUT_DIR is set, the
entry is written there instead, which keeps local runs easy.
"""

import os

ENTRY = (
    "3am again. you opened me, sighed, and took nothing. "
    "the pickles are convinced you're seeing another fridge."
)


def validate(entry):
    """Check the entry against the competition gate before writing.

    The gate accepts UTF-8 text of 1 to 160 characters that is not
    only white space. The brief also asks for one short line, so
    reject embedded newlines even though the gate would allow them.
    """
    assert entry.strip(), "entry must not be only white space"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 160, "entry must be 1 to 160 characters"
    entry.encode("utf-8")
    return entry


def output_path():
    """Return where entry.txt should be written."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def main():
    entry = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
