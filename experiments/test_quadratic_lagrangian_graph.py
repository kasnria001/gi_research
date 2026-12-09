#!/usr/bin/env python3
"""End-to-end raw PointLine transport for quadratic Lagrangian-fiber normal form."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_graph import quadratic_lagrangian_graph_transport
from gi_research.pointline_hybrid import solve_pointline_hybrid


T = 4
S = T - 1
MODULUS = 0b1011
N = (1 << (2 * T)) - 1


def gf_mul(a, b):
    out = 0
    top = 1 << S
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


def sigma(value):
    a, z = value & 1, value >> 1
    return a | ((z ^ (gf_mul(z, 2) if a else 0)) << 1)


def split_vector(value):
    return value & ((1 << T) - 1), value >> T


def rho(value):
    u, xi = split_vector(value)
    return (u ^ xi) | (xi << T)


def private_edge(x, y):
    u, xi = split_vector(x)
    v, eta = split_vector(y)
    return (((sigma(xi) & v).bit_count() ^
             (sigma(eta) & u).bit_count()) & 1)


def build_graph(target=False):
    triples = {}
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            triples.setdefault(tuple(sorted((x, y, x ^ y))), len(triples))

    line_count = len(triples)
    root = 0
    line_base = 1
    point_base = line_base + line_count
    private_base = point_base + N
    graph = [set() for _ in range(private_base + N)]
    triple_vertex = {
        triple: line_base + index for triple, index in triples.items()
    }

    for triple, line_vertex in triple_vertex.items():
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
    return graph


if __name__ == "__main__":
    source = build_graph(False)
    target = build_graph(True)
    result = quadratic_lagrangian_graph_transport(source, target)
    assert result is not None and result["isomorphic"]
    assert result["automorphism_order"] == (1 << T) * ((1 << S) - 1) == 112
    mapping = result["vertex_map"]
    assert sorted(mapping) == list(range(len(source)))
    for vertex, neighbours in enumerate(source):
        assert {mapping[u] for u in neighbours} == set(target[mapping[vertex]])

    dispatched = solve_pointline_hybrid(source, target)
    assert dispatched is not None
    assert dispatched["method"] == "quadratic-lagrangian-fiber"
    assert dispatched["result"]["automorphism_order"] == 112
    print(f"quadratic Lagrangian raw PointLine graph: {len(source)} vertices; "
          f"full transporter verified; source group order=112; "
          f"generators={len(result['automorphism_generators'])}")
