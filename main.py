"""Entry #209 — Invent a Word We Need.

Writes one invented English word together with its one-line
definition to /output/entry.txt (the competition gate path) and
to entry.txt next to this script. No network access.
"""

import os

# mindoor (mind + door): the familiar blank when the purpose of
# entering a room evaporates the moment you step through its door.
ENTRY = "mindoor (n.) \u2014 the moment your reason for entering a room vanishes as you cross its doorway."


def check_gate(text: str) -> None:
    """Assert the competition gate before anything is written."""
    assert isinstance(text, str)
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"


def main() -> None:
    check_gate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt and entry.txt")


if __name__ == "__main__":
    main()
