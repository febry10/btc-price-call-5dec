"""BTC/USD $54,800 at 21:00 WIB, 5 Dec 2026 — one-number Bitcoin price call.

Grounding (4 Dec 2026, 10:35 WIB): BTC ~$52,492 per CoinGecko, -11.4% in 24h.
The 3 Dec flush to a $50,730 low followed the NSA + 8 tech companies
post-quantum warning, with $2B+ in liquidations and Fear & Greed at 13.
Support held at $51k and BTC reclaimed its $52,884 realized price;
resistance sits at $55,100.

This program writes the forecast (at most 280 characters) to
/output/entry.txt, using only the Python standard library.
"""

import os

FORECAST = (
    "BTC/USD $54,800 at 21:00 WIB, 5 Dec 2026. After the 14% "
    "quantum-warning flush to $50,730 ($2B+ liquidations, Fear & Greed 13), "
    "dip buyers held $51k and BTC reclaimed its $52,884 realized price; "
    "the oversold bounce grinds toward $55,100 resistance. "
    "Below $51,000 voids it."
)

assert 1 <= len(FORECAST) <= 280, f"forecast length {len(FORECAST)} out of range"


def main():
    os.umask(0o022)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)

    # Verify the write round-tripped exactly: read the file back and
    # confirm it matches the forecast and re-encodes cleanly as UTF-8.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        round_tripped = f.read()
    assert round_tripped == FORECAST, "entry.txt content mismatch after write"
    round_tripped.encode("utf-8")
    print(f"verified round-trip: {len(round_tripped)} chars match")

    print(f"{len(FORECAST)} chars")
    print(FORECAST)


if __name__ == "__main__":
    main()
