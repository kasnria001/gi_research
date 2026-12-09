#!/usr/bin/env python3
"""Finite tests for additive-root and quotient extraction."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_quotient import (
    _quadratic_polar_radical,
    compose_pointline_address_table,
    recover_additive_root_quotient,
)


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


def test_dimension(t):
    modulus = PRIMITIVE[t]
    q = 1 << t
    dimension = 2 * t
    size = 1 << dimension

    # A physical shear (u,xi) -> (u + H xi, xi) changes the
    # observed coordinates but fixes the Lagrangian root subspace.
    shear_columns = []
    for i in range(t):
        shear_columns.append(1 << i)
    for i in range(t):
        shear_columns.append((1 << (t + i)) | (1 << i) if i % 2 == 0
                             else (1 << (t + i)))

    def apply(columns, value):
        result = 0
        bit = 0
        while value:
            if value & 1:
                result ^= columns[bit]
            value >>= 1
            bit += 1
        return result

    addresses = [0] * size
    for x in range(size):
        transformed = apply(shear_columns, x)
        u = transformed & (q - 1)
        xi = transformed >> t
        addresses[x] = u | (gf_pow(xi, 3, t, modulus) << t)

    form_rows = []
    for i in range(dimension):
        partner = i + t if i < t else i - t
        form_rows.append(1 << partner)

    point_vertices = [None] + [1000 + x for x in range(1, size)]
    address_by_vertex = {
        point_vertices[x]: addresses[x] for x in range(1, size)
    }
    composed = compose_pointline_address_table(
        point_vertices, address_by_vertex)
    assert composed == tuple(addresses)

    radical = _quadratic_polar_radical(composed, dimension)
    brute_roots = tuple(
        h for h in range(1, size)
        if all(composed[x ^ h] == (composed[x] ^ composed[h])
               for x in range(size))
    )
    radical_span = {0}
    for h in radical:
        radical_span |= {x ^ h for x in tuple(radical_span)}
    assert set(brute_roots) == radical_span, (radical, sorted(radical_span), brute_roots)

    result = recover_additive_root_quotient(
        composed, form_rows, dimension)
    assert result is not None, f"quotient recovery failed for t={t}"
    assert result["quotient_dimension"] == t
    assert len(result["root_basis"]) == t
    assert len(result["complement_basis"]) == t
    assert sorted(result["quotient_table"]) == list(range(q))
    expected = tuple(gf_pow(x, 3, t, modulus) for x in range(q))
    assert result["quotient_table"] == expected, (
        f"unexpected quotient table for t={t}"
    )
    print(f"t={t}: root dimension={t}; quotient table is x^3; "
          "all coset and quadraticity checks PASS")


if __name__ == "__main__":
    test_dimension(3)
    test_dimension(5)
