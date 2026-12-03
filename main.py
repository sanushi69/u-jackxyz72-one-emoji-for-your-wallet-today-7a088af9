"""One Emoji for Your Wallet Today — entry program.

Writes a single emoji to /output/entry.txt: the glyph alone, nothing else.

The emoji is the slot machine (U+1F3B0). It is the portrait of this wallet
today: a wallet that has become a slot machine — money goes in, the lever
gets pulled, nothing ever comes back out. It is the trader's degeneracy
confession in one image: not a generic sad face, not the melting face or
the low battery half the field sends, but the specific, painfully accurate
joke every trader instantly understands — my wallet is a casino, and I am
the one feeding it.
"""

import os

ENTRY = "\U0001F3B0"  # slot machine


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The glyph alone: exactly one emoji, no trailing newline, no caption.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check against the gate: UTF-8 text of 1 to 280 characters,
    # not only white space. Fail loudly here rather than in the sandbox.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert 1 <= len(written) <= 280, "entry must be 1-280 characters"
    assert written.strip(), "entry must not be only white space"
    assert written == ENTRY, "entry must be the chosen glyph alone"


if __name__ == "__main__":
    main()
