#!/usr/bin/env python3
"""Verify hybrid dispatcher fallback order and no false negative on decline."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_hybrid import solve_pointline_hybrid


def main():
    calls = []

    def partial(*args, **kwargs):
        calls.append("partial")
        return None

    def quadratic(*args, **kwargs):
        calls.append("quadratic")
        return None

    def exact(*args, **kwargs):
        calls.append("exact")
        return {"isomorphic": "exact-answer"}

    # Invalid/non-PointLine inputs safely decline the Gold terminal.
    result = solve_pointline_hybrid(
        [[]], [[]],
        exact_fallback=exact, field_modulus=0b1011,
        partial_symplectic_terminal=partial,
        quadratic_fiber_terminal=quadratic,
    )
    assert result == {
        "method": "exact-fallback",
        "result": {"isomorphic": "exact-answer"},
    }
    assert calls == ["partial", "quadratic", "exact"]

    calls.clear()

    def partial_success(*args, **kwargs):
        calls.append("partial")
        return {"verified": "partial"}

    def quadratic_success(*args, **kwargs):
        calls.append("quadratic")
        return {"verified": True}

    result = solve_pointline_hybrid(
        [[]], [[]],
        exact_fallback=exact, field_modulus=0b1011,
        partial_symplectic_terminal=partial_success,
        quadratic_fiber_terminal=quadratic_success,
    )
    assert result == {
        "method": "partial-symplectic-component",
        "result": {"verified": "partial"},
    }
    assert calls == ["partial"]


    calls.clear()
    result = solve_pointline_hybrid(
        [[]], [[]],
        exact_fallback=exact, field_modulus=0b1011,
        partial_symplectic_terminal=partial,
        quadratic_fiber_terminal=quadratic_success,
    )
    assert result == {
        "method": "quadratic-lagrangian-fiber",
        "result": {"verified": True},
    }
    assert calls == ["partial", "quadratic"]


    # With no override, the executable adaptive PointLine fallback is used.
    # A non-PointLine graph declines so the outer Graph/Compare layer can run.
    result = solve_pointline_hybrid([[]], [[]])
    assert result is None

    print("dispatcher: Gold -> partial symplectic -> quadratic -> exact ordering and safe decline PASS")


if __name__ == "__main__":
    main()
