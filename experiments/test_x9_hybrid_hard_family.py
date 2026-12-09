#!/usr/bin/env python3
"""Algebraic bypass regression for the x^9 Gold hard family."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_fiber_lift import find_irreducible_binary_polynomial
from gi_research.quadratic_fiber_profile import (
    polar_rank_profile,
    recognize_quadratic_lagrangian_fiber_profile,
)


T = 7
Q = 1 << T
MODULUS = find_irreducible_binary_polynomial(T)


def gf_mul(a, b):
    out = 0
    top = 1 << T
    mask = top - 1
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= MODULUS
        a &= mask
    return out


def gf_pow(a, exponent):
    out = 1
    while exponent:
        if exponent & 1:
            out = gf_mul(out, a)
        a = gf_mul(a, a)
        exponent >>= 1
    return out


def main():
    sigma9 = tuple(gf_pow(x, 9) for x in range(Q))
    sigma3 = tuple(gf_pow(x, 3) for x in range(Q))
    sigma5 = tuple(gf_pow(x, 5) for x in range(Q))
    assert sorted(sigma9) == list(range(Q))

    # Gold EL-equivalence: indices are equivalent only up to sign mod t.
    assert 3 % T not in (1, T - 1, 2, T - 2)

    # The polar operator J_x(y)=x^8 y + x y^8 has a one-dimensional
    # kernel for every nonzero x, hence rank T-1 > 1.
    ranks, low_rank = polar_rank_profile(sigma9, T)
    assert ranks[0] == 0
    assert all(ranks[x] == T - 1 for x in range(1, Q))
    assert low_rank == (0,)
    assert recognize_quadratic_lagrangian_fiber_profile(sigma9, T) is None

    # No nonzero translation is conjugated to a translation:
    # (x+c)^9+x^9 = c*x^8 + c^8*x + c^9 is nonconstant.
    for c in range(1, Q):
        differences = {
            gf_pow(x ^ c, 9) ^ gf_pow(x, 9)
            for x in range(Q)
        }
        assert len(differences) > 1

    # The two earlier Gold-power fast paths are distinct by the Gold
    # exponent classification, so i=3 bypasses i=1 and i=2.
    assert sigma9 != sigma3 and sigma9 != sigma5
    print(f"x^9 family over GF(2^{T}): permutation; polar ranks T-1; "
          "quadratic-fiber and x^3/x^5 Gold terminals decline")


if __name__ == "__main__":
    main()
