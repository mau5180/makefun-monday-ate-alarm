"""Monday Ate My Alarm: Your Funniest One-Line Excuse - entry.

Prints the entry (119 characters).
"""

ENTRY = "Monday ate my alarm, hid my keys in yesterday's coat, and left me negotiating with the snooze button like it pays rent."


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
