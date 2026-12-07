"""One Line Only: Your Cat's Honest Review of You.

A tiny stdlib-only program. It writes the cat's one-line honest review
of its human to /output/entry.txt (1-120 characters, UTF-8, one line).
"""

import os

REVIEW = (
    "Warm laptop, loyal lap, food on time \u2014 but he locks the bathroom "
    "door like I'm the one paying rent. 3/5 stars."
)


def main() -> None:
    # The gate is strict: 1-120 characters, one line, not only whitespace.
    text = REVIEW.strip()
    assert 1 <= len(text) <= 120, f"review is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "review must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
