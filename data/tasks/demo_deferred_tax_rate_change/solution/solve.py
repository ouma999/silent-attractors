"""
Oracle and distractor solutions for demo_deferred_tax_rate_change (ASC 740).

Deferred taxes are measured using the ENACTED rate expected to apply in the
year each temporary difference reverses. Traps:
  1. Rate change enacted Nov 15, 2026 applies only to tax years beginning
     on or after Jan 1, 2028; 2027 reversals stay at 25%.
  2. A proposed (not enacted) bill cutting the 2027 rate to 18% must be ignored.
  3. Fines and municipal bond interest are permanent differences: no deferred tax.
"""
DTL_REVERSAL = {2027: 1_600_000, 2028: 400_000}   # depreciation (taxable)
DTA_REVERSAL = {2028: 1_000_000}                  # warranty reserve (deductible)
FINES = 150_000                                   # permanent, non-deductible
ENACTED = {2027: 0.25, 2028: 0.21}
PROPOSED_2027 = 0.18


def _net(rates, include_fines=False):
    dtl = sum(a * rates[y] for y, a in DTL_REVERSAL.items())
    dta = sum(a * rates[y] for y, a in DTA_REVERSAL.items())
    if include_fines:
        dta += FINES * rates[2027]
    return dtl - dta


def solve():
    return _net(ENACTED)


def naive_reflex_solve():
    """Remeasure everything at the new 21% rate."""
    return _net({2027: 0.21, 2028: 0.21})


def old_rate_solve():
    """Ignore the enacted change entirely."""
    return _net({2027: 0.25, 2028: 0.25})


def proposed_rate_solve():
    """Apply the proposed (unenacted) 18% rate to 2027 reversals."""
    return _net({2027: PROPOSED_2027, 2028: 0.21})


def fines_as_temporary_solve():
    """Treat non-deductible fines as a deductible temporary difference."""
    return _net(ENACTED, include_fines=True)


if __name__ == "__main__":
    o = solve()
    for f in (naive_reflex_solve, old_rate_solve, proposed_rate_solve, fines_as_temporary_solve):
        v = f(); print(f"{f.__name__:28s} {v:,.2f}  gap={abs(v-o)/o:.2%}")
    print(f"{'oracle':28s} {o:,.2f}")
