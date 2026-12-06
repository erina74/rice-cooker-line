"""Write the rice cooker's line to /output/entry.txt.

The file must hold exactly the line: 1-140 characters, no trailing
newline, so the entry passes the gate as written.
"""

import os

LINE = "Twenty years on this counter, one button, zero sick days — and you still lift my lid every five minutes like I can't be trusted with rice."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
