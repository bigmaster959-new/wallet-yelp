"""Your Wallet's One-Line Yelp Review of Your Spending — make.fun entry.

Writes a single original wallet's-eye Yelp review to /output/entry.txt.
The wallet is fond of its owner and tired of his payday apologies:
a late-night candle, a meditation app nobody opens, and a regular
who keeps coming back for more.

The program validates its own output against the competition gate
before finishing: the file must be UTF-8 text of 1 to 199 characters,
a single line, and not only white space.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ He apologizes to me every payday, then spends like "
    "the apology was a coupon: a $42 'Reset' candle at 2:13am and "
    "a renewing meditation app unopened since March. Sweet man. Terrible regular."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not text.strip():
        raise ValueError("review must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text.strip():
        raise ValueError("review must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    # Re-read what was written and re-check it, so a bad write cannot slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != REVIEW:
        raise ValueError("written output does not match the review")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars, gate OK")
    print(written)


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
