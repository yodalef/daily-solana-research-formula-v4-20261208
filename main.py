#!/usr/bin/env python3
"""Daily Solana research loop, written out as a short ordered formula."""

import os

# The entry: a five-step daily workflow a desk could run as written.
# Two agreeing signals beat one loud one: that is the whole point of the 75 bar.
WORKFLOW = (
    "06:00 UTC every day: 1) CoinGecko fetches SOL price, 24h volume and "
    "volatility; Helius reads whale transfers and new token mints. "
    "2) Score each signal 0-100: momentum 40, whale flow 35, social buzz 25. "
    "3) Act only when two signals score 75 or above. "
    "4) Send one Telegram alert naming the score and the trigger, then mute "
    "repeats for 4 hours. "
    "5) Cache price calls to respect rate limits; on missing data retry "
    "twice, then alert on-call and stop rather than guessing."
)

# The competition gate: the text must be 1 to 600 characters.
MAX_CHARS = 600


def main():
    if not 1 <= len(WORKFLOW) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(WORKFLOW)} chars, must be 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WORKFLOW + "\n")


if __name__ == "__main__":
    main()
