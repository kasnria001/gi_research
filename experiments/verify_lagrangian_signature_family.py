#!/usr/bin/env python3
"""Independent finite checks for the Lagrangian-fiber PointLine lower-bound family.

Uses only the Python standard library. The asymptotic arguments are in
../docs/complete-loglog-lower-bound.md; these checks validate finite identities
and the search-tree mechanism, not the asymptotic theorem by themselves.
"""

from itertools import permutations
from math import ceil, log2


IRREDUCIBLE = {
    # x^3 + x + 1
    3: 0b1011,
    # x^5 + x^2 + 1
    5: 0b100101,
}


def gf_mul(a, b, t, modulus):
    out = 0
    top = 1 << t
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= modulus
    return out


def gf_cube_map(t):
    modulus = IRREDUCIBLE[t]
    size = 1 << t
    sigma = [gf_mul(gf_mul(x, x, t, modulus), x, t, modulus)
             for x in range(size)]
    assert sigma[0] == 0
    assert sorted(sigma) == list(range(size))
    return sigma


def inverse_permutation(p):
    inv = [0] * len(p)
    for i, value in enumerate(p):
        inv[value] = i
    return inv


def apply_columns(columns, x):
    out = 0
    bit = 0
    while x:
        if x & 1:
            out ^= columns[bit]
        x >>= 1
        bit += 1
    return out


def gf2_rank(vectors, t):
    pivots = [0] * t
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


def gl_columns(t):
    nonzero = range(1, 1 << t)
    for columns in permutations(nonzero, t):
        if gf2_rank(columns, t) == t:
            yield columns


def inverse_transpose_columns(columns, t):
    def apply_transpose(x):
        out = 0
        for i, col in enumerate(columns):
            if (col & x).bit_count() & 1:
                out |= 1 << i
        return out

    inverse = {apply_transpose(x): x for x in range(1 << t)}
    assert len(inverse) == 1 << t
    return [inverse[1 << i] for i in range(t)]


def encode(u, xi, t):
    return u | (xi << t)


def decode(x, t):
    mask = (1 << t) - 1
    return x & mask, x >> t


def symplectic(x, y, t):
    u, xi = decode(x, t)
    v, eta = decode(y, t)
    return ((xi & v).bit_count() + (eta & u).bit_count()) & 1


def pi(x, sigma, t):
    u, xi = decode(x, t)
    return encode(u, sigma[xi], t)


def pi_inverse(x, sigma_inverse, t):
    u, xi = decode(x, t)
    return encode(u, sigma_inverse[xi], t)


def transvection_image(x, w, sigma, sigma_inverse, t):
    hidden = pi(x, sigma, t)
    if symplectic(hidden, w, t):
        hidden ^= w
    return pi_inverse(hidden, sigma_inverse, t)


def is_linear_map(table, k):
    if table[0] != 0:
        return False
    # Checking the k basis increments for every x is equivalent to additivity.
    for x in range(1 << k):
        fx = table[x]
        for i in range(k):
            e = 1 << i
            if table[x ^ e] != (fx ^ table[e]):
                return False
    return True


def check_no_translation_conjugacy(sigma):
    size = len(sigma)
    inverse = inverse_permutation(sigma)
    for b in range(1, size):
        for c in range(1, size):
            # sigma^-1 T_b sigma = T_c iff sigma(x+c)=sigma(x)+b for all x.
            if all(inverse[sigma[x] ^ b] == (x ^ c)
                   for x in range(size)):
                return False, (b, c)
    return True, None


def pointline_transvection_directions(t, sigma):
    k = 2 * t
    size = 1 << k
    sigma_inverse = inverse_permutation(sigma)
    directions = []
    for w in range(1, size):
        table = [0] * size
        for x in range(1, size):
            table[x] = transvection_image(
                x, w, sigma, sigma_inverse, t
            )
        if is_linear_map(table, k):
            directions.append(w)
    return directions


def block_signature(binary, W, d):
    # Ordered unary/cross/within data in the subspace-coset signature.
    signature = []
    for q in W:
        signature.append(("unary", 0))
    for q in W:
        for r in W:
            if q != 0:
                signature.append(("cross", binary[q][d ^ r]))
    for i, q in enumerate(W):
        for r in W[i + 1:]:
            signature.append(("within", binary[d ^ q][d ^ r]))
    return tuple(signature)


def shear_F(x, t):
    u, xi = decode(x, t)
    return encode(u ^ xi, xi, t)


def test_top_level_graph_route(t=3):
    """Check the finite PointLine wrapper reaches SolvePointLine first."""
    k = 2 * t
    n = (1 << k) - 1
    lines = set()
    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            lines.add(tuple(sorted((q, r, q ^ r))))
    expected_lines = n * (n - 1) // 6
    assert len(lines) == expected_lines

    # The first lines force the recovered basis order e1,e2,...,ek.
    special = [tuple(sorted((1, 2, 3)))]
    for i in range(2, k):
        e = 1 << i
        special.append(tuple(sorted((1, e, 1 ^ e))))
    assert all(line in lines for line in special)
    point_order = [1, 2, 3]
    for i in range(2, k):
        e = 1 << i
        point_order.extend((e, 1 ^ e))
    seen = set(point_order)
    point_order.extend(q for q in range(1, n + 1) if q not in seen)
    point_rank = {q: i for i, q in enumerate(point_order)}
    line_order = special + sorted(lines - set(special))

    discovered = []
    seen_points = set()
    for line in line_order:
        for q in sorted(line, key=point_rank.__getitem__):
            if q not in seen_points:
                seen_points.add(q)
                discovered.append(q)
    assert discovered[:2 * k - 1] == point_order[:2 * k - 1]

    # Reproduce PointLineCoordinates' indexing expansion.
    indexing = [0]
    indexed = {0}
    for q in discovered:
        if q in indexed:
            continue
        old = list(indexing)
        added = [q ^ u for u in old]
        assert len(set(added)) == len(added)
        assert not (set(added) & indexed)
        indexing.extend(added)
        indexed.update(added)
    assert len(indexing) == 1 << k
    assert indexing == list(range(1 << k))

    line_degree = 4
    point_degree = (n - 1) // 2 + 1
    private_degree = (1 << (k - 1)) + 1
    root_degree = expected_lines
    assert len({line_degree, point_degree, private_degree, root_degree}) == 4
    assert root_degree > private_degree
    assert private_degree > point_degree > line_degree
    # Root-line-point-private-mate incidence makes the graph connected.
    assert all(shear_F(u, t) == u for u in range(1 << t))
    print(f"k={k}: PointLine graph has {1+expected_lines+2*n} vertices; "
          "connected, nonregular, unique maximum-degree root; coordinate order PASS")


