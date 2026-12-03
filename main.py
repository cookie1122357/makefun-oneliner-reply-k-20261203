"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes a single funny one-line excuse for replying "k" to a
three-paragraph message to entry.txt.

The entry is a fixed string: a plain-text, single-line excuse of at
most 280 characters, in the voice of someone improvising a terrible
excuse on the spot.
"""

import os

ENTRY = (
    "I read all three paragraphs twice, typed a whole heartfelt reply, "
    "then my phone slipped mid-send and my thumb landed on k like it "
    "was the panic button."
)

LIMIT = 280


def run() -> None:
    """Validate the entry against the competition cap and write it out."""
    assert 1 <= len(ENTRY) <= LIMIT, (
        f"entry is {len(ENTRY)} characters, but the gate allows only 1-{LIMIT}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    run()
