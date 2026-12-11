#!/usr/bin/env python3
"""Write the letter entry to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LETTER = """Hey Marco,

I saw the screenshot of that $80 before I saw your message. Don't make the second trade tonight. Mine was $47 on a coin a coworker mentioned between the microwave and the elevator; I bought it in the bathroom so nobody would watch me fumble the app. Then I spent a week trying to win it back, and turned an embarrassing story into a quiet, expensive one.

Leave yours where it is. A first mistake only gets heavy when you ask it to pay you back. You weren't careless, you were rushed — and rushed can learn. Come to dinner Sunday; someday we'll tell both stories properly.

— Dan"""


def render() -> str:
    """Return the final entry text with exactly one trailing newline."""
    return LETTER + "\n"


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the rendered entry as UTF-8, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8", newline="\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
