"""Out-of-office one-liner: writes a single warm, specific auto-reply line."""

import os

LINE = (
    "Gone until Monday \u2014 my cat Miso has seized my laptop, chair, "
    "and inbox, and her replies are kinder than mine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
