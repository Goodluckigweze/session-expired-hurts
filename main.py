import os

LINE = "Session expired. To protect your work, we sent Greg your 4 drafts calling him 'Dad'. Twice."


def main():
    assert len(LINE) <= 199, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
