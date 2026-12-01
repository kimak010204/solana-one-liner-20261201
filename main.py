"""Write the chosen Solana one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is a single line of copy pitching the Solana network to someone
who has never used it. It names something real the network does well
(sub-second settlement of a payment), in plain words, with no mention of
any coin, price, or return.

Deterministic: every run writes exactly the same bytes. Standard library
only, no network access.
"""

import os

ENTRY = "Solana settles a payment before your card reader finishes beeping."


def main() -> None:
    # Gate: the entry must be 1-200 characters of real text, one line only.
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert text == ENTRY, "entry must match the chosen line exactly"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
