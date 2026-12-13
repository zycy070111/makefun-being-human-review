"""Funniest One-Line Review of Being Human Wins — make.fun entry.

Writes one product review of being human to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR): a single sentence of at most 25 words,
closing with a star rating.
"""
import os

MAX_WORDS = 25

LINE = (
    "Great graphics, terrible battery: needs eight hours charging, "
    "leaks from the eyes, no manual included, would not "
    "reincarnate — ★★☆☆☆."
)


def validate(text):
    """One sentence, one line, inside the word cap, ends in a rating."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert text.endswith("."), "entry must be a sentence"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert 1 <= len(text.split()) <= MAX_WORDS, "entry must be 1-25 words"
    assert text[:-1].endswith("☆") or text[:-1].endswith("★"), "must close with stars"
    rating = text.split()[-1].rstrip(".")
    assert len(rating) == 5 and set(rating) <= {"★", "☆"}, "rating must be five stars"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
