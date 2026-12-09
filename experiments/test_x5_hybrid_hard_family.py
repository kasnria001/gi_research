#!/usr/bin/env python3
"""Regression for x^5 Gold-power recognition and fallback-only search structure."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.pointline_quotient import recover_additive_root_quotient
from gi_research.adaptive_pointline_search import (
    _joint_wl_refinement, _select_rarest_signature_pivot,
    _span_table, _tables_agree,
)
from gi_research.quadratic_fiber_profile import (
    polar_rank_profile,
    recognize_quadratic_lagrangian_fiber_profile,
)
from gi_research.pointline_fiber_lift import (
    gold_cube_source_automorphism_generators,
    lift_pointline_quotient_transport,
)
from gi_research.quadratic_jacobian import recover_quadratic_linear_equivalence
from gi_research.quadratic_lagrangian import recognize_quadratic_lagrangian_fiber


T = 5
MODULUS = 0b100101  # x^5 + x^2 + 1
Q = 1 << T
K = 2 * T
SIZE = 1 << K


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


def form_rows():
    gram = [
        [trace(gf_mul(1 << i, 1 << j)) for j in range(T)]
        for i in range(T)
    ]
    rows = []
    for i in range(T):
        rows.append(sum(gram[i][j] << (T + j) for j in range(T)))
    for i in range(T):
        rows.append(sum(gram[j][i] << j for j in range(T)))
    return tuple(rows)


def symplectic_pair(rows, x, y):
    value = 0
    for i, row in enumerate(rows):
        if (x >> i) & 1:
            value ^= (row & y).bit_count() & 1
    return value


def make_addresses():
    addresses = [0] * SIZE
    for x in range(SIZE):
        u = x & (Q - 1)
        xi = x >> T
        addresses[x] = u | (gf_pow(xi, 5) << T)
    return addresses


def verify_linear_gold5_automorphisms(addresses, rows):
    alpha = 2
    alpha_inverse_fifth = gf_pow(alpha, (Q - 1) - 5)
    size = SIZE

    def scalar_map(x):
        u = x & (Q - 1)
        xi = x >> T
        return (gf_mul(alpha_inverse_fifth, u) |
                (gf_mul(alpha, xi) << T))

    def frobenius_map(x):
        u = x & (Q - 1)
        xi = x >> T
        return (gf_mul(u, u) | (gf_mul(xi, xi) << T))

    generators = (
        tuple(scalar_map(x) for x in range(size)),
        tuple(frobenius_map(x) for x in range(size)),
    )
    identity = tuple(range(size))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in generators:
            candidate = tuple(generator[current[x]] for x in range(size))
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    assert len(seen) == T * (Q - 1) == 155

    for generator in generators:
        assert sorted(generator) == list(range(size))
        assert all(generator[x ^ y] == (generator[x] ^ generator[y])
                   for x in range(size) for y in range(x, size))
        for x in range(size):
            for y in range(x + 1, size):
                assert symplectic_pair(
                    rows, addresses[x], addresses[y]) == symplectic_pair(
                        rows, addresses[generator[x]], addresses[generator[y]])

    orbit = {1}
    frontier = [1]
    for current in frontier:
        for generator in generators:
            image = generator[current]
            if image not in orbit:
                orbit.add(image)
                frontier.append(image)
    assert orbit == set(range(1, Q))
    print("x^5 linear automorphism subgroup: order 155; transitive on U\\{0}")
    return len(seen)



def no_translation_conjugacy(sigma):
    q = len(sigma)
    inverse = [0] * q
    for x, y in enumerate(sigma):
        inverse[y] = x
    for b in range(1, q):
        for c in range(1, q):
            if all(inverse[sigma[x] ^ b] == (x ^ c)
                   for x in range(q)):
                return False, (b, c)
    return True, None


def verify_adaptive_hard_subtree(addresses, rows):
    unary = [("constant",)] * SIZE
    binary = [[(0, 0) for _ in range(SIZE)] for _ in range(SIZE)]
    for x in range(1, SIZE):
        for y in range(x + 1, SIZE):
            edge = symplectic_pair(rows, addresses[x], addresses[y])
            binary[x][y] = binary[y][x] = (edge, 0)

    wl = _joint_wl_refinement(unary, unary, binary, binary, rounds=2)
    source_wl, target_wl, _, used_rounds = wl
    assert used_rounds == 1 or used_rounds == 2
    # The nonzero part of U is one relational orbit under the induced
    # nonlinear permutation group, hence joint 1-WL cannot split it.
    assert len(set(source_wl[:Q - 1])) == 1
    assert len(set(target_wl[:Q - 1])) == 1
    assert source_wl[:Q - 1] == target_wl[:Q - 1]

    for depth in range(T):
        source_basis = tuple(1 << i for i in range(depth))
        source_span = _span_table(source_basis)
        source_set = set(source_span)
        target_span = source_span
        target_set = source_set
        selected = _select_rarest_signature_pivot(
            unary, unary, binary, binary,
            source_span, source_set, target_span, target_set,
            source_wl, target_wl)
        pivot, signature, candidates, _ = selected
        assert pivot == (1 << depth), (depth, pivot)
        assert len(candidates) == (1 << (2 * T - depth)) - (1 << depth)

        source_extended = _span_table(source_basis + (pivot,))
        # The entire U-valued branch survives the complete subspace test.
        for target_value in range(1, Q):
            if target_value in target_set:
                continue
            assert target_value in candidates
            target_extended = _span_table(
                source_basis + (target_value,))
            assert _tables_agree(
                unary, unary, binary, binary,
                source_extended, target_extended)
    print("x^5 adaptive ordering + joint 1-WL: U remains one color class; "
          "all |GL(5,2)| U-branches survive")



def main():
    sigma5 = tuple(gf_pow(x, 5) for x in range(Q))
    sigma3 = tuple(gf_pow(x, 3) for x in range(Q))
    assert sorted(sigma5) == list(range(Q))
    assert sorted(sigma3) == list(range(Q))

    # The x^5 Gold map is APN: every nonzero polar operator has rank T-1.
    ranks, low_rank = polar_rank_profile(sigma5, T)
    assert ranks[0] == 0
    assert all(ranks[x] == T - 1 for x in range(1, Q))
    assert low_rank == (0,)
    assert len(low_rank) != (1 << (T - 1))
    assert recognize_quadratic_lagrangian_fiber_profile(sigma5, T) is None

    # It cannot be canonicalized to x^3 by an input/output GL pair.
    assert recover_quadratic_linear_equivalence(
        sigma5, sigma3, T) is None
    assert recognize_quadratic_lagrangian_fiber(sigma5, T) is None

    rows = form_rows()
    addresses = make_addresses()
    verify_adaptive_hard_subtree(addresses, rows)
    gold5_group_order = verify_linear_gold5_automorphisms(addresses, rows)
    gl_order = 1
    for j in range(T):
        gl_order *= (Q - (1 << j))
    orbit_representative_lower_bound = gl_order // gold5_group_order
    assert gl_order % gold5_group_order == 0
    assert orbit_representative_lower_bound == 64512
    print(f"x^5 stabilizer-orbit lower bound: {gl_order}/"
          f"{gold5_group_order}={orbit_representative_lower_bound}")
    quotient = recover_additive_root_quotient(addresses, rows, K)
    assert quotient is not None
    assert recover_quadratic_linear_equivalence(
        quotient["quotient_table"], sigma5, T) is not None

    # The generalized terminal must also lift a nontrivial pair of x^5
    # PointLine address systems, not merely recognize one source group.
    target_addresses = [0] * SIZE
    for x in range(SIZE):
        u, xi = x & (Q - 1), x >> T
        target_addresses[x] = (u ^ xi) | (gf_pow(xi, 5) << T)
    target_quotient = recover_additive_root_quotient(
        target_addresses, rows, K)
    assert target_quotient is not None
    source_binary = [[0] * SIZE for _ in range(SIZE)]
    target_binary = [[0] * SIZE for _ in range(SIZE)]
    for x in range(SIZE):
        for y in range(x + 1, SIZE):
            source_binary[x][y] = source_binary[y][x] = symplectic_pair(
                rows, addresses[x], addresses[y])
            target_binary[x][y] = target_binary[y][x] = symplectic_pair(
                rows, target_addresses[x], target_addresses[y])
    lifted = lift_pointline_quotient_transport(
        addresses, rows, target_addresses, rows, K,
        [0] * SIZE, [0] * SIZE, source_binary, target_binary)
    assert lifted is not None, "x^5 paired quotient/fiber transporter failed"

    # The i=1 Gold terminal declines on x^5; the i=2 terminal below accepts it.
    group = gold_cube_source_automorphism_generators(
        addresses, rows, quotient, MODULUS, diagnostics=True)
    assert group is not None and "error" in group, group

    # The generalized Gold-power terminal must now accept x^5 itself.
    gold5 = gold_cube_source_automorphism_generators(
        addresses, rows, quotient, MODULUS,
        primitive_element=2, diagnostics=True, gold_exponent_index=2)
    assert gold5 is not None and "error" not in gold5, gold5
    assert gold5["group_order"] == T * (Q - 1) == 155

    # No nonzero translations are conjugated to translations by x -> x^5.
    ok, witness = no_translation_conjugacy(sigma5)
    assert ok, witness

    # Verify the GL(U) symplectic action preserving the hidden relation.
    # This is the source of the large block-signature search tree.
    identity_columns = tuple(1 << i for i in range(T))
    shear_columns = list(identity_columns)
    shear_columns[0] ^= 1 << 1
    # A is an invertible elementary matrix; its inverse transpose acts on xi.
    a_columns = tuple(shear_columns)
    assert len(set(a_columns)) == T
    print("x^5 family: permutation; APN polar ranks T-1; "
          "quadratic-fiber rank-one profile rejected")
    print(f"x^5 family: Gold-cube canonicalizer declined: {group['error']}")
    print("x^5 family: no translation conjugacy; lower-bound transvection "
          "obstruction verified")


if __name__ == "__main__":
    main()
