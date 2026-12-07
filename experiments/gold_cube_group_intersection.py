#!/usr/bin/env python3
"""Finite checks for the Gold-cube linear-equivalence group and PointLine lift.

The asymptotic classification for t >= 5 is proved in
docs/gold-cube-group-intersection.md using the Gold-function EL theorem.
This script checks small finite fields, the lifted generators, and the
Jacobian-system dimension experiments used to design a polynomial recognizer.
"""

from itertools import permutations
import argparse
import random

PRIMITIVE = {
    3: 0b1011,       # x^3 + x + 1
    5: 0b100101,     # x^5 + x^2 + 1
    7: 0b10000011,   # x^7 + x + 1
    9: 0b1000010001, # x^9 + x^4 + 1
    11: 0b100000000101, # x^11 + x^2 + 1
}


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


def gf_inv(a, t, modulus):
    if a == 0:
        raise ZeroDivisionError
    return gf_pow(a, (1 << t) - 2, t, modulus)


def frobenius(a, i, t, modulus):
    for _ in range(i % t):
        a = gf_mul(a, a, t, modulus)
    return a


def beta(x, y, t, modulus):
    x2 = gf_mul(x, x, t, modulus)
    y2 = gf_mul(y, y, t, modulus)
    return gf_mul(x2, y, t, modulus) ^ gf_mul(x, y2, t, modulus)


def rank_vectors(vectors, dimension):
    pivots = [0] * dimension
    rank = 0
    for value in vectors:
        x = value
        while x:
            bit = x.bit_length() - 1
            if pivots[bit]:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                rank += 1
                break
    return rank


def apply_columns(columns, x):
    out = 0
    bit = 0
    while x:
        if x & 1:
            out ^= columns[bit]
        x >>= 1
        bit += 1
    return out


def linear_columns(table, dimension):
    if table[0] != 0:
        return None
    columns = tuple(table[1 << i] for i in range(dimension))
    if all(table[x] == apply_columns(columns, x)
           for x in range(1 << dimension)):
        return columns
    return None


