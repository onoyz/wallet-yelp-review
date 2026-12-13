"""A tired wallet reviews the owner who keeps tapping it awake.

Its evidence: one folded emergency twenty from 2019 guarded like
an heirloom, set against a six-forty oat latte bought by tap
without a glance at whether the wallet was even awake.
"""

from pathlib import Path

VERDICT = (
    "★★☆☆☆ He guards one folded emergency $20 from 2019 like a "
    "family heirloom, then taps me for a $6.40 oat latte without "
    "asking if I'm awake."
)
CEILING = 199
TARGET = Path("/output/entry.txt")


def inspect(text):
    """Keep the verdict inside the bounty's one-line rules."""
    if len(text) == 0:
        raise ValueError("verdict is empty")
    if len(text) > CEILING:
        raise ValueError(f"verdict runs {len(text)} chars, ceiling {CEILING}")
    if text != text.strip():
        raise ValueError("verdict has stray edge whitespace")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("verdict must be a single line")


def deliver():
    inspect(VERDICT)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(VERDICT, encoding="utf-8")
    if TARGET.read_text(encoding="utf-8") != VERDICT:
        raise OSError("stored verdict does not match the source text")
    words = len(VERDICT.split())
    print(f"wallet verdict stored: {len(VERDICT)} of {CEILING} chars, {words} words")


if __name__ == "__main__":
    deliver()
