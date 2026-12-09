#!/usr/bin/env python3
"""Regression tests for quadratic Lagrangian-fiber recognition and transport."""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gi_research.quadratic_lagrangian import (
    _quotient_pair,
    recognize_quadratic_lagrangian_fiber,
)


PRIMITIVE = {2: 0b111, 3: 0b1011}


def rank(vectors, dimension):
    pivots = [0] * dimension
    result = 0
    for value in vectors:
        x = value
        while x:
            bit = x.bit_length() - 1
            if pivots[bit]:
                x ^= pivots[bit]
            else:
                pivots[bit] = x
                result += 1
                break
    return result


def apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def inverse(columns, dimension):
    rows = []
    for i in range(dimension):
        left = sum(((columns[j] >> i) & 1) << j
                   for j in range(dimension))
        rows.append(left | (1 << (dimension + i)))
    for col in range(dimension):
        pivot = next((r for r in range(col, dimension)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(dimension):
            if r != col and ((rows[r] >> col) & 1):
                rows[r] ^= rows[col]
    return tuple(
        sum(((rows[i] >> (dimension + j)) & 1) << i
            for i in range(dimension))
        for j in range(dimension)
    )


def poly_mul_mod(a, b, modulus):
    degree = modulus.bit_length() - 1
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & (1 << degree):
            a ^= modulus
    return result


def m_apply(x, modulus, degree):
    return poly_mul_mod(x, 2, modulus)


def sigma(x, modulus, s):
    a, z = x & 1, x >> 1
    return a | ((z ^ (m_apply(z, modulus, s) if a else 0)) << 1)


def random_gl(dimension, seed):
    columns = []
    x = seed
    while len(columns) < dimension:
        x = (1103515245 * x + 12345) & 0x7fffffff
        value = (x ^ (x >> 7) ^ (1 << (len(columns) % dimension))) & (
            (1 << dimension) - 1)
        if rank(columns + [value], dimension) > len(columns):
            columns.append(value)
    return tuple(columns)


def compose(left, right):
    return tuple(apply(left, value) for value in right)


def test_normal_form(t):
    s = t - 1
    modulus = PRIMITIVE[s]
    base = tuple(sigma(x, modulus, s) for x in range(1 << t))
    for seed in range(1, 8):
        pin = random_gl(t, seed * 17 + 3)
        pout = random_gl(t, seed * 29 + 5)
        pout_inverse = inverse(pout, t)
        table = tuple(
            apply(pout_inverse, base[apply(pin, x)])
            for x in range(1 << t)
        )
        normal = recognize_quadratic_lagrangian_fiber(table, t)
        assert normal is not None, (t, seed)
        p = normal["basis"]
        l = normal["output_linear"]
        p_inverse = normal["basis_inverse"]
        for x in range(1 << t):
            canonical = apply(p_inverse, x)
            assert table[x] == apply(l, apply(p, sigma(
                canonical, modulus, s)))
    print(f"t={t}: seven independent input/output basis changes recognized")


def test_pair_classification(t):
    s = t - 1
    modulus = PRIMITIVE[s]
    table = tuple(sigma(x, modulus, s) for x in range(1 << t))
    inverse_table = [0] * len(table)
    for x, y in enumerate(table):
        inverse_table[y] = x

    formula = set()
    for w in range(1 << s):
        for d_poly in range(1, 1 << s):
            c, b = _quotient_pair(w, d_poly, modulus, s)
            assert c is not None and b is not None
            assert all(apply(c, table[x]) == table[apply(b, x)]
                       for x in range(1 << t))
            formula.add((c, b))

    brute = set()
    if t > 3:
        print(f"t={t}: formula pairs={len(formula)}; exhaustive GL check skipped")
        return
    import itertools
    for columns in itertools.permutations(range(1, 1 << t), t):
        if rank(columns, t) != t:
            continue
        b = tuple(columns)
        transformed = tuple(
            table[apply(b, inverse_table[y])]
            for y in range(1 << t)
        )
        c = None
        images = tuple(transformed[1 << i] for i in range(t))
        if all(transformed[x] == apply(images, x)
               for x in range(1 << t)):
            c = images
        if c is not None:
            brute.add((c, b))
    assert formula == brute
    print(f"t={t}: all {len(formula)} quotient equivalence pairs classified")


if __name__ == "__main__":
    test_normal_form(3)
    test_normal_form(4)
    test_pair_classification(3)
    test_pair_classification(4)
