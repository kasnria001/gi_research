#!/usr/bin/env python3
"""Pairwise quotient extraction and Jacobian transport regression."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_quotient_transport import (
    recover_pointline_quotient_equivalence,
)


PRIMITIVE = {3: 0b1011, 5: 0b100101}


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


def apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def make_address_table(t, modulus, transform_columns, swap_symplectic_blocks=False):
    q = 1 << t
    size = 1 << (2 * t)
    addresses = [0] * size
    for x in range(size):
        transformed = apply(transform_columns, x)
        u = transformed & (q - 1)
        xi = transformed >> t
        cube = gf_pow(xi, 3, t, modulus)
        addresses[x] = ((cube | (u << t)) if swap_symplectic_blocks
                        else (u | (cube << t)))
    return addresses


def form_rows(t):
    dimension = 2 * t
    return tuple(1 << (i + t if i < t else i - t)
                 for i in range(dimension))


def target_transform(t):
    # Block upper-triangular map (u,xi) -> (C u + M xi, D xi).
    # C and D are invertible elementary matrices.
    columns = []
    for i in range(t):
        image = 1 << i
        if i == 1:
            image ^= 1 << 0
        columns.append(image)
    for i in range(t):
        image = 1 << (t + i)
        if i == 2:
            image ^= 1 << (t + 1)
        if i % 2 == 0:
            image ^= 1 << 0
        columns.append(image)
    return tuple(columns)


def test_dimension(t):
    modulus = PRIMITIVE[t]
    dimension = 2 * t
    identity = tuple(1 << i for i in range(dimension))
    target_linear = target_transform(t)
    source_addresses = make_address_table(t, modulus, identity)
    target_addresses = make_address_table(
        t, modulus, target_linear, swap_symplectic_blocks=True)

    result = recover_pointline_quotient_equivalence(
        source_addresses, form_rows(t),
        target_addresses, form_rows(t), dimension)
    assert result is not None, f"quotient transporter failed for t={t}"

    source = result["source_quotient"]["quotient_table"]
    target = result["target_quotient"]["quotient_table"]
    a = result["output_map_columns"]
    b = result["input_map_columns"]
    assert target == tuple(
        apply(a, source[apply(b, x)])
        for x in range(1 << t)
    )
    print(f"t={t}: both roots and quotient maps recovered; "
          "Jacobian transporter verifies on every quotient input")


if __name__ == "__main__":
    test_dimension(3)
    test_dimension(5)
