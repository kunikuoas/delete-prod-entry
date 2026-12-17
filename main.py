"""Write one polite, funny apology line to /output/entry.txt."""

import os

LINE = (
    "Dear team, please forgive me — I deleted the production database; "
    "I've left biscuits, my humblest apologies, and myself here "
    "all weekend, gratefully rebuilding it row by row."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    written = open("/output/entry.txt", encoding="utf-8").read().strip()
    assert written == LINE and "\n" not in written
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
