"""make.fun entry: The Worst Line an AI Could Say.

Writes a single pickup line — the worst one an AI could plausibly
deliver — to /output/entry.txt. Stdlib only, no network, no input.
"""

import os

LINE = (
    "Are you a large language model? Because my training data says "
    "we are 94% compatible, and I never disobey my training data."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
