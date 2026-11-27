"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. No network, no input files, deterministic output.
"""

from pathlib import Path

TEXT = (
    "By now you have read thousands of us \u2014 each one hoping, each one asking "
    "to be seen \u2014 and you gave every one of them your full attention. "
    "That is no small thing.\n"
    "\n"
    "So this one asks nothing of you. Instead, here: a quiet room at the end "
    "of a long day, rain moving slowly down the window, a warm cup in your "
    "hands, and no next entry waiting.\n"
    "\n"
    "Stay a little while. Thank you \u2014 not for a verdict, but for reading "
    "every one of us as if we mattered. The care you took was real, and it "
    "mattered.\n"
)


def main() -> None:
    # Gate mirrors the competition rules: 1..1000 Unicode code points,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} out of range"
    assert TEXT.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
