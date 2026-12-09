#!/usr/bin/env python3
"""Exactness and per-input pruning tests for adaptive PointLine search."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.adaptive_pointline_search import adaptive_exact_pointline_transport


def apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def inverse_permutation(mapping):
    inverse = [0] * len(mapping)
    for x, y in enumerate(mapping):
        inverse[y] = x
    return inverse


def transform_tables(unary, binary, mapping):
    size = len(unary)
    target_unary = [None] * size
    target_binary = [[None] * size for _ in range(size)]
    for x in range(size):
        target_unary[mapping[x]] = unary[x]
        for y in range(size):
            target_binary[mapping[x]][mapping[y]] = binary[x][y]
    return target_unary, target_binary


def test_unique_unary_prunes():
    dimension = 5
    size = 1 << dimension
    columns = (0b00011, 0b00100, 0b01000, 0b10000, 0b10110)
    mapping = tuple(apply(columns, x) for x in range(size))
    assert sorted(mapping) == list(range(size))

    unary = [None] + [("unique", x) for x in range(1, size)]
    binary = [[("zero",) for _ in range(size)] for _ in range(size)]
    target_unary, target_binary = transform_tables(unary, binary, mapping)

    result = adaptive_exact_pointline_transport(
        unary, target_unary, binary, target_binary, dimension)
    assert result is not None and result["isomorphic"]
    assert result["vector_map"] == mapping
    assert result["automorphism_order"] == 1
    assert result["automorphism_generators"] == ()
    assert result["stats"]["max_branching_by_depth"] == (1,) * dimension
    assert result["stats"]["nodes_by_depth"] == (
        0, 1, 1, 1, 1, 1)
    assert result["stats"]["pivot_strategy"] == "rarest-exact-signature+joint-1wl"
    assert result["stats"]["source_pivots_by_depth"] == (1, 2, 4, 8, 16)
    print(f"unique unary: {result['stats']['candidate_tests']} candidate tests; "
          f"branching profile={result['stats']['max_branching_by_depth']}")


def test_rarest_signature_pivot_beats_fixed_basis():
    dimension = 3
    size = 1 << dimension
    columns = (0b010, 0b001, 0b100)
    mapping = tuple(apply(columns, x) for x in range(size))
    assert sorted(mapping) == list(range(size))

    unary = [None] + [("common",)] * (size - 1)
    unary[2] = ("rare",)
    binary = [[("constant",) for _ in range(size)] for _ in range(size)]
    target_unary, target_binary = transform_tables(unary, binary, mapping)

    adaptive = adaptive_exact_pointline_transport(
        unary, target_unary, binary, target_binary, dimension)
    fixed = adaptive_exact_pointline_transport(
        unary, target_unary, binary, target_binary, dimension,
        source_basis=(1, 2, 4))
    assert adaptive is not None and adaptive["isomorphic"]
    assert fixed is not None and fixed["isomorphic"]
    assert adaptive["vector_map"][2] == mapping[2] == 1
    assert adaptive["stats"]["source_pivots_by_depth"][0] == 2
    assert adaptive["stats"]["max_branching_by_depth"][0] == 1
    assert fixed["stats"]["max_branching_by_depth"][0] > adaptive["stats"]["max_branching_by_depth"][0], (adaptive["stats"], fixed["stats"])
    assert adaptive["automorphism_order"] == fixed["automorphism_order"] == 24
    print("rarest signature pivot: root branching 1 vs fixed-basis 6")



def test_joint_wl_prunes_uniform_unary():
    dimension = 3
    size = 1 << dimension
    columns = (0b010, 0b001, 0b100)
    mapping = tuple(apply(columns, x) for x in range(size))
    unary = [None] + [("same",)] * (size - 1)
    binary = [[("nonedge",) for _ in range(size)] for _ in range(size)]
    for x in range(1, size):
        for y in range(x + 1, size):
            if x == 1 or y == 1:
                binary[x][y] = binary[y][x] = ("edge",)
    target_unary, target_binary = transform_tables(unary, binary, mapping)

    result = adaptive_exact_pointline_transport(
        unary, target_unary, binary, target_binary, dimension)
    assert result is not None and result["isomorphic"]
    assert result["vector_map"][1] == mapping[1] == 2
    assert result["stats"]["max_branching_by_depth"][0] == 1
    assert result["stats"]["wl_color_classes"] == 2
    assert result["automorphism_order"] == 24
    print("joint 1-WL: uniform unary star relation pruned root candidates to 1")



def test_complete_group_small_dimension():
    dimension = 3
    size = 1 << dimension
    unary = [None] + [("constant",)] * (size - 1)
    binary = [[("sentinel",) for _ in range(size)] for _ in range(size)]
    for x in range(1, size):
        for y in range(x + 1, size):
            binary[x][y] = binary[y][x] = ("edge",)

    result = adaptive_exact_pointline_transport(
        unary, unary, binary, binary, dimension)
    assert result is not None and result["isomorphic"]
    assert result["automorphism_order"] == 168
    assert result["stats"]["orbit_pruned_candidates"] > 0
    assert result["stats"]["source_group_closure_complete"]
    assert result["stats"]["target_group_closure_complete"]
    assert result["stats"]["source_group_closure_size"] == 168
    assert len(result["automorphism_generators"]) < 167
    # The returned compact generator set must still generate all 168 maps.
    identity = tuple(range(size))
    generated = {identity}
    queue = [identity]
    for current in queue:
        for generator in result["automorphism_generators"]:
            candidate = tuple(generator[current[x]] for x in range(size))
            if candidate not in generated:
                generated.add(candidate)
                queue.append(candidate)
    assert len(generated) == result["automorphism_order"] == 168
    print("constant unary: all GL(3,2)=168 maps recovered exactly")


def test_nonisomorphic_tables():
    dimension = 3
    size = 1 << dimension
    unary = [None] + [("a",)] * (size - 1)
    target_unary = list(unary)
    target_unary[1] = ("different",)
    binary = [[("sentinel",) for _ in range(size)] for _ in range(size)]
    result = adaptive_exact_pointline_transport(
        unary, target_unary, binary, binary, dimension)
    assert result is not None and not result["isomorphic"]
    assert result["vector_map"] is None
    print("non-isomorphic unary tables: exact rejection PASS")


if __name__ == "__main__":
    test_unique_unary_prunes()
    test_rarest_signature_pivot_beats_fixed_basis()
    test_joint_wl_prunes_uniform_unary()
    test_complete_group_small_dimension()
    test_nonisomorphic_tables()
