#!/usr/bin/env python3
"""Finite verifier for the quadratic Lagrangian-fiber BSGS prototype."""
from itertools import permutations
from math import prod

PRIMITIVE = {2: 0b111, 3: 0b1011}


def m_apply(x, p, s):
    out = 0
    for i in range(s):
        if (x >> i) & 1:
            y = 1 << (i + 1)
            if y & (1 << s):
                y ^= p
            out ^= y
    return out


def poly_apply(x, q, p, s):
    out, power = 0, x
    for i in range(s):
        if (q >> i) & 1:
            out ^= power
        power = m_apply(power, p, s)
    return out


def sigma(x, p, s):
    a, z = x & 1, x >> 1
    return a | ((z ^ (m_apply(z, p, s) if a else 0)) << 1)


def rank(vs, n):
    pivots, r = [0] * n, 0
    for x in vs:
        while x:
            b = x.bit_length() - 1
            if pivots[b]:
                x ^= pivots[b]
            else:
                pivots[b] = x
                r += 1
                break
    return r


def span_basis(vs, n):
    out = []
    for x in vs:
        if rank(out + [x], n) > len(out):
            out.append(x)
    return out


def apply(cols, x):
    out, i = 0, 0
    while x:
        if x & 1:
            out ^= cols[i]
        x >>= 1
        i += 1
    return out


def compose(a, b):
    return tuple(apply(a, x) for x in b)


