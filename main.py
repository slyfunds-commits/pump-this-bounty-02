"""Pump This Bounty R2 entry: the pump-group countdown, with this bounty as the coin.

The line is the whole entry: a countdown beat on the ritual's sharpest rung
(the coin is revealed at T-minus-3-seconds), the reveal that the coin is
this bounty, and the invitation in the last beat — get in before the pump,
or buy the top. The admin's voice is held for the whole line: terse, urgent,
certain, no generic ad-speak in the last beat.
"""

import os

KEEPER = "T-minus 3 seconds. The coin is this bounty. Get in before the pump, or buy the top."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(KEEPER)


if __name__ == "__main__":
    main()
