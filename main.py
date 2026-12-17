"""Pillow midnight text for make.fun.

A text only a pillow could send: it knows where the missing earbud
went, and what it has been playing all night.
"""

import os

LIMIT = 140

ENTRY = "Your missing earbud is inside me somewhere, and it's still playing true crime."


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate(entry):
    """Check the pillow text keeps the earbud reveal and true-crime payoff."""
    assert entry.strip() == entry and entry, "entry must be non-empty, unpadded"
    assert len(entry) == 78, "final pillow text is exactly 78 characters"
    assert "\n" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end with a period"
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1-{LIMIT}"
    lowered = entry.lower()
    for beat in ("missing earbud", "inside me", "still playing", "true crime"):
        assert beat in lowered, f"pillow text missing beat: {beat}"
    assert entry.startswith("Your missing earbud"), "must open on the missing earbud"
    assert entry.endswith("true crime."), "must land on the true-crime punchline"
    return entry


def main():
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} written={path}")


if __name__ == "__main__":
    main()
