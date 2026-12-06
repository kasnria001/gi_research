#!/usr/bin/env python3
"""Integration tests for the exact Bliss PointLine relation transporter."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from experiments.pointline_sparse_basis import (  # noqa: E402
    binary_table,
    brute_force_linear_transports,
    build_pointline_relation_auxiliary_structure,
    generated_permutation_group,
    map_from_basis,
    observed_true_transvections,
    relabel_graph,
    symplectic_form,
    symplectic_graph,
)
from gi_research.bliss_backend import colored_graph_transport  # noqa: E402


def _build_two_component_pair():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n

    def pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2),
        )

    source_binary = binary_table(graph, line_color=pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(pairings(u, v))),
    )
    source_aux = build_pointline_relation_auxiliary_structure(
        unary, source_binary
    )
    target_aux = build_pointline_relation_auxiliary_structure(
        unary, target_binary
    )
    assert source_aux is not None and target_aux is not None
    return k, n, graph, unary, source_binary, target_binary, source_aux, target_aux


def _address_map(mapping, n):
    return [mapping[("ADDRESS", q)][1] for q in range(n + 1)]


def _verify_pointline_map(point_map, source_binary, target_binary):
    n = len(point_map) - 1
    assert point_map[0] == 0
    assert sorted(point_map[1:]) == list(range(1, n + 1))
    for q in range(n + 1):
        for r in range(n + 1):
            assert point_map[q ^ r] == (point_map[q] ^ point_map[r])
            if q != 0 and r != 0 and q != r:
                assert source_binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]]


def test_bliss_cross_transport_and_source_group():
    k, n, graph, unary, source_binary, target_binary, source_aux, target_aux = (
        _build_two_component_pair()
    )
    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.mapping is not None
    assert len(result.mapping) == len(source_aux["nodes"])
    assert result.automorphism_order == 36
    assert result.stats["source_automorphism_generators"] > 0

    point_map = _address_map(result.mapping, n)
    _verify_pointline_map(point_map, source_binary, target_binary)

    address_generators = []
    for generator in result.automorphism_generators:
        permutation = _address_map(generator, n)
        _verify_pointline_map(permutation, source_binary, source_binary)
        address_generators.append(permutation)

    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == result.automorphism_order


def test_bliss_detects_nonisomorphism_and_binary_edge_colors():
    _, n, _, _, source_binary, _, source_aux, target_aux = (
        _build_two_component_pair()
    )
    mutated_node = {
        "nodes": dict(source_aux["nodes"]),
        "edges": set(source_aux["edges"]),
    }
    mutated_node["nodes"][("ADDRESS", 1)] = (
        "ADDRESS", "different-unary-color", 0, ("UNPINNED",)
    )
    result = colored_graph_transport(source_aux, mutated_node)
    assert not result.isomorphic
    assert result.mapping is None

    mutated_edges = set()
    changed = False
    endpoints = frozenset((("ADDRESS", 1), ("ADDRESS", 2)))
    for edge_endpoints, color in source_aux["edges"]:
        if (
            not changed
            and edge_endpoints == endpoints
            and color == ("BINARY", repr(source_binary[1][2]))
        ):
            color = ("BINARY", "tampered")
            changed = True
        mutated_edges.add((edge_endpoints, color))
    assert changed
    mutated_binary = {
        "nodes": dict(source_aux["nodes"]),
        "edges": mutated_edges,
    }
    assert not colored_graph_transport(source_aux, mutated_binary).isomorphic


def test_bliss_k6_residual_transport():
    k = 6
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary_source = [None] + [q >> 4 for q in range(1, n + 1)]

    def residual_isometry(w):
        return ((w & 1) << 1) | ((w & 2) >> 1)

    unary_target = [None] + [
        residual_isometry(q >> 4) for q in range(1, n + 1)
    ]

    def pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2),
        )

    source_binary = binary_table(graph, line_color=pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(pairings(u, v))),
    )
    source_aux = build_pointline_relation_auxiliary_structure(
        unary_source, source_binary
    )
    target_aux = build_pointline_relation_auxiliary_structure(
        unary_target, target_binary
    )
    assert source_aux is not None and target_aux is not None

    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        a, b, w = q & 3, (q >> 2) & 3, q >> 4
        point_map[q] = b | (a << 2) | (residual_isometry(w) << 4)
    _verify_pointline_map(point_map, source_binary, target_binary)

    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.automorphism_order == 36
    actual = _address_map(result.mapping, n)
    _verify_pointline_map(actual, source_binary, target_binary)
    return result.stats


def test_bliss_lagrangian_conjugate_without_true_transvections():
    k = 4
    n = (1 << k) - 1
    conjugating = [0, 1, 2, 3, 15, 14, 12, 5, 11, 13, 6, 7, 9, 8, 4, 10]
    graph = relabel_graph(symplectic_graph(k), conjugating)
    unary = [None] + [0] * n
    binary = binary_table(graph)

    true_data = observed_true_transvections(graph, k, unary, binary)
    assert true_data is not None and true_data[0] == []

    source_aux = build_pointline_relation_auxiliary_structure(unary, binary)
    assert source_aux is not None
    assert len(source_aux["nodes"]) == n + 1 + (n * (n - 1)) // 2
    assert len(source_aux["edges"]) == 2 * n * (n - 1)
    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            record = ("ADDITION_RECORD", q, r)
            assert (
                frozenset((record, ("ADDRESS", q ^ r))),
                ("ADD_SUM",),
            ) in source_aux["edges"]

    source_result = colored_graph_transport(source_aux, source_aux)
    assert source_result.isomorphic
    assert source_result.automorphism_order == 1
    assert source_result.automorphism_generators == ()

    # A linear relabeling preserves the physical point-line addition.
    relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(graph, relabel)
    target_binary = binary_table(target_graph)
    target_aux = build_pointline_relation_auxiliary_structure(
        unary, target_binary
    )
    assert target_aux is not None
    cross = colored_graph_transport(source_aux, target_aux)
    assert cross.isomorphic
    assert cross.automorphism_order == 1
    point_map = _address_map(cross.mapping, n)
    assert point_map == relabel
    _verify_pointline_map(point_map, binary, target_binary)
    return source_result.stats


def test_bliss_rejects_inconsistent_linear_pins():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n
    binary = binary_table(graph)

    # Source pins enforce 1 -> 1, 2 -> 2, 1+2 -> 4.
    # No linear map can satisfy these three constraints.
    source = build_pointline_relation_auxiliary_structure(
        unary, binary, pins={1: 0, 2: 1, 3: 2}
    )
    target = build_pointline_relation_auxiliary_structure(
        unary, binary, pins={1: 0, 2: 1, 4: 2}
    )
    assert source is not None and target is not None
    result = colored_graph_transport(source, target)
    assert not result.isomorphic



def test_bliss_pin_colored_stabilizer():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n
    binary = binary_table(graph)
    pins = {2: 0, 7: 1}
    auxiliary = build_pointline_relation_auxiliary_structure(
        unary, binary, pins=pins
    )
    assert auxiliary is not None

    result = colored_graph_transport(auxiliary, auxiliary)
    expected = brute_force_linear_transports(
        k, unary, unary, binary, binary,
        initial_pairs=((2, 2), (7, 7)),
    )
    assert result.isomorphic
    assert result.automorphism_order == len(expected)

    address_generators = []
    for generator in result.automorphism_generators:
        permutation = _address_map(generator, n)
        assert permutation[2] == 2
        assert permutation[7] == 7
        _verify_pointline_map(permutation, binary, binary)
        address_generators.append(permutation)
    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == len(expected)


def test_bliss_k8_scaling():
    k = 8
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [q >> 4 for q in range(1, n + 1)]

    def pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2),
        )

    source_binary = binary_table(graph, line_color=pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(pairings(u, v))),
    )
    source_aux = build_pointline_relation_auxiliary_structure(
        unary, source_binary
    )
    target_aux = build_pointline_relation_auxiliary_structure(
        unary, target_binary
    )
    assert source_aux is not None and target_aux is not None

    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.automorphism_order == 36
    point_map = _address_map(result.mapping, n)
    _verify_pointline_map(point_map, source_binary, target_binary)
    return result.stats


def test_bliss_symmetric_component_permutation_group():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n

    def pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2),
        )

    symmetric_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(sorted(pairings(u, v))),
    )
    symmetric_aux = build_pointline_relation_auxiliary_structure(
        unary, symmetric_binary
    )
    assert symmetric_aux is not None

    result = colored_graph_transport(symmetric_aux, symmetric_aux)
    assert result.isomorphic
    assert result.automorphism_order == 72

    address_generators = [
        _address_map(generator, n)
        for generator in result.automorphism_generators
    ]
    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == 72


if __name__ == "__main__":
    test_bliss_cross_transport_and_source_group()
    test_bliss_detects_nonisomorphism_and_binary_edge_colors()
    k6_stats = test_bliss_k6_residual_transport()
    lagrangian_stats = test_bliss_lagrangian_conjugate_without_true_transvections()
    test_bliss_pin_colored_stabilizer()
    k8_stats = test_bliss_k8_scaling()
    test_bliss_symmetric_component_permutation_group()
    print("Bliss backend: all exact PointLine relation checks passed")
    print(f"Bliss k=6 residual test: {k6_stats}")
    print(f"Bliss Lagrangian no-transvection test: {lagrangian_stats}")
    print(f"Bliss k=8 scaling test: {k8_stats}")
