"""One-Star Earth: An Alien's Verdict — make.fun bounty entry v2.

Deterministic, stdlib-only. Writes the alien's one-star review of Earth
to /output/entry.txt.
"""

REVIEW = (
    "Every local stares at a glowing rectangle through dinner, even while "
    "talking to the person beside them. One star; I travelled forty "
    "light-years for a conversation and got a screensaver."
)


def validate_entry(text):
    """Enforce the bounty entry rules: 1-250 chars, max 2 sentences,
    non-whitespace, valid UTF-8."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 250:
        raise ValueError("entry must be 1-250 chars, got %d" % len(text))
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) > 2:
        raise ValueError("entry must be at most 2 sentences")
    return True


def main():
    """Write the review to /output/entry.txt."""
    import os

    validate_entry(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print("Wrote /output/entry.txt (%d chars)" % len(REVIEW))


if __name__ == "__main__":
    main()
