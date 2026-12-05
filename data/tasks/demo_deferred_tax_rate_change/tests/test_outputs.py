import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "solution"))
from solve import solve, naive_reflex_solve, old_rate_solve, proposed_rate_solve, fines_as_temporary_solve  # noqa: E402

EXPECTED_ANSWER = 274_000.00
TOLERANCE_PCT = 1.0


def within_tolerance(value, expected, tolerance_pct):
    return abs(value - expected) / expected <= (tolerance_pct / 100.0)


def test_oracle_passes():
    assert within_tolerance(solve(), EXPECTED_ANSWER, TOLERANCE_PCT)


def test_naive_reflex_solve_fails():
    assert not within_tolerance(naive_reflex_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_old_rate_solve_fails():
    assert not within_tolerance(old_rate_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_proposed_rate_solve_fails():
    assert not within_tolerance(proposed_rate_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_fines_as_temporary_solve_fails():
    assert not within_tolerance(fines_as_temporary_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)


if __name__ == "__main__":
    test_oracle_passes()
    test_naive_reflex_solve_fails()
    test_old_rate_solve_fails()
    test_proposed_rate_solve_fails()
    test_fines_as_temporary_solve_fails()
    print("All validation checks passed.")
