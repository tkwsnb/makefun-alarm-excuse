from pathlib import Path

SETUP = "I did ring at 7; you snoozed me nine times, called me 'five more minutes' like a nickname"
PUNCHLINE = "and now I'm the one with performance issues."
ENTRY_TEXT = ", ".join((SETUP, PUNCHLINE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
