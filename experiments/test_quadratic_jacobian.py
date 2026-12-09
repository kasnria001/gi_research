#!/usr/bin/env python3
"""End-to-end truth-table tests for quadratic Jacobian recovery."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.quadratic_jacobian import recover_quadratic_linear_equivalence


PRIMITIVE = {
    3: 0b1011,
    5: 0b100101,
}


def gf_mul(a, b, t, modulus):
    out = 0
    top = 1 << t
    mask = top - 1
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= modulus
        a &= mask
    return out


def gf_pow(a, exponent, t, modulus):
    out = 1
    while exponent:
        if exponent & 1:
            out = gf_mul(out, a, t, modulus)
        a = gf_mul(a, a, t, modulus)
        exponent >>= 1
    return out


def frobenius(a, i, t, modulus):
    for _ in range(i % t):
        a = gf_mul(a, a, t, modulus)
    return a


def check_dimension(t):
    modulus = PRIMITIVE[t]
    q = 1 << t
    source = tuple(gf_pow(x, 3, t, modulus) for x in range(q))

    # Independent invertible semilinear maps on input and output.
    a, i = gf_pow(2, 3, t, modulus), 2 % t
    c, j = gf_pow(2, 2, t, modulus), 1 % t

    def input_map(x):
        return gf_mul(a, frobenius(x, i, t, modulus), t, modulus)

    def output_map(y):
        return gf_mul(c, frobenius(y, j, t, modulus), t, modulus)

    target = tuple(output_map(source[input_map(x)]) for x in range(q))
    recovered = recover_quadratic_linear_equivalence(source, target, t)
    assert recovered is not None, f"failed to recover dimension {t}"

    a_columns, b_columns, source_probe, target_probe = recovered
    assert len(source_probe) == len(target_probe) == 3
    assert target == tuple(
        _apply(a_columns, source[_apply(b_columns, x)])
        for x in range(q)
    ), f"returned maps do not verify in dimension {t}"
    nonquadratic = tuple((x & 1) * ((x >> 1) & 1) * ((x >> 2) & 1)
                         for x in range(q))
    assert recover_quadratic_linear_equivalence(
        source, nonquadratic, t) is None
    print(f"dimension {t}: rigid probe {source_probe}; target probe "
          f"{target_probe}; exact truth-table verification PASS")


def _apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


if __name__ == "__main__":
    check_dimension(3)
    check_dimension(5)
