#!/usr/bin/env python3
"""End-to-end raw PointLine Gold-cube graph transport regression."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_graph import (
    adaptive_pointline_graph_transport,
    gold_cube_graph_transport,
    recover_pointline_coordinates,
)
from gi_research.pointline_hybrid import solve_pointline_hybrid


MODULUS = 0b1011
T = 3
Q = 1 << T
K = 2 * T
N = (1 << K) - 1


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


def trace(value):
    total = 0
    current = value
    for _ in range(T):
        total ^= current
        current = gf_mul(current, current)
    assert total in (0, 1)
    return total


def split_vector(x):
    return x & (Q - 1), x >> T


def rho(x):
    u, xi = split_vector(x)
    return (u ^ xi) | (xi << T)


def private_edge(x, y):
    u, xi = split_vector(x)
    v, eta = split_vector(y)
    return trace(gf_mul(gf_pow(xi, 3), v) ^
                 gf_mul(gf_pow(eta, 3), u))


def build_graph(target=False):
    triples = {}
    pair_to_line = {}
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            triple = tuple(sorted((x, y, x ^ y)))
            if triple not in triples:
                triples[triple] = len(triples)

    line_count = len(triples)
    root = 0
    line_base = 1
    point_base = line_base + line_count
    private_base = point_base + N
    vertex_count = private_base + N
    graph = [set() for _ in range(vertex_count)]

    triple_to_vertex = {
        triple: line_base + index for triple, index in triples.items()
    }
    for triple, line_vertex in triple_to_vertex.items():
        graph[root].add(line_vertex)
        graph[line_vertex].add(root)
        for x in triple:
            point_vertex = point_base + x - 1
            graph[line_vertex].add(point_vertex)
            graph[point_vertex].add(line_vertex)

    for x in range(1, N + 1):
        point_vertex = point_base + x - 1
        private_vertex = private_base + x - 1
        graph[point_vertex].add(private_vertex)
        graph[private_vertex].add(point_vertex)

    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            left, right = (rho(x), rho(y)) if target else (x, y)
            if private_edge(left, right):
                vx = private_base + x - 1
                vy = private_base + y - 1
                graph[vx].add(vy)
                graph[vy].add(vx)

    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            triple = tuple(sorted((x, y, x ^ y)))
            pair_to_line[(x, y)] = triple_to_vertex[triple]
    return graph


if __name__ == "__main__":
    source = build_graph(False)
    target = build_graph(True)
    result = gold_cube_graph_transport(
        source, target, MODULUS, primitive_element=2, diagnostics=True)
    assert result is not None and "error" not in result, result
    assert result["isomorphic"] is True
    assert result["automorphism_order"] == T * (Q - 1) == 21
    mapping = result["vertex_map"]
    assert sorted(mapping) == list(range(len(source)))
    for vertex, neighbours in enumerate(source):
        assert {mapping[u] for u in neighbours} == set(target[mapping[vertex]])

    def forbidden_fallback(*args, **kwargs):
        raise AssertionError("exact fallback must not run on certified Gold inputs")

    dispatched = solve_pointline_hybrid(
        source, target,
        exact_fallback=forbidden_fallback,
        quadratic_fiber_terminal=forbidden_fallback,
        primitive_element=2)
    assert dispatched["method"] == "gold-power-1"
    assert dispatched["result"]["vertex_map"] == result["vertex_map"]

    source_coordinates = recover_pointline_coordinates(source)
    target_coordinates = recover_pointline_coordinates(target)
    assert source_coordinates is not None and target_coordinates is not None
    point_base = 1 + N * (N - 1) // 6
    source_colors = [0] * len(source)
    target_colors = [0] * len(target)
    target_point_mask = {
        vertex: mask
        for mask, vertex in enumerate(target_coordinates["point_vertices"])
        if mask
    }
    for source_mask in range(1, N + 1):
        source_point = source_coordinates["point_vertices"][source_mask]
        physical = source_point - point_base + 1
        u, xi = split_vector(physical)
        target_physical = (u ^ xi) | (xi << T)
        target_point = point_base + target_physical - 1
        target_mask = target_point_mask[target_point]
        source_private = source_coordinates["private_vertices"][source_mask]
        target_private = target_coordinates["private_vertices"][target_mask]
        source_colors[source_point] = 1000 + source_mask
        source_colors[source_private] = 2000 + source_mask
        target_colors[target_point] = 1000 + source_mask
        target_colors[target_private] = 2000 + source_mask

    adaptive = adaptive_pointline_graph_transport(
        source, target, source_colors, target_colors)
    assert adaptive is not None and adaptive["isomorphic"]
    assert adaptive["automorphism_order"] == 1
    assert adaptive["search_stats"]["max_branching_by_depth"] == (1,) * K
    print(f"adaptive raw PointLine fallback: branch profile="
          f"{adaptive['search_stats']['max_branching_by_depth']}; "
          f"candidate scans={adaptive['search_stats']['target_scans']}")
    print(f"raw PointLine Gold-cube graph: {len(source)} vertices; "
          f"complete transporter verified; source group order="
          f"{result['automorphism_order']}; generators="
          f"{len(result['automorphism_generators'])}")
