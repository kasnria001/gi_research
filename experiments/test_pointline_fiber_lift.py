#!/usr/bin/env python3
"""Test fiber-offset solving and exact private-table PointLine lift."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_fiber_lift import lift_pointline_quotient_transport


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


def target_transform(t):
    columns = []
    for i in range(t):
        image = 1 << i
        if i == 1:
            image ^= 1
        columns.append(image)
    for i in range(t):
        image = 1 << (t + i)
        if i == 2:
            image ^= 1 << (t + 1)
        if i % 2 == 0:
            image ^= 1
        columns.append(image)
    return tuple(columns)


def make_addresses(t, modulus, transform, swap=False):
    q = 1 << t
    size = 1 << (2 * t)
    addresses = [0] * size
    for x in range(size):
        value = apply(transform, x)
        u = value & (q - 1)
        xi = value >> t
        cube = gf_pow(xi, 3, t, modulus)
        addresses[x] = cube | (u << t) if swap else u | (cube << t)
    return addresses


def form_rows(t):
    return tuple(1 << (i + t if i < t else i - t)
                 for i in range(2 * t))


def relation_table(addresses, rows):
    size = len(addresses)
    result = [[0] * size for _ in range(size)]
    for x in range(size):
        for y in range(x + 1, size):
            value = 0
            left, right = addresses[x], addresses[y]
            for i, row in enumerate(rows):
                if (left >> i) & 1:
                    value ^= (row & right).bit_count() & 1
            result[x][y] = result[y][x] = value
    return result


def test_dimension(t):
    modulus = PRIMITIVE[t]
    dimension = 2 * t
    size = 1 << dimension
    identity = tuple(1 << i for i in range(dimension))
    transform = target_transform(t)
    source_addresses = make_addresses(t, modulus, identity)
    target_addresses = make_addresses(t, modulus, transform, swap=True)
    rows = form_rows(t)
    source_binary = relation_table(source_addresses, rows)
    target_binary = relation_table(target_addresses, rows)

    result = lift_pointline_quotient_transport(
        source_addresses, rows,
        target_addresses, rows, dimension,
        [0] * size, [0] * size,
        source_binary, target_binary)
    assert result is not None, f"fiber lift failed for t={t}"
    mapping = result["vector_map"]
    assert sorted(mapping) == list(range(size))
    assert mapping[0] == 0
    for x in range(size):
        for y in range(size):
            assert mapping[x ^ y] == (mapping[x] ^ mapping[y])
    for x in range(size):
        for y in range(x + 1, size):
            assert source_binary[x][y] == target_binary[mapping[x]][mapping[y]]
    print(f"t={t}: fiber equations solved; lifted vector map is linear, "
          "bijective, and preserves the complete private relation table")


if __name__ == "__main__":
    test_dimension(3)
    test_dimension(5)
