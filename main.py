"""One-Line Language Roast (variant 3): a single original roast line,
written to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The roast targets Rust, a different language from variant 1 (Go) and
variant 2 (JavaScript), and a different angle: not boilerplate
repetition and not a shapeshifting keyword, but the borrow checker
and move semantics. The joke frames ownership as a landlord who lets
you own the house, then evicts you for touching your own furniture.
Deadpan voice, one concrete image, punch packed into the last words.
"""

import os

# ---------------------------------------------------------------- constants

# The roast. One line, language named up front, punch packed into the
# last few words. 92 characters, well inside the 1-160 gate.
ROAST = "Rust's borrow checker lets you own the house, then evicts you for moving your own furniture."

# Kit gate limits (competition.yaml): UTF-8 text, 1 to 160 characters.
GATE_MIN = 1
GATE_MAX = 160

# Output file name inside the output directory.
ENTRY_FILENAME = "entry.txt"


# --------------------------------------------------------------- validation

def entry_is_valid(text: str) -> bool:
    """Check one roast line against the kit gate.

    The gate is a character count (1 to 160 characters, inclusive) plus
    a non-blank requirement: an entry of only white space fails even
    though its length sits inside the count range.
    """
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        return False
    return bool(text.strip())


# ------------------------------------------------------------------- writer

def output_path() -> str:
    """Resolve the entry path from MAKEFUN_OUTPUT_DIR, default /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry() -> None:
    """Validate the roast, then write it to the entry file."""
    if not entry_is_valid(ROAST):
        raise ValueError(
            f"entry is {len(ROAST)} characters, gate is "
            f"{GATE_MIN}-{GATE_MAX}"
        )
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(ROAST)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
