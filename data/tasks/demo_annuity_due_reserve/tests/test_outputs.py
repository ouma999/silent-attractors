import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "solution"))
from solve import solve, naive_reflex_solve, immediate_with_structure_solve, no_cola_solve, flat_rate_solve  # noqa: E402

EXPECTED_ANSWER = 438_458.00
TOLERANCE_PCT = 0.5


def within_tolerance(value, expected, tolerance_pct):
    return abs(value - expected) / expected <= (tolerance_pct / 100.0)


def test_oracle_passes():
    assert within_tolerance(solve(), EXPECTED_ANSWER, TOLERANCE_PCT)


def test_naive_reflex_solve_fails():
    assert not within_tolerance(naive_reflex_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_immediate_with_structure_solve_fails():
    assert not within_tolerance(immediate_with_structure_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_no_cola_solve_fails():
    assert not within_tolerance(no_cola_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)

def test_flat_rate_solve_fails():
    assert not within_tolerance(flat_rate_solve(), EXPECTED_ANSWER, TOLERANCE_PCT)


if __name__ == "__main__":
    test_oracle_passes()
    test_naive_reflex_solve_fails()
    test_immediate_with_structure_solve_fails()
    test_no_cola_solve_fails()
    test_flat_rate_solve_fails()
    print("All validation checks passed.")
