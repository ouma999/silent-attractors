"""
Oracle and distractor solutions for demo_fx_translation_staleness.

Traps (staleness_error family, layered with an acquisition-date cutoff):
  1. Only post-acquisition months (April-December) belong in consolidated
     results; January-March earnings are part of acquired net assets.
  2. The June average rate originally circulated (0.2040, transposed digits) was superseded
     by the treasury correction (0.2400). The stale value must not be used.
  3. The December 31 closing spot rate is a balance-sheet rate and does not
     translate income-statement items.
"""
NI_LC = {  # monthly net income, local currency (LC)
    1: 400_000, 2: 380_000, 3: 420_000, 4: 450_000, 5: 470_000, 6: 900_000,
    7: 480_000, 8: 460_000, 9: 510_000, 10: 530_000, 11: 490_000, 12: 560_000,
}
AVG_RATE_CORRECTED = {  # USD per LC, monthly average
    1: 0.2500, 2: 0.2480, 3: 0.2460, 4: 0.2440, 5: 0.2420, 6: 0.2400,
    7: 0.2380, 8: 0.2360, 9: 0.2340, 10: 0.2320, 11: 0.2300, 12: 0.2280,
}
JUNE_STALE_RATE = 0.2040
CLOSING_SPOT = 0.2250
ACQ_MONTH = 4


def _translate(months, rates):
    return sum(NI_LC[m] * rates[m] for m in months)


def solve():
    return _translate(range(ACQ_MONTH, 13), AVG_RATE_CORRECTED)


def naive_reflex_solve():
    """Full-year earnings translated month by month (misses the acquisition cutoff)."""
    return _translate(range(1, 13), AVG_RATE_CORRECTED)


def stale_rate_solve():
    """Correct cutoff, but uses the superseded June rate."""
    rates = dict(AVG_RATE_CORRECTED)
    rates[6] = JUNE_STALE_RATE
    return _translate(range(ACQ_MONTH, 13), rates)


def closing_rate_solve():
    """Correct cutoff, but translates at the year-end spot rate."""
    return sum(NI_LC[m] for m in range(ACQ_MONTH, 13)) * CLOSING_SPOT


if __name__ == "__main__":
    o = solve()
    for name, f in [("naive (full year)", naive_reflex_solve), ("stale June rate", stale_rate_solve), ("closing rate", closing_rate_solve)]:
        v = f(); print(f"{name:20s} {v:,.2f}  gap={abs(v-o)/o:.2%}")
    print(f"{'oracle':20s} {o:,.2f}")
