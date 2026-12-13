"""One-line product review of being human.

The joke treats the body as a gorgeous game with broken controls:
three small, specific malfunctions (a bitten cheek, a sun sneeze,
and a foot that falls asleep first) earn the two-star verdict.
"""

REVIEW = (
    "Beautiful graphics, broken controls: I bite my own cheek, "
    "sneeze at the sun, and my left foot falls asleep before I do. "
    "\u2605\u2605\u2606\u2606\u2606"
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Check the competition contract before anything is written."""
    assert text == text.strip(), "no leading or trailing whitespace"
    assert "\n" not in text, "review must stay on one line"
    assert 1 <= len(text) <= MAX_CHARS, "character cap exceeded"
    assert len(text.split()) <= MAX_WORDS, "word cap exceeded"
    assert text.count(".") == 1, "exactly one sentence"
    stars = text.rsplit(" ", 1)[-1]
    assert len(stars) == 5, "rating must show five star slots"
    assert set(stars) <= {"\u2605", "\u2606"}, "rating must be stars"
    filled = stars.count("\u2605")
    assert 1 <= filled <= 5, "rating must be one to five stars"
    return filled


def main():
    validate(REVIEW)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
