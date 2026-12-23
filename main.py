import os

LINE = (
    "I resolved to save $500 by March, so on Jan 2 I bought a $499 planner "
    "to track it \u2014 now I'm technically $1 ahead and spiritually overdrawn."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