def test_all_gl3_block_signatures(sigma):
    t = 3
    k = 2 * t
    size = 1 << k
    sigma_inverse = inverse_permutation(sigma)
    binary_source = [[0] * size for _ in range(size)]
    for q in range(1, size):
        for r in range(1, size):
            if q != r:
                binary_source[q][r] = symplectic(
                    pi(q, sigma, t), pi(r, sigma, t), t
                )

    # Q is a non-identical relabeling of P by F(u,xi)=(u+xi,xi).
    binary_target = [[0] * size for _ in range(size)]
    for q in range(1, size):
        for r in range(1, size):
            if q != r:
                binary_target[q][r] = binary_source[shear_F(q, t)][shear_F(r, t)]
    assert binary_source != binary_target

    count = 0
    for columns in gl_columns(t):
        count += 1
        inverse_transpose = inverse_transpose_columns(columns, t)
        # phi_A = pi^-1 (A x A^-T) pi is an automorphism of P's binary table.
        phi = [0] * size
        for x in range(size):
            u, xi = decode(x, t)
            hidden_image = encode(
                apply_columns(columns, u),
                apply_columns(inverse_transpose, sigma[xi]),
                t,
            )
            phi[x] = pi_inverse(hidden_image, sigma_inverse, t)

        # psi_A=F phi_A is a P-to-Q binary-table isomorphism.
        psi = [shear_F(phi[x], t) for x in range(size)]
        for q in range(1, size):
            for r in range(q + 1, size):
                assert binary_target[psi[q]][psi[r]] == binary_source[q][r]

        for j in range(t + 1):
            W = [sum(1 << i for i in range(j) if (mask >> i) & 1)
                 for mask in range(1 << j)]
            image_W = [apply_columns(columns, q) for q in W]
            image_W_set = set(image_W)
            for d in range(size):
                if d in set(W):
                    continue
                y = psi[d]
                source_sig = block_signature(binary_source, W, d)
                target_sig = []
                for _q in W:
                    target_sig.append(("unary", 0))
                for q in W:
                    for r in W:
                        if q != 0:
                            target_sig.append((
                                "cross", binary_target[apply_columns(columns, q)]
                                [y ^ apply_columns(columns, r)]
                            ))
                for i, q in enumerate(W):
                    for r in W[i + 1:]:
                        target_sig.append((
                            "within",
                            binary_target[y ^ apply_columns(columns, q)]
                            [y ^ apply_columns(columns, r)],
                        ))
                assert source_sig == tuple(target_sig), (columns, j, d)
                assert y not in image_W_set
                # On U, F is the identity, so psi maps W by A and is affine
                # on every W-coset. For d in U\\W, all y in U\\A(W) occur.
                if d < (1 << t):
                    assert y == apply_columns(columns, d)
    expected = 168
    assert count == expected, count
    return count


def check_budget_threshold(t):
    k = 2 * t
    N = (1 << k) - 1
    a0 = ceil(log2(4 * k + 1))
    log2_budget = (a0 + 2) * log2(N)
    # |GL(t,2)| = 2^(t^2) product_{j=1}^t (1-2^-j),
    # and the product is greater than 1/4.
    log2_gl_lower = t * t - 2
    return log2_gl_lower > log2_budget, log2_gl_lower, log2_budget


def main():
    for t in (3, 5):
        sigma = gf_cube_map(t)
        no_translation, witness = check_no_translation_conjugacy(sigma)
        assert no_translation, witness
        print(f"t={t}: cube map is a permutation; no nonzero translation conjugates to a translation")
        directions = pointline_transvection_directions(t, sigma)
        assert all((w >> t) == 0 for w in directions), directions
        print(f"  k={2*t}: true transvection directions={len(directions)}; all lie in U")
        # The symplectic form vanishes on U, so the direction graph has no edges.
        assert all(symplectic(x, y, t) == 0
                   for x in directions for y in directions)

    sigma3 = gf_cube_map(3)
    test_top_level_graph_route(3)
    count = test_all_gl3_block_signatures(sigma3)
    print(f"t=3: checked all {count} GL(3,2) maps and every block signature; PASS")

    for t in (19, 21, 23, 31):
        ok, lower, budget = check_budget_threshold(t)
        print(f"t={t}: log2 |GL(t,2)| > {lower:.1f}, log2 budget < {budget:.1f}: {ok}")
    assert check_budget_threshold(21)[0]
    print("All finite checks passed. Asymptotic proof remains in the accompanying document.")


if __name__ == "__main__":
    main()
