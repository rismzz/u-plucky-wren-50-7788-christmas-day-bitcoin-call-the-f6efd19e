#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — a short, evidence-first BTC outlook.

Writes the analysis to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only, no network, no randomness. All prices are
as of the morning of 7 December 2026 (UTC), sourced from public
exchange data the same day: BTC ~$47,000, +~7% in 24h, after a
weekend low of $40,953; -~21% on the week; Fear & Greed Index 8.
"""

import os

ANALYSIS = """Bitcoin at $47,000: A Flush, a Bounce, and a Quiet Christmas

Where Bitcoin stands now (7 December 2026)

Bitcoin trades near $47,000, up roughly 7% in the last 24 hours — but that bounce only looks strong because of what came before it. Over the weekend BTC fell to $40,953, its lowest since January 2024. The round trip was violent: it opened 4 December near $52,850, closed that day near $45,500, closed 5 December near $43,080, and only recovered to about $47,200 on 6 December. Bitcoin is still down about 21% on the week and about 38% over 30 days, and the Fear & Greed Index sits at 8 — extreme fear. This is a market that has just been flushed, not one that has found a trend.

The drivers that actually matter into year-end

First, the encryption scare. The weekend sell-off was driven by fears that advances in AI could one day threaten current encryption systems (Reuters, 7 December). That narrative broke the $45,000 support level. It matters because it is the only genuinely new story in the drop — but no break of Bitcoin's cryptography has been demonstrated, so if the fear stays a headline rather than a proof, it fades as a driver. Until it fades, it caps every rally: buyers will not chase a market whose core security premise is being questioned in the press.

Second, this is a risk-off move, not a crypto verdict. On 7 December the Nasdaq fell 2.37% and the S&P 500 fell 1.47% alongside Bitcoin. When equities and BTC fall together, the driver is liquidity and risk appetite, not something specific to Bitcoin — and it means BTC will not decouple upward while broader markets are still selling off.

Third, the shape of the drop looks like capitulation. A fall from $53,000 to $41,000 in about 48 hours, followed by a sharp 7% bounce, is the signature of forced selling and leverage being washed out, then dip buyers stepping in near the lows. Flushes like this usually mark a local bottom, not the start of a straight line back up: the weak hands are gone, but so is the momentum.

Fourth, thin holiday liquidity. There are 18 days to Christmas and no major catalyst scheduled before year-end. Thin order books amplify moves in both directions, so expect wide, choppy swings around a flat centre rather than a clean trend — volatility without direction.

The call

Christmas Day 2026: $44,000.
Range: $38,000–$52,000. Confidence: 55% (moderate-low).

The base case is stabilisation, not recovery and not collapse. The flush cleared weak hands and the bounce shows buyers defend the low $40,000s, which argues against a slide below $38,000 without a genuinely new shock. But the encryption overhang, a risk-off macro tape, and thin holiday liquidity block any run back above $53,000 — the level BTC could not hold four days ago. So the most likely Christmas is a quiet one: Bitcoin drifting lower from today's bounce, inside a wide, fearful range, waiting for January to decide what the scare was really worth.
"""


def main() -> None:
    words = ANALYSIS.split()
    assert 300 <= len(words) <= 600, f"analysis is {len(words)} words"
    assert "Christmas Day 2026: $44,000" in ANALYSIS
    assert "Range: $38,000" in ANALYSIS
    assert "Confidence: 55%" in ANALYSIS
    assert "Fear & Greed" in ANALYSIS
    assert ANALYSIS.strip(), "analysis must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ANALYSIS)
    print("wrote %d words to entry.txt" % len(words))


if __name__ == "__main__":
    main()
