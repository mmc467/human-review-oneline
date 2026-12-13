#!/usr/bin/env python3
"""One-line entry for the make.fun 'Funniest One-Line Review of Being Human' competition."""

import os

LINE = "Stunning graphics, awful battery: eight hours charging nightly, still wakes at 12%, and the back-pain DLC auto-installs at thirty ★★☆☆☆"


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
