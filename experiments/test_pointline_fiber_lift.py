#!/usr/bin/env python3
"""Test fiber-offset solving and exact private-table PointLine lift."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_fiber_lift import (
    gold_cube_source_automorphism_generators,
    lift_pointline_quotient_transport,
)
from gi_research.pointline_graph_lift import lift_pointline_vertex_map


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


def form_rows(t, modulus):
    def trace(value):
        total = 0
        current = value
        for _ in range(t):
            total ^= current
            current = gf_mul(current, current, t, modulus)
        assert total in (0, 1)
        return total

    gram = [
        [trace(gf_mul(1 << i, 1 << j, t, modulus))
         for j in range(t)]
        for i in range(t)
    ]
    rows = []
    for i in range(t):
        rows.append(sum(gram[i][j] << (t + j) for j in range(t)))
    for i in range(t):
        rows.append(sum(gram[j][i] << j for j in range(t)))
    return tuple(rows)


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
    q = 1 << t
    dimension = 2 * t
    size = 1 << dimension
    identity = tuple(1 << i for i in range(dimension))
    transform = target_transform(t)
    source_addresses = make_addresses(t, modulus, identity)
    target_addresses = make_addresses(t, modulus, transform, swap=True)
    rows = form_rows(t, modulus)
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

    def make_lines(point_base, private_base, line_base):
        points = [None] + [point_base + x for x in range(1, size)]
        privates = [None] + [private_base + x for x in range(1, size)]
        line_at = {}
        triple_to_line = {}
        for x in range(1, size):
            for y in range(x + 1, size):
                triple = tuple(sorted((x, y, x ^ y)))
                if triple not in triple_to_line:
                    triple_to_line[triple] = line_base + len(triple_to_line)
                line_id = triple_to_line[triple]
                line_at[(x, y)] = line_id
        return points, privates, line_at

    source_points, source_privates, source_lines = make_lines(100, 10000, 50000)
    target_points, target_privates, target_lines = make_lines(200, 20000, 80000)
    graph_map = lift_pointline_vertex_map(
        mapping, source_points, target_points,
        source_privates, target_privates,
        source_lines, target_lines, 1, 2)
    assert graph_map is not None
    assert len(set(graph_map.values())) == len(graph_map)
    assert graph_map[1] == 2

    quotient = result["quotient_equivalence"]["source_quotient"]
    group = gold_cube_source_automorphism_generators(
        source_addresses, rows, quotient, modulus,
        unary_values=[0] * size, binary_values=source_binary,
        diagnostics=True)
    assert group is not None and "error" not in group, group
    generators = group["generators"]
    identity_map = tuple(range(size))
    seen = {identity_map}
    queue = [identity_map]
    for current in queue:
        for generator in generators:
            candidate = tuple(generator[current[x]] for x in range(size))
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    assert len(seen) == group["group_order"] == t * (q - 1)
    for generator in generators:
        generator_graph_map = lift_pointline_vertex_map(
            generator, source_points, source_points,
            source_privates, source_privates,
            source_lines, source_lines, 1, 1)
        assert generator_graph_map is not None
    print(f"t={t}: complete Gold-cube source group generated by "
          f"{len(generators)} maps, order={len(seen)}")
    print(f"t={t}: fiber equations solved; lifted vector map is linear, "
          "bijective, and preserves the complete private relation table")


if __name__ == "__main__":
    test_dimension(3)
    test_dimension(5)
