#!/usr/bin/env python3
"""Independent finite checks for the Lagrangian-fiber PointLine lower-bound family.

Uses only the Python standard library. The asymptotic arguments are in
../docs/complete-loglog-lower-bound.md; these checks validate finite identities
and the search-tree mechanism, not the asymptotic theorem by themselves.
"""

from collections import deque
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
    """Build the physical pair and simulate the outer Graph/Compare route."""
    k = 2 * t
    N = (1 << k) - 1
    sigma = gf_cube_map(t)

    lines = set()
    for q in range(1, N + 1):
        for r in range(q + 1, N + 1):
            lines.add(tuple(sorted((q, r, q ^ r))))
    expected_lines = N * (N - 1) // 6
    assert len(lines) == expected_lines

    # The first line vertices expose e1,e2,e1+e2, then e3,e1+e3, etc.
    special = [tuple(sorted((1, 2, 3)))]
    for i in range(2, k):
        e = 1 << i
        special.append(tuple(sorted((1, e, 1 ^ e))))
    line_order = special + sorted(lines - set(special))

    point_order = [1, 2, 3]
    for i in range(2, k):
        e = 1 << i
        point_order.extend((e, 1 ^ e))
    seen_points = set(point_order)
    point_order.extend(q for q in range(1, N + 1) if q not in seen_points)
    assert len(point_order) == N and len(set(point_order)) == N

    root = 0
    line_base = 1
    point_base = 1 + expected_lines
    private_base = point_base + N
    order = 1 + expected_lines + 2 * N
    point_id = {q: point_base + i for i, q in enumerate(point_order)}
    private_id = {q: private_base + i for i, q in enumerate(point_order)}
    line_id = {line: line_base + i for i, line in enumerate(line_order)}

    def build_graph(target=False):
        adjacency = [set() for _ in range(order)]

        def add_edge(u, v):
            adjacency[u].add(v)
            adjacency[v].add(u)

        for line in line_order:
            lv = line_id[line]
            add_edge(root, lv)
            for q in line:
                add_edge(lv, point_id[q])

        for q in range(1, N + 1):
            add_edge(point_id[q], private_id[q])

        for q in range(1, N + 1):
            for r in range(q + 1, N + 1):
                if target:
                    edge = symplectic(
                        pi(shear_F(q, t), sigma, t),
                        pi(shear_F(r, t), sigma, t), t
                    )
                else:
                    edge = symplectic(
                        pi(q, sigma, t), pi(r, sigma, t), t
                    )
                if edge:
                    add_edge(private_id[q], private_id[r])
        return adjacency

    source = build_graph(False)
    target = build_graph(True)
    assert source != target

    degrees = [len(row) for row in source]
    assert degrees[root] == expected_lines
    assert all(degrees[line_id[line]] == 4 for line in line_order)
    assert all(degrees[point_id[q]] == 1 << (k - 1)
               for q in range(1, N + 1))
    assert all(degrees[private_id[q]] == (1 << (k - 1)) + 1
               for q in range(1, N + 1))
    assert len(set(degrees)) == 4
    assert degrees[root] == max(degrees)

    reached = {root}
    queue = deque([root])
    while queue:
        u = queue.popleft()
        for v in source[u]:
            if v not in reached:
                reached.add(v)
                queue.append(v)
    assert len(reached) == order

    # Simulate the deterministic ascending-vertex layer scan.
    reached = {root}
    layer = [root]
    layers = []
    while layer:
        following = []
        for u in layer:
            for v in sorted(source[u]):
                if v not in reached:
                    reached.add(v)
                    following.append(v)
        layers.append(following)
        layer = following
    assert len(layers) == 4 and not layers[-1]
    assert [len(layers[i]) for i in range(3)] == [
        expected_lines, N, N
    ]
    discovered_points = [
        next(q for q in point_order if point_id[q] == v)
        for v in layers[1]
    ]
    assert discovered_points[:2 * k - 1] == point_order[:2 * k - 1]

    indexing = [0]
    indexed = {0}
    for q in discovered_points:
        if q in indexed:
            continue
        old = list(indexing)
        added = [q ^ u for u in old]
        assert len(set(added)) == len(added)
        assert not (set(added) & indexed)
        indexing.extend(added)
        indexed.update(added)
    assert indexing == list(range(1 << k))

    # The shear is a genuine PointLine isomorphism between distinct inputs.
    vertex_map = {root: root}
    for q in range(1, N + 1):
        vertex_map[point_id[q]] = point_id[shear_F(q, t)]
        vertex_map[private_id[q]] = private_id[shear_F(q, t)]
    for line in line_order:
        image = tuple(sorted(shear_F(q, t) for q in line))
        vertex_map[line_id[line]] = line_id[image]
    assert len(set(vertex_map.values())) == order
    for u in range(order):
        assert {vertex_map[v] for v in source[u]} == target[vertex_map[u]]

    # The private relation is strongly regular with lambda=mu=2^(k-2).
    private = [[0] * (N + 1) for _ in range(N + 1)]
    for q in range(1, N + 1):
        for r in range(q + 1, N + 1):
            private[q][r] = private[r][q] = symplectic(
                pi(q, sigma, t), pi(r, sigma, t), t
            )
    for x in range(1, N + 1):
        for y in range(x + 1, N + 1):
            common = sum(
                private[x][z] and private[y][z]
                for z in range(1, N + 1)
            )
            assert common == 1 << (k - 2)

    print(f"k={k}: physical PointLine pair has {order} vertices; "
          "connected/nonregular/unique-root checks PASS")
    print("  Graph/Compare layers and recovered basis order PASS")
    print("  non-identical rho-isomorphic pair and strongly regular private graph PASS")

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