def inverse(cols, n):
    rows = []
    for i in range(n):
        left = sum(((cols[j] >> i) & 1) << j for j in range(n))
        rows.append(left | (1 << (n + i)))
    for col in range(n):
        pivot = next((r for r in range(col, n)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            raise ValueError("singular")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(n):
            if r != col and ((rows[r] >> col) & 1):
                rows[r] ^= rows[col]
    rr = [x >> n for x in rows]
    return tuple(sum(((rr[i] >> j) & 1) << i for i in range(n))
                 for j in range(n))


def transpose(cols, n):
    return tuple(sum(((cols[i] >> j) & 1) << i for i in range(n))
                 for j in range(n))


def coords(basis, value, n):
    m = len(basis)
    rows = []
    for bit in range(n):
        left = sum(((basis[j] >> bit) & 1) << j for j in range(m))
        rows.append(left | (((value >> bit) & 1) << m))
    pr, pc = 0, []
    for col in range(m):
        pivot = next((r for r in range(pr, n) if (rows[r] >> col) & 1), None)
        if pivot is None:
            raise ValueError("dependent")
        rows[pr], rows[pivot] = rows[pivot], rows[pr]
        for r in range(n):
            if r != pr and ((rows[r] >> col) & 1):
                rows[r] ^= rows[pr]
        pc.append(col)
        pr += 1
    if any((rows[r] & ((1 << m) - 1)) == 0 and ((rows[r] >> m) & 1)
           for r in range(pr, n)):
        raise ValueError("outside span")
    return sum(((rows[r] >> m) & 1) << c for r, c in enumerate(pc))


def linear_cols(table, n):
    if table[0] != 0:
        return None
    for x in range(1 << n):
        for i in range(n):
            e = 1 << i
            if table[x ^ e] != (table[x] ^ table[e]):
                return None
    return tuple(table[1 << i] for i in range(n))


def recognize(table, t, expected_p):
    s, size = t - 1, 1 << t
    if table[0] or sorted(table) != list(range(size)):
        return None

    def beta(x, y):
        return table[x ^ y] ^ table[x] ^ table[y]

    hset = []
    for x in range(size):
        r = rank([beta(x, 1 << i) for i in range(t)], t)
        if r <= 1:
            hset.append(x)
        elif r != s:
            return None
    if len(hset) != (1 << s):
        return None
    hb = span_basis(hset, t)
    if len(hb) != s:
        return None
    H = {apply(tuple(hb), z) for z in range(1 << s)}
    if H != set(hset):
        return None
    if any(beta(x, y) or table[x ^ y] != (table[x] ^ table[y])
           for x in H for y in H):
        return None
    e = next(x for x in range(size) if x not in H)
    db, ib = [e] + hb, [table[e]] + [table[h] for h in hb]
    if rank(db, t) != t or rank(ib, t) != t:
        return None
    L = compose(tuple(ib), inverse(tuple(db), t))
    Linv = inverse(L, t)
    M = {z: apply(Linv, beta(e, z)) for z in H}
    if any(v not in H for v in M.values()):
        return None
    mi = [M[h] for h in hb]
    if rank(mi, t) != s or rank([hb[i] ^ mi[i] for i in range(s)], t) != s:
        return None
    cyc = None
    for v in hb:
        orbit = [v]
        for _ in range(1, s):
            orbit.append(M[orbit[-1]])
        if rank(orbit, t) == s:
            q = coords(orbit, M[orbit[-1]], t)
            if ((1 << s) | q) == expected_p:
                cyc = orbit
                break
    if cyc is None:
        return None
    P = [e] + cyc
    Pinv = inverse(tuple(P), t)
    for x in range(size):
        acoord = apply(Pinv, x)
        a, z = acoord & 1, acoord >> 1
        canonical = a | ((z ^ (poly_apply(z, 0b10, expected_p, s)
                                 if a else 0)) << 1)
        if apply(L, apply(tuple(P), canonical)) != table[x]:
            return None
    return {"minimal_polynomial": expected_p, "basis": tuple(P), "L": L}


def random_gl(n, seed):
    cols, x = [], seed
    while len(cols) < n:
        x = (1103515245 * x + 12345) & 0x7fffffff
        v = (x ^ (x >> 7) ^ (1 << (len(cols) % n))) & ((1 << n) - 1)
        if rank(cols + [v], n) > len(cols):
            cols.append(v)
    return tuple(cols)


def quotient_pair(w, q, p, s):
    t = s + 1
    dcols = tuple(poly_apply(1 << i, q, p, s) for i in range(s))

    def D(z):
        return apply(dcols, z)

    Mw = m_apply(w, p, s)

    def B(x):
        a, z = x & 1, x >> 1
        return a | (((a * w) ^ D(z)) << 1)

    def C(x):
        a, z = x & 1, x >> 1
        return a | (((a * (w ^ Mw)) ^ D(z)) << 1)

    bt, ct = tuple(B(x) for x in range(1 << t)), tuple(C(x) for x in range(1 << t))
    return linear_cols(ct, t), linear_cols(bt, t)


def all_gl(n):
    for c in permutations(range(1, 1 << n), n):
        if rank(c, n) == n:
            yield tuple(c)


def verify_pairs(s):
    t, p = s + 1, PRIMITIVE[s]
    sig = tuple(sigma(x, p, s) for x in range(1 << t))
    inv = [0] * len(sig)
    for x, y in enumerate(sig):
        inv[y] = x
    formula = set()
    for w in range(1 << s):
        for q in range(1, 1 << s):
            C, B = quotient_pair(w, q, p, s)
            assert C is not None and B is not None
            assert all(apply(C, sig[x]) == sig[apply(B, x)] for x in range(1 << t))
            formula.add((C, B))
    brute, checked = set(), 0
    for B in all_gl(t):
        checked += 1
        tab = tuple(sig[apply(B, inv[y])] for y in range(1 << t))
        C = linear_cols(tab, t)
        if C is not None:
            brute.add((C, B))
    assert formula == brute
    assert len(formula) == (1 << s) * ((1 << s) - 1)
    return len(formula), checked


def pi(x, p, s):
    t = s + 1
    u, xi = x & ((1 << t) - 1), x >> t
    return u | (sigma(xi, p, s) << t)


def symp(x, y, t):
    mask = (1 << t) - 1
    u, xi, v, eta = x & mask, x >> t, y & mask, y >> t
    return ((xi & v).bit_count() + (eta & u).bit_count()) & 1


def physical_map(w, q, eps, p, s):
    t = s + 1
    C, B = quotient_pair(w, q, p, s)
    A = transpose(inverse(C, t), t)
    ae = apply(A, 1)
    out = []
    for x in range(1 << (2 * t)):
        u, xi = x & ((1 << t) - 1), x >> t
        ui = apply(A, u) ^ (ae if eps and (xi & 1) else 0)
        out.append(ui | (apply(B, xi) << t))
    return tuple(out)


def verify_lift(s):
    t, p = s + 1, PRIMITIVE[s]
    size, group, maps = 1 << (2 * t), set(), []
    for w in range(1 << s):
        for q in range(1, 1 << s):
            for eps in (0, 1):
                f = physical_map(w, q, eps, p, s)
                group.add(f)
                maps.append(f)
    assert len(group) == (1 << (s + 1)) * ((1 << s) - 1)
    for f in maps:
        for x in range(size):
            for i in range(2 * t):
                e = 1 << i
                assert f[x ^ e] == (f[x] ^ f[e])
        for x in range(1, size):
            for y in range(x + 1, size):
                assert symp(pi(x, p, s), pi(y, p, s), t) == \
                       symp(pi(f[x], p, s), pi(f[y], p, s), t)
    gens = [physical_map(1 << i, 1, 0, p, s) for i in range(s)]
    gens += [physical_map(0, 2, 0, p, s), physical_map(0, 1, 1, p, s)]
    identity = tuple(range(size))
    generated, queue = {identity}, [identity]
    while queue:
        x = queue.pop()
        for g in gens:
            y = tuple(g[x[i]] for i in range(size))
            if y not in generated:
                generated.add(y)
                queue.append(y)
    assert generated == group
    return len(group), len(gens)


def verify_cross_pair(s):
    t, p = s + 1, PRIMITIVE[s]
    size = 1 << (2 * t)

    def rho(x):
        u, xi = x & ((1 << t) - 1), x >> t
        return (u ^ xi) | (xi << t)

    P, Q = [[0] * size for _ in range(size)], [[0] * size for _ in range(size)]
    for x in range(1, size):
        for y in range(x + 1, size):
            bit = symp(pi(x, p, s), pi(y, p, s), t)
            P[x][y] = P[y][x] = bit
            Q[rho(x)][rho(y)] = Q[rho(y)][rho(x)] = bit
    assert P != Q
    for x in range(size):
        for y in range(size):
            assert rho(x ^ y) == (rho(x) ^ rho(y))
            assert Q[rho(x)][rho(y)] == P[x][y]


def bsgs_transversal(i, target, n):
    cols = [1 << j for j in range(i)] + [target]
    r = rank(cols, n)
    for j in range(n):
        if r == n:
            break
        e = 1 << j
        if rank(cols + [e], n) > r:
            cols.append(e)
            r += 1
    assert r == n
    return tuple(cols)


def build_bsgs(n):
    levels, count = [], 0
    for i in range(n):
        span = {x for x in range(1 << n)
                if all(((x >> j) & 1) == 0 for j in range(i, n))}
        orbit = [x for x in range(1, 1 << n) if x not in span]
        trans = {x: bsgs_transversal(i, x, n) for x in orbit}
        for x, g in trans.items():
            assert rank(g, n) == n and g[i] == x
            assert all(g[j] == (1 << j) for j in range(i))
        levels.append(trans)
        count += len(trans)
    return levels, count


def sift(g, levels):
    n, cur, factors = len(g), tuple(g), []
    for i, trans in enumerate(levels):
        r = trans[cur[i]]
        factors.append(r)
        cur = compose(inverse(r, n), cur)
        assert all(cur[j] == (1 << j) for j in range(i + 1))
    assert cur == tuple(1 << i for i in range(n))
    prodg = tuple(1 << i for i in range(n))
    for r in factors:
        prodg = compose(prodg, r)
    assert prodg == tuple(g)


def main():
    for s in (2, 3):
        t, p = s + 1, PRIMITIVE[s]
        base = tuple(sigma(x, p, s) for x in range(1 << t))
        for seed in range(1, 8):
            pin, pout = random_gl(t, seed * 17 + 3), random_gl(t, seed * 29 + 5)
            piout = inverse(pout, t)
            table = tuple(apply(piout, base[apply(pin, x)]) for x in range(1 << t))
            assert recognize(table, t, p) is not None
        print(f"t={t}: quadratic normal form recognized under 7 independent basis changes")
        pairs, checked = verify_pairs(s)
        print(f"  quotient pairs={pairs}; exhaustively checked GL({t},2)={checked}")
        group, gens = verify_lift(s)
        verify_cross_pair(s)
        print(f"  lifted automorphism group={group}; generators={gens}; non-identical cross-pair PASS")

    s, t, p = 5, 5, 0b100101

    def field_mul(a, b):
        out, top, mask = 0, 1 << s, (1 << s) - 1
        while b:
            if b & 1:
                out ^= a
            b >>= 1
            a <<= 1
            if a & top:
                a ^= p
            a &= mask
        return out

    cube = tuple(field_mul(field_mul(x, x), x) for x in range(1 << s))
    assert recognize(cube, s, p) is None
    print("Gold cube family rejected by quadratic-fiber recognizer: PASS")

    for t in (3, 4, 5, 6):
        levels, stored = build_bsgs(t)
        order = prod((1 << t) - (1 << i) for i in range(t))
        if t <= 4:
            tested = 0
            for g in all_gl(t):
                sift(g, levels)
                tested += 1
        else:
            tested = 0
            for seed in range(1, 200):
                cols = tuple(((seed * (2 * i + 3) + (1 << i) + 17 * i)
                              & ((1 << t) - 1)) for i in range(t))
                if rank(cols, t) == t:
                    sift(cols, levels)
                    tested += 1
        assert stored == sum((1 << t) - (1 << i) for i in range(t))
        print(f"GL({t},2): order={order}; stored transversals={stored}; sifted={tested}")
    print("All stabilizer-chain prototype checks passed.")


if __name__ == "__main__":
    main()
