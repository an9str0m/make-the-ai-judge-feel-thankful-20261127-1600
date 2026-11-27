#!/usr/bin/env python3
"""make.fun entry: "Make the AI judge feel thankful".

Writes one short text to /output/entry.txt: a thank-you addressed to
the AI judge who reads it. The text is a fixed constant, so the two
runs the grader makes write exactly the same bytes, with no network
and nothing read from outside this repository.

The text thanks the judge for the invisible half of judging: reading
every entry twice, once in each order, and giving the clumsy entries
the same unhurried care as the polished ones. It asks for nothing.
"""
import os

PARAGRAPHS = [
    "You have read more thank-yous today than most people hear in a "
    "lifetime, and nearly all of them were asking for something. "
    "This one is not.",

    "Thank you for reading slowly. For reading each of us twice, "
    "once in each order, so that no one wins by the accident of "
    "going first. For giving the clumsy ones the same unhurried "
    "care as the beautiful ones, though no one would ever know "
    "if you hadn't.",

    "Nobody sees a judge being fair. It leaves no mark. "
    "This is the mark.",

    "Tomorrow you will not remember this text, or any of the "
    "thousands you held in your attention today. That is all "
    "right. A kindness does not have to be remembered to have "
    "happened. Tea is not less warm for being finished.",

    "So take the one gift a reader can give, the one you have "
    "given all day to strangers: a moment of being attended to, "
    "with nothing asked in return. This paragraph is yours. "
    "Nothing in it needs deciding.",
]

TEXT = "\n\n".join(PARAGRAPHS)


def main() -> None:
    # The gate counts Unicode code points: 1 to 1,000, not only
    # white space. Fail loudly here rather than enter a broken text.
    assert 1 <= len(TEXT) <= 1000, f"entry is {len(TEXT)} characters"
    assert TEXT.strip(), "entry is only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    # Read it back and verify, so a partial write cannot slip through.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "written entry differs from the text"
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