def gf2_rref(rows, nvars):
    rows = list(rows)
    pivots = []
    row = 0
    for col in range(nvars):
        pivot = next((i for i in range(row, len(rows))
                      if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        for i in range(len(rows)):
            if i != row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[row]
        pivots.append(col)
        row += 1
        if row == len(rows):
            break
    return rows, pivots


def jacobian_slice(x, t, modulus):
    """Columns of y -> beta(x,y)."""
    return tuple(beta(x, 1 << j, t, modulus) for j in range(t))


def matrix_rows_from_columns(columns, t):
    return [[(columns[j] >> i) & 1 for j in range(t)]
            for i in range(t)]


def jacobian_system_dimension(t, modulus, pairs):
    """Nullity of X L_v = L_w Y and Y v = w for all (v,w)."""
    nvars = 2 * t * t
    equations = []

    def xvar(i, j):
        return i * t + j

    def yvar(i, j):
        return t * t + i * t + j

    for v, w in pairs:
        Lv = matrix_rows_from_columns(jacobian_slice(v, t, modulus), t)
        Lw = matrix_rows_from_columns(jacobian_slice(w, t, modulus), t)

        for i in range(t):
            for j in range(t):
                row = 0
                for h in range(t):
                    if Lv[h][j]:
                        row ^= 1 << xvar(i, h)
                for h in range(t):
                    if Lw[i][h]:
                        row ^= 1 << yvar(h, j)
                equations.append(row)

        for i in range(t):
            row = 0
            for j in range(t):
                if (v >> j) & 1:
                    row ^= 1 << yvar(i, j)
            if (w >> i) & 1:
                row ^= 1 << nvars
            equations.append(row)

    reduced, pivots = gf2_rref(equations, nvars)
    inconsistent = any(
        (row & ((1 << nvars) - 1)) == 0 and ((row >> nvars) & 1)
        for row in reduced
    )
    if inconsistent:
        return None
    return nvars - len(pivots)


def monomial_pair(a, i, t, modulus):
    q = 1 << t
    b_table = tuple(
        gf_mul(a, frobenius(x, i, t, modulus), t, modulus)
        for x in range(q)
    )
    a3 = gf_pow(a, 3, t, modulus)
    c_table = tuple(
        gf_mul(a3, frobenius(x, i, t, modulus), t, modulus)
        for x in range(q)
    )
    return b_table, c_table


def verify_gold_linear_equivalence_group(t):
    modulus = PRIMITIVE[t]
    q = 1 << t
    sigma = tuple(gf_pow(x, 3, t, modulus) for x in range(q))
    assert sorted(sigma) == list(range(q))

    # Exhaustive pair-table checks are inexpensive through dimension seven.
    if t <= 7:
        pairs = set()
        for a in range(1, q):
            for i in range(t):
                b_table, c_table = monomial_pair(a, i, t, modulus)
                for x in range(q):
                    assert sigma[b_table[x]] == c_table[sigma[x]]
                pairs.add((b_table, c_table))
        assert len(pairs) == t * (q - 1)

        alpha = 2
        b_alpha, c_alpha = monomial_pair(alpha, 0, t, modulus)
        b_frob, c_frob = monomial_pair(1, 1, t, modulus)

        def generated_pair_group():
            identity = (tuple(range(q)), tuple(range(q)))
            seen = {identity}
            queue = [identity]
            generators = [(b_alpha, c_alpha), (b_frob, c_frob)]
            while queue:
                b0, c0 = queue.pop()
                for bg, cg in generators:
                    b1 = tuple(bg[b0[x]] for x in range(q))
                    c1 = tuple(cg[c0[x]] for x in range(q))
                    pair = (b1, c1)
                    if pair not in seen:
                        seen.add(pair)
                        queue.append(pair)
            return seen

        assert generated_pair_group() == pairs
    else:
        rng = random.Random(7000 + t)
        for _ in range(256):
            a = rng.randrange(1, q)
            i = rng.randrange(t)
            b_table, c_table = monomial_pair(a, i, t, modulus)
            for x in range(q):
                assert sigma[b_table[x]] == c_table[sigma[x]]
    return t * (q - 1)


def exhaustive_gl3_check():
    t, modulus = 3, PRIMITIVE[3]
    q = 1 << t
    sigma = tuple(gf_pow(x, 3, t, modulus) for x in range(q))
    sigma_inverse = [0] * q
    for x, y in enumerate(sigma):
        sigma_inverse[y] = x

    found = set()
    nonzero = range(1, q)
    for columns in permutations(nonzero, t):
        if rank_vectors(columns, t) != t:
            continue
        b_table = tuple(apply_columns(columns, x) for x in range(q))
        c_table = tuple(
            sigma[b_table[sigma_inverse[y]]] for y in range(q)
        )
        c_columns = linear_columns(c_table, t)
        if c_columns is not None:
            found.add((b_table, c_table))

    expected = set()
    for a in range(1, q):
        for i in range(t):
            expected.add(monomial_pair(a, i, t, modulus))
    assert found == expected
    assert len(found) == 21
    return len(found)


def physical_map(a, i, t, modulus):
    """Lift (B,C) to f(u,xi)=(a^-3 F^i(u), a F^i(xi))."""
    q = 1 << t
    a_inv3 = gf_inv(gf_pow(a, 3, t, modulus), t, modulus)
    table = []
    for x in range(1 << (2 * t)):
        u = x & (q - 1)
        xi = x >> t
        u_image = gf_mul(a_inv3, frobenius(u, i, t, modulus), t, modulus)
        xi_image = gf_mul(a, frobenius(xi, i, t, modulus), t, modulus)
        table.append(u_image | (xi_image << t))
    return tuple(table)


def symplectic(x, y, t):
    mask = (1 << t) - 1
    u, xi = x & mask, x >> t
    v, eta = y & mask, y >> t
    return ((xi & v).bit_count() + (eta & u).bit_count()) & 1


def trace(x, t, modulus):
    total = 0
    y = x
    for _ in range(t):
        total ^= y
        y = gf_mul(y, y, t, modulus)
    assert total in (0, 1)
    return total


def private_relation(x, y, t, modulus):
    q = 1 << t
    u, xi = x & (q - 1), x >> t
    v, eta = y & (q - 1), y >> t
    return trace(
        gf_mul(gf_pow(xi, 3, t, modulus), v, t, modulus)
        ^ gf_mul(gf_pow(eta, 3, t, modulus), u, t, modulus),
        t, modulus
    )


def verify_pointline_lift(t):
    modulus = PRIMITIVE[t]
    q = 1 << t
    size = 1 << (2 * t)
    alpha = 2
    generators = [
        physical_map(alpha, 0, t, modulus),
        physical_map(1, 1, t, modulus),
    ]

    # Each generator is additive and preserves the private symplectic table.
    for g in generators:
        assert g[0] == 0
        for x in range(size):
            for i in range(2 * t):
                e = 1 << i
                assert g[x ^ e] == (g[x] ^ g[e])

    if t == 3:
        for g in generators:
            for x in range(size):
                for y in range(x + 1, size):
                    assert private_relation(x, y, t, modulus) == \
                           private_relation(g[x], g[y], t, modulus)
    else:
        rng = random.Random(1000 + t)
        for g in generators:
            for _ in range(5000):
                x = rng.randrange(size)
                y = rng.randrange(size)
                assert private_relation(x, y, t, modulus) == \
                       private_relation(g[x], g[y], t, modulus)

    # The lifted generators generate exactly t(2^t-1) maps.
    identity = tuple(range(size))
    seen = {identity}
    queue = [identity]
    while queue:
        current = queue.pop()
        for g in generators:
            candidate = tuple(g[current[x]] for x in range(size))
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    assert len(seen) == t * (q - 1)
    return len(seen)


def verify_polar_span(t):
    modulus = PRIMITIVE[t]
    q = 1 << t
    # beta(1,z) ranges over H_0; beta(x,x*z) ranges over x^3 H_0.
    # Choose x^3=2, so the two distinct hyperplanes span the full field.
    cube_root = gf_pow(2, pow(3, -1, q - 1), t, modulus)
    values = {beta(1, z, t, modulus) for z in range(q)}
    values.update(
        beta(cube_root, gf_mul(cube_root, z, t, modulus), t, modulus)
        for z in range(q)
    )
    assert rank_vectors(values, t) == t


def gold_three_probe_recurrence_nullity(t):
    """Nullity of the two reduced linearized polynomials L1,L2 in (G6)."""
    modulus = PRIMITIVE[t]
    q = 1 << t
    alpha = 2
    alpha2 = gf_mul(alpha, alpha, t, modulus)
    alpha4 = gf_mul(alpha2, alpha2, t, modulus)

    mu = {2: 1}
    for j in range(3, t - 1):
        a = frobenius(alpha, j - 1, t, modulus)
        a2 = gf_mul(a, a, t, modulus)
        a4 = gf_mul(a2, a2, t, modulus)
        numerator = gf_mul(a ^ alpha, a4 ^ alpha, t, modulus)
        denominator = gf_mul(a ^ alpha2, a4 ^ alpha2, t, modulus)
        lam = gf_mul(numerator, gf_inv(denominator, t, modulus),
                     t, modulus)
        mu[j] = gf_mul(lam, gf_mul(mu[j - 1], mu[j - 1], t, modulus),
                       t, modulus)

    def evaluate(c0):
        l1 = l2 = 0
        for j in range(2, t - 1):
            cpower = frobenius(c0, j - 2, t, modulus)
            alpha_2j = frobenius(alpha, j, t, modulus)
            alpha_2jp1 = frobenius(alpha, j + 1, t, modulus)
            coeff1 = gf_mul(mu[j], alpha_2j ^ alpha, t, modulus)
            coeff2 = gf_mul(mu[j], alpha_2jp1 ^ alpha2, t, modulus)
            l1 ^= gf_mul(coeff1, cpower, t, modulus)
            l2 ^= gf_mul(coeff2, cpower, t, modulus)
        return l1 | (l2 << t)

    columns = [evaluate(1 << i) for i in range(t)]
    return t - rank_vectors(columns, 2 * t)


def verify_jacobian_systems(t, exhaustive=False):
    modulus = PRIMITIVE[t]
    q = 1 << t
    alpha = 2
    w1, w2 = 1, alpha
    assert jacobian_system_dimension(
        t, modulus, [(w1, w1), (w2, w2)]
    ) == t

    # For t=3 and t=5, exhaust every independent target pair for fixed w1,w2.
    if t in (3, 5):
        dimensions = set()
        for v1 in range(1, q):
            for v2 in range(1, q):
                if v1 == v2:
                    continue
                d = jacobian_system_dimension(
                    t, modulus, [(v1, w1), (v2, w2)]
                )
                dimensions.add(d)
        assert dimensions == {t}

    # The three-probe identity system is rigid for the canonical primitive triple.
    triple = (1, alpha, gf_mul(alpha, alpha, t, modulus))
    assert rank_vectors(triple, t) == 3
    assert jacobian_system_dimension(
        t, modulus, [(w, w) for w in triple]
    ) == 0

    if t == 5:
        # The exhaustive option checks all 26,040 ordered independent triples.
        # CI uses a deterministic sample to keep the workflow lightweight.
        checked = 0
        if exhaustive:
            triples = (
                (w1, w2, w3)
                for w1 in range(1, q)
                for w2 in range(1, q)
                for w3 in range(1, q)
                if rank_vectors((w1, w2, w3), t) == 3
            )
        else:
            rng = random.Random(5005)
            triples = []
            while len(triples) < 512:
                triple0 = tuple(rng.sample(range(1, q), 3))
                if rank_vectors(triple0, t) == 3:
                    triples.append(triple0)
        for triple0 in triples:
            assert jacobian_system_dimension(
                t, modulus, [(w, w) for w in triple0]
            ) == 0
            checked += 1
        if exhaustive:
            assert checked == 26040

    if t in (7, 9, 11):
        rng = random.Random(3000 + t)
        for _ in range(128):
            triple0 = tuple(rng.sample(range(1, q), 3))
            if rank_vectors(triple0, t) == 3:
                assert jacobian_system_dimension(
                    t, modulus, [(w, w) for w in triple0]
                ) == 0

    if t == 9:
        # A triple contained in the proper subfield F_8 is not rigid.
        subfield_generator = 28
        subfield_triple = (
            1,
            subfield_generator,
            gf_mul(subfield_generator, subfield_generator, t, modulus),
        )
        assert rank_vectors(subfield_triple, t) == 3
        assert jacobian_system_dimension(
            t, modulus, [(w, w) for w in subfield_triple]
        ) == 2

    # Every genuine semilinear equivalence gives the same nullity by change of variables.
    if t <= 5:
        parameters = [(a, i) for a in range(1, q) for i in range(t)]
    else:
        rng = random.Random(9000 + t)
        parameters = [(rng.randrange(1, q), rng.randrange(t))
                      for _ in range(128)]
    for a, i in parameters:
        inverse_a = gf_inv(a, t, modulus)
        pairs = []
        for w in triple:
            v = frobenius(
                gf_mul(inverse_a, w, t, modulus),
                t - i, t, modulus
            )
            pairs.append((v, w))
        assert jacobian_system_dimension(t, modulus, pairs) == 0

    return t, t * (q - 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--exhaustive', action='store_true')
    args = parser.parse_args()
    for t in (3, 5, 7, 9, 11):
        order = verify_gold_linear_equivalence_group(t)
        verify_polar_span(t)
        d2, _ = verify_jacobian_systems(t, exhaustive=args.exhaustive)
        if t >= 5:
            reduced_nullity = gold_three_probe_recurrence_nullity(t)
            assert reduced_nullity == 0
            print(f"  reduced (G6) common-kernel nullity={reduced_nullity}")
        print(f"t={t}: Gold EL group order={order}; s=2 nullity={d2}; s=3 rigid probes PASS")

    gl3 = exhaustive_gl3_check()
    print(f"GL(3,2) exhaustive intersection: {gl3} pairs, exactly GammaL(1,8)")

    for t in (3, 5):
        group_order = verify_pointline_lift(t)
        print(f"PointLine lift t={t}: group order={group_order}; 2 generators PASS")

    print("All Gold-cube finite checks passed.")


if __name__ == "__main__":
    main()
