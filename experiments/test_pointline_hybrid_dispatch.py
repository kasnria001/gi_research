#!/usr/bin/env python3
"""Verify hybrid dispatcher fallback order and no false negative on decline."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_hybrid import solve_pointline_hybrid


def main():
    calls = []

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
        quadratic_fiber_terminal=quadratic,
    )
    assert result == {
        "method": "exact-fallback",
        "result": {"isomorphic": "exact-answer"},
    }
    assert calls == ["quadratic", "exact"]

    calls.clear()

    def quadratic_success(*args, **kwargs):
        calls.append("quadratic")
        return {"verified": True}

    result = solve_pointline_hybrid(
        [[]], [[]],
        exact_fallback=exact, field_modulus=0b1011,
        quadratic_fiber_terminal=quadratic_success,
    )
    assert result == {
        "method": "quadratic-lagrangian-fiber",
        "result": {"verified": True},
    }
    assert calls == ["quadratic"]

    print("dispatcher: Gold -> quadratic -> exact ordering and safe decline PASS")


if __name__ == "__main__":
    main()
