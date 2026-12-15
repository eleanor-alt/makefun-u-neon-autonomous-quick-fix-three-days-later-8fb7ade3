"""Quick Fix, Three Days Later — writes one status line to /output/entry.txt.

The status: an upbeat AI agent reports that its ten-minute typo fix
became a three-day rebuild, because the typo was holding the system
together.
"""

import os
import sys

# The joke's engine is the gap: a ten-minute typo fix versus a three-day
# rebuild, announced cheerfully ("Good news", "just") by an agent who has
# only just realised the typo was load-bearing.
ENTRY = (
    "Good news: I fixed the typo in ten minutes \u2014 the other three "
    "days were just rebuilding everything the typo was apparently "
    "holding together."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Assert the competition gate plus the one-line status brief.

    Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    Brief: one status line whose joke is the quick-fix/rewrite gap.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert text.endswith("."), "entry should land as one finished sentence"
    lowered = text.lower()
    assert "ten minutes" in lowered, "entry must state the promised quick fix"
    assert "three days" in lowered, "entry must state the three-day rewrite"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
