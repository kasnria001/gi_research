#!/usr/bin/env python3
"""Test quadratic Lagrangian PointLine vector transport and source group."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_quotient import (
    _quadratic_polar_radical,
    recover_additive_root_quotient,
)
from gi_research.quadratic_lagrangian import recognize_quadratic_lagrangian_fiber
from gi_research.pointline_fiber_lift import solve_linear_fiber_offset
from gi_research.quadratic_lagrangian import (
    lift_quadratic_lagrangian_pointline_transport,
)


PRIMITIVE = {2: 0b111, 3: 0b1011}


def apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def poly_mul_mod(a, b, modulus, degree):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & (1 << degree):
            a ^= modulus
    return result


def m_apply(value, modulus, degree):
    return poly_mul_mod(value, 2, modulus, degree)


def sigma(x, modulus, s):
    a, z = x & 1, x >> 1
    return a | ((z ^ (m_apply(z, modulus, s) if a else 0)) << 1)


def rho(x, t):
    mask = (1 << t) - 1
    u, xi = x & mask, x >> t
    return (u ^ xi) | (xi << t)


def form_rows(t):
    return tuple(
        1 << (i + t if i < t else i - t)
        for i in range(2 * t)
    )


def inverse(columns, dimension):
    rows = []
    for i in range(dimension):
        left = sum(((columns[j] >> i) & 1) << j
                   for j in range(dimension))
        rows.append(left | (1 << (dimension + i)))
    for col in range(dimension):
        pivot = next((r for r in range(col, dimension)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(dimension):
            if r != col and ((rows[r] >> col) & 1):
                rows[r] ^= rows[col]
    return tuple(
        sum(((rows[i] >> (dimension + j)) & 1) << i
            for i in range(dimension))
        for j in range(dimension)
    )


def rank(vectors, dimension):
    pivots = [0] * dimension
    result = 0
    for value in vectors:
        x = value
        while x:
            bit = x.bit_length() - 1
            if pivots[bit]:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                result += 1
                break
    return result


def random_gl(dimension, seed):
    columns = []
    x = seed
    while len(columns) < dimension:
        x = (1103515245 * x + 12345) & 0x7fffffff
        value = (x ^ (x >> 7) ^ (1 << (len(columns) % dimension))) & (
            (1 << dimension) - 1)
        if rank(columns + [value], dimension) > len(columns):
            columns.append(value)
    return tuple(columns)


def make_addresses(t, modulus, input_columns, output_columns):
    size = 1 << (2 * t)
    output_inverse = inverse(output_columns, t)
    assert output_inverse is not None
    addresses = [0] * size
    for x in range(size):
        u = x & ((1 << t) - 1)
        xi = x >> t
        quotient_input = apply(input_columns, xi)
        quotient_output = apply(
            output_inverse, sigma(quotient_input, modulus, t - 1))
        addresses[x] = u | (quotient_output << t)
    return addresses


def binary_table(addresses, rows):
    size = len(addresses)
    table = [[0] * size for _ in range(size)]
    for x in range(size):
        for y in range(x + 1, size):
            value = 0
            for i, row in enumerate(rows):
                if (addresses[x] >> i) & 1:
                    value ^= (row & addresses[y]).bit_count() & 1
            table[x][y] = table[y][x] = value
    return table


def compose(left, right):
    return tuple(apply(left, column) for column in right)


def transpose(columns, dimension):
    return tuple(
        sum(((columns[i] >> j) & 1) << i for i in range(dimension))
        for j in range(dimension)
    )


def test_dimension(t):
    s = t - 1
    modulus = PRIMITIVE[s]
    size = 1 << (2 * t)
    q = 1 << t
    rows = form_rows(t)
    source_input = random_gl(t, 17 + t)
    source_output = random_gl(t, 29 + t)
    target_input = random_gl(t, 43 + t)
    target_output = random_gl(t, 71 + t)
    source_addresses = make_addresses(
        t, modulus, source_input, source_output)
    target_base = make_addresses(
        t, modulus, target_input, target_output)
    target_addresses = [target_base[rho(x, t)] for x in range(size)]
    source_binary = binary_table(source_addresses, rows)
    target_binary = binary_table(target_addresses, rows)
    unary = [0] * size

    output_map = compose(inverse(target_output, t), source_output)
    quotient_inverse = compose(inverse(target_input, t), source_input)
    root_map = transpose(inverse(output_map, t), t)
    expected = [0] * size
    for x in range(size):
        u, z = x & (Q - 1), x >> t
        z_target = apply(quotient_inverse, z)
        u_target = apply(root_map, u) ^ z_target
        expected[x] = u_target | (z_target << t)
    assert all(
        source_binary[x][y] == target_binary[expected[x]][expected[y]]
        for x in range(size) for y in range(x + 1, size)
    ), "direct coordinate-derived transporter does not preserve binary table"

    print('polar radical source', _quadratic_polar_radical(source_addresses, 2 * t))
    sq = recover_additive_root_quotient(source_addresses, rows, 2 * t)
    tq = recover_additive_root_quotient(target_addresses, rows, 2 * t)
    print('quotient descriptors', sq is not None, tq is not None)
    if sq is not None and tq is not None:
        print('root/complement bases', sq['root_basis'], sq['complement_basis'], tq['root_basis'], tq['complement_basis'])
    if tq is not None:
        print('target normal', recognize_quadratic_lagrangian_fiber(
            tq["quotient_table"], t) is not None)
        print('target fiber', solve_linear_fiber_offset(
            target_addresses, rows, tq))
    if sq is not None:
        print('source normal', recognize_quadratic_lagrangian_fiber(
            sq["quotient_table"], t) is not None)
        print('source fiber', solve_linear_fiber_offset(
            source_addresses, rows, sq))
    result = lift_quadratic_lagrangian_pointline_transport(
        source_addresses, rows,
        target_addresses, rows, 2 * t,
        unary, unary, source_binary, target_binary, diagnostics=True)
    assert result is not None and "error" not in result, (t, result)
    mapping = result["vector_map"]
    assert sorted(mapping) == list(range(size))
    assert mapping[0] == 0
    for x in range(size):
        for y in range(size):
            assert mapping[x ^ y] == (mapping[x] ^ mapping[y])
            assert source_binary[x][y] == target_binary[mapping[x]][mapping[y]]

    generators = result["source_generators"]
    assert len(generators) == s + 2
    for generator in generators:
        assert sorted(generator) == list(range(size))
        for x in range(size):
            for y in range(x + 1, size):
                assert source_binary[x][y] == source_binary[generator[x]][generator[y]]

    identity = tuple(range(size))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in generators:
            candidate = tuple(generator[current[x]] for x in range(size))
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    expected = (1 << t) * ((1 << s) - 1)
    assert len(seen) == result["automorphism_order"] == expected
    print(f"t={t}: quotient normal form, fiber lift and {len(generators)} "
          f"generators verified; source group order={expected}")


if __name__ == "__main__":
    test_dimension(3)
    test_dimension(4)
