LINE = (
    "Monday late: Gary, Priya, Chen, mayor, kids: alarm gone 6:40; keys orbit, "
    "sorry"
)


def main():
    # Bounty gate: UTF-8, one line, 1-160 characters.
    assert 1 <= len(LINE.strip()) <= 160
    assert "\n" not in LINE.strip()
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
