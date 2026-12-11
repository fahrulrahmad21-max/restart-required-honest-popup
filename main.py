"""Write the honest restart-popup line for the make.fun bounty."""

OPENING = "Restart required:"
THE_LIE = "I let you click 'Remind me later' 14 times,"
THE_MOMENT = "then chose your unsaved presentation, 40 tabs, and a 9:00 deadline"
PUNCHLINE = "to announce that later is now."

LINE = f"{OPENING} {THE_LIE} {THE_MOMENT} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
