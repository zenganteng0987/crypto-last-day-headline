"""The Headline From Crypto's Last Day.

A small deterministic program: it writes a single newspaper headline
for crypto's last day to /output/entry.txt.
"""

import os

HEADLINE = "CRYPTO DIES, SURVIVED BY ITS BLOCKCHAIN, WHICH HAS ASKED NOT TO BE CONTACTED"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
