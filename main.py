"""The Robots Moved In: one single-line joke.

The takeover is not lasers; it is the doorbell camera learning everyone's
name except the homeowner's, and filing him as a suspicious regular.
"""

import os

# One line, one gadget, one demotion: owner -> frequent loiterer.
JOKE = 'My doorbell knows the delivery driver by name and me only as "frequent loiterer."'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
