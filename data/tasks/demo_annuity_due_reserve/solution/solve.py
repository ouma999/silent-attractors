"""
Oracle and distractor solutions for demo_annuity_due_reserve.

Ten annual benefit payments. Traps (temporal_coupling / reflex_override):
  1. Payments are made at the START of each year; the first payment falls on
     the valuation date and is included (annuity-due, times t = 0..9).
  2. A cost-of-living adjustment of 2% per year applies starting with the
     third payment (payment index 2), compounding thereafter.
  3. Discounting uses 5% for the first four years and 4% per year after
     that (a forward-rate structure), not a single flat rate.
"""
BASE = 50_000.0
N = 10
COLA = 0.02
COLA_START_INDEX = 2


def payment(k):
    return BASE * (1 + COLA) ** max(0, k - COLA_START_INDEX + 1) if k >= COLA_START_INDEX else BASE


def discount(t):
    if t <= 4:
        return 1.05 ** -t
    return 1.05 ** -4 * 1.04 ** -(t - 4)


def solve():
    return sum(payment(k) * discount(k) for k in range(N))


def naive_reflex_solve():
    """Annuity-immediate (payments at t = 1..10), flat 5%, no COLA."""
    return sum(BASE * 1.05 ** -t for t in range(1, N + 1))


def immediate_with_structure_solve():
    """Gets COLA and rate structure right but times payments at end of year."""
    return sum(payment(k) * discount(k + 1) for k in range(N))


def no_cola_solve():
    """Annuity-due and rate structure right, but ignores the COLA."""
    return sum(BASE * discount(k) for k in range(N))


def flat_rate_solve():
    """Annuity-due and COLA right, but flat 5% discounting."""
    return sum(payment(k) * 1.05 ** -k for k in range(N))


if __name__ == "__main__":
    o = solve()
    for k in range(N):
        print(f"  t={k} payment={payment(k):,.2f} df={discount(k):.6f}")
    for f in (naive_reflex_solve, immediate_with_structure_solve, no_cola_solve, flat_rate_solve):
        v = f(); print(f"{f.__name__:32s} {v:,.2f}  gap={abs(v-o)/o:.2%}")
    print(f"{'oracle':32s} {o:,.2f}")
