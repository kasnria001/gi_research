#!/usr/bin/env python3
"""Integration tests for the exact Bliss colored-graph transporter."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from experiments.pointline_sparse_basis import (  # noqa: E402
    binary_table,
    brute_force_linear_transports,
    build_faithful_component_auxiliary_structure,
    generated_permutation_group,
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
    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, source_binary
    )
    target_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, target_binary
    )
    assert source_aux is not None and target_aux is not None
    return k, n, graph, unary, source_binary, target_binary, source_aux, target_aux, pairings


def test_bliss_cross_transport_and_source_group():
    k, n, graph, unary, source_binary, target_binary, source_aux, target_aux, _ = (
        _build_two_component_pair()
    )
    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.mapping is not None
    assert len(result.mapping) == len(source_aux["nodes"])
    assert result.automorphism_order == 36
    assert result.stats["source_automorphism_generators"] > 0

    point_map = [
        result.mapping[("ADDRESS", q)][1]
        for q in range(n + 1)
    ]
    assert point_map[0] == 0
    assert set(point_map[1:]) == set(range(1, n + 1))
    for q in range(n + 1):
        for r in range(n + 1):
            assert point_map[q ^ r] == (point_map[q] ^ point_map[r])
            if q != 0 and r != 0 and q != r:
                assert source_binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]]

    address_generators = []
    for generator in result.automorphism_generators:
        permutation = [
            generator[("ADDRESS", q)][1]
            for q in range(n + 1)
        ]
        assert permutation[0] == 0
        assert sorted(permutation[1:]) == list(range(1, n + 1))
        for q in range(n + 1):
            for r in range(n + 1):
                assert permutation[q ^ r] == (permutation[q] ^ permutation[r])
                if q != 0 and r != 0 and q != r:
                    assert source_binary[q][r] == source_binary[permutation[q]][permutation[r]]
        address_generators.append(permutation)

    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == result.automorphism_order


def test_bliss_detects_nonisomorphism_and_edge_colors():
    _, _, _, _, _, _, source_aux, target_aux, _ = _build_two_component_pair()
    mutated = {
        "nodes": dict(source_aux["nodes"]),
        "edges": set(source_aux["edges"]),
    }
    mutated["nodes"][("ADDRESS", 1)] = ("ADDRESS", "different-color", 0)
    result = colored_graph_transport(source_aux, mutated)
    assert not result.isomorphic
    assert result.mapping is None

    # Change exactly one edge-role color; a correct backend must reject it.
    changed_edges = set()
    changed_one = False
    record = ("PAIR_RECORD", 1, 2)
    left_endpoint = ("ADDRESS", 1)
    for endpoints, color in source_aux["edges"]:
        if (
            not changed_one
            and endpoints == frozenset((record, left_endpoint))
            and color == ("PAIR_LEFT",)
        ):
            color = ("TAMPERED_EDGE_ROLE",)
            changed_one = True
        changed_edges.add((endpoints, color))
    assert changed_one
    edge_mutation = {
        "nodes": dict(source_aux["nodes"]),
        "edges": changed_edges,
    }
    assert not colored_graph_transport(source_aux, edge_mutation).isomorphic


def test_bliss_k6_with_residual_symplectic_space():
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
    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary_source, source_binary
    )
    target_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary_target, target_binary
    )
    assert source_aux is not None and target_aux is not None
    assert source_aux["component_dimensions"] == [2, 2]
    assert len(source_aux["residual_vectors"]) == 4

    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        a, b, w = q & 3, (q >> 2) & 3, q >> 4
        point_map[q] = b | (a << 2) | (residual_isometry(w) << 4)

    for q in range(1, n + 1):
        assert unary_source[q] == unary_target[point_map[q]]
        for r in range(1, n + 1):
            if q != r:
                assert source_binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]]

    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.automorphism_order == 36
    actual = [
        result.mapping[("ADDRESS", q)][1]
        for q in range(n + 1)
    ]
    assert actual[0] == 0
    assert set(actual[1:]) == set(range(1, n + 1))
    for q in range(n + 1):
        for r in range(n + 1):
            assert actual[q ^ r] == (actual[q] ^ actual[r])
            if q != 0 and r != 0 and q != r:
                assert source_binary[q][r] == target_binary[
                    actual[q]
                ][actual[r]]
    return result.stats


def test_bliss_zero_true_transvections_lagrangian_obstruction():
    k = 4
    n = (1 << k) - 1
    permutation = [0, 1, 2, 3, 15, 14, 12, 5, 11, 13, 6, 7, 9, 8, 4, 10]
    graph = relabel_graph(symplectic_graph(k), permutation)
    unary = [None] + [0] * n
    binary = binary_table(graph)

    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, binary
    )
    assert source_aux is not None
    assert source_aux["components"] == []
    assert len(source_aux["residual_vectors"]) == 1 << k

    result = colored_graph_transport(source_aux, source_aux)
    assert result.isomorphic
    assert result.automorphism_order == 1
    assert result.automorphism_generators == ()
    address_map = [
        result.mapping[("ADDRESS", q)][1]
        for q in range(n + 1)
    ]
    assert address_map == list(range(n + 1))
    for q in range(n + 1):
        for r in range(n + 1):
            assert address_map[q ^ r] == (address_map[q] ^ address_map[r])
            if q != 0 and r != 0 and q != r:
                assert binary[q][r] == binary[address_map[q]][address_map[r]]
    return result.stats


def test_bliss_pin_colored_stabilizer():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n
    binary = binary_table(graph)
    pins = {2: 0, 7: 1}
    auxiliary = build_faithful_component_auxiliary_structure(
        graph, k, unary, binary, pins=pins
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
        permutation = [
            generator[("ADDRESS", q)][1]
            for q in range(n + 1)
        ]
        assert permutation[2] == 2
        assert permutation[7] == 7
        for q in range(n + 1):
            for r in range(n + 1):
                assert permutation[q ^ r] == (permutation[q] ^ permutation[r])
                if q != 0 and r != 0 and q != r:
                    assert binary[q][r] == binary[
                        permutation[q]
                    ][permutation[r]]
        address_generators.append(permutation)
    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == len(expected)


def test_bliss_lagrangian_conjugate_without_true_components():
    k = 4
    n = (1 << k) - 1
    conjugating = [0, 1, 2, 3, 15, 14, 12, 5, 11, 13, 6, 7, 9, 8, 4, 10]
    graph = relabel_graph(symplectic_graph(k), conjugating)
    unary = [None] + [0] * n
    binary = binary_table(graph)

    true_data = observed_true_transvections(graph, k, unary, binary)
    assert true_data is not None
    assert true_data[0] == []

    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, binary
    )
    assert source_aux is not None
    assert source_aux["components"] == []
    assert source_aux["component_dimensions"] == []
    assert len(source_aux["residual_vectors"]) == 1 << k

    nontrivial_address_sums = 0
    for q in range(n + 1):
        for r in range(n + 1):
            summed_address = (
                source_aux["addresses"][q] ^ source_aux["addresses"][r]
            )
            expected_sum = (
                0 if summed_address == 0
                else source_aux["inverse_address"][summed_address]
            )
            record = ("ADDITION_RECORD", q, r)
            assert (
                frozenset((record, ("ADDRESS", expected_sum))),
                ("ADD_SUM",),
            ) in source_aux["edges"]
            if expected_sum != (q ^ r):
                nontrivial_address_sums += 1
    assert nontrivial_address_sums > 0

    source_result = colored_graph_transport(source_aux, source_aux)
    assert source_result.isomorphic
    assert source_result.automorphism_order == 1
    assert source_result.automorphism_generators == ()

    # Arbitrarily relabel the physical points. The recovered hidden address
    # addition, not raw integer XOR on physical labels, must transport them.
    relabel = [0] + list(range(1, n + 1))
    relabel[4], relabel[5] = relabel[5], relabel[4]
    target_graph = relabel_graph(graph, relabel)
    target_binary = binary_table(target_graph)
    target_aux = build_faithful_component_auxiliary_structure(
        target_graph, k, unary, target_binary
    )
    assert target_aux is not None
    assert target_aux["components"] == []

    cross = colored_graph_transport(source_aux, target_aux)
    assert cross.isomorphic
    assert cross.automorphism_order == 1
    point_map = [
        cross.mapping[("ADDRESS", q)][1]
        for q in range(n + 1)
    ]
    assert point_map == relabel

    for q in range(n + 1):
        for r in range(n + 1):
            source_sum_address = (
                source_aux["addresses"][q] ^ source_aux["addresses"][r]
            )
            source_sum = (
                0 if source_sum_address == 0
                else source_aux["inverse_address"][source_sum_address]
            )
            target_sum_address = (
                target_aux["addresses"][point_map[q]]
                ^ target_aux["addresses"][point_map[r]]
            )
            target_sum = (
                0 if target_sum_address == 0
                else target_aux["inverse_address"][target_sum_address]
            )
            assert point_map[source_sum] == target_sum
            if q != 0 and r != 0 and q != r:
                assert binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]
                ]
    return source_result.stats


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
    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, source_binary
    )
    target_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, target_binary
    )
    assert source_aux is not None and target_aux is not None
    assert source_aux["component_dimensions"] == [2, 2]
    assert len(source_aux["residual_vectors"]) == 16

    result = colored_graph_transport(source_aux, target_aux)
    assert result.isomorphic
    assert result.automorphism_order == 36
    point_map = [
        result.mapping[("ADDRESS", q)][1]
        for q in range(n + 1)
    ]
    assert point_map[0] == 0
    assert set(point_map[1:]) == set(range(1, n + 1))
    for q in range(n + 1):
        for r in range(n + 1):
            assert point_map[q ^ r] == (point_map[q] ^ point_map[r])
            if q != 0 and r != 0 and q != r:
                assert source_binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]]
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
    symmetric_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, symmetric_binary
    )
    assert symmetric_aux is not None

    result = colored_graph_transport(symmetric_aux, symmetric_aux)
    assert result.isomorphic
    assert result.automorphism_order == 72

    address_generators = [
        [
            generator[("ADDRESS", q)][1]
            for q in range(n + 1)
        ]
        for generator in result.automorphism_generators
    ]
    generated = generated_permutation_group(address_generators, n)
    assert len(generated) == 72


if __name__ == "__main__":
    test_bliss_cross_transport_and_source_group()
    test_bliss_detects_nonisomorphism_and_edge_colors()
    zero_component_stats = test_bliss_zero_true_transvections_lagrangian_obstruction()
    k6_stats = test_bliss_k6_with_residual_symplectic_space()
    k8_stats = test_bliss_k8_scaling()
    lagrangian_stats = test_bliss_lagrangian_conjugate_without_true_components()
    test_bliss_pin_colored_stabilizer()
    test_bliss_symmetric_component_permutation_group()
    print("Bliss backend: all exact transport and automorphism checks passed")
    print(f"Bliss zero-component Lagrangian test: {zero_component_stats}")
    print(f"Bliss k=6 residual test: {k6_stats}")
    print(f"Bliss k=8 scaling test: {k8_stats}")
    print(f"Bliss Lagrangian no-component test: {lagrangian_stats}")
