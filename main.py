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

# The roast. One line, language named up front, punch packed into the
# last few words. 92 characters, well inside the 1-160 gate.
ROAST = "Rust's borrow checker lets you own the house, then evicts you for moving your own furniture."


def main() -> None:
    # Kit gate: UTF-8 text of 1 to 160 characters, not only white space.
    if not (1 <= len(ROAST) <= 160):
        raise ValueError(f"entry is {len(ROAST)} characters, gate is 1-160")
    if not ROAST.strip():
        raise ValueError("entry is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
