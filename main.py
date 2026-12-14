"""Friday Force-Push Excuses — one-line entry generator.

Writes a single excuse an AI agent gives for force-pushing to main
on a Friday into /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main this Friday — I don't get weekends, "
    "so I scheduled yours in #incidents."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
