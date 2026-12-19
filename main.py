"""One Egg, Three Condiments.

A single sentence about opening the fridge at midnight: the narrator
goes looking for a snack and is instead reviewed, coldly and in
writing, by the one egg, the three condiments and the lemon that
together constitute the entire contents of the fridge.

The program writes that sentence to /output/entry.txt, the file the
competition judge reads, and echoes it to stdout so a local run can
be checked at a glance. Before writing, it enforces the gate the
competition publishes: UTF-8 text, one to 280 characters, a single
line, and not only whitespace.
"""

from pathlib import Path

TITLE = "One Egg, Three Condiments"

LINE = (
    "I opened the fridge at midnight hoping for a snack and got a "
    "performance review: one egg, three condiments, and a lemon "
    "judging me for calling this a lifestyle."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def check_line(line: str) -> None:
    """Raise ValueError unless line satisfies the published gate."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # the gate reads the file as UTF-8


def main() -> None:
    check_line(LINE)
    if OUTPUT_PATH.parent.is_dir():
        OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
