"""Orbit chains and the small-quotient branch of inherited string transport."""

from collections import deque
from itertools import product

from permutation_group import (
    InducedAction, StabilizerChain, add_generator, compose, orbit_transversal,
)


class LargePrimitiveQuotient(Exception):
    """The alternating-action continuation is required for this request."""


def _orbits(degree, generators):
    pending = set(range(degree))
    blocks = []
    while pending:
        u = min(pending)
        orbit = sorted(orbit_transversal(degree, generators, u))
        pending.difference_update(orbit)
        blocks.append(tuple(orbit))
    return sorted(blocks, key=lambda block: (-len(block), block[0]))


def _root(parent, u):
    while u != parent[u]:
        parent[u] = parent[parent[u]]
        u = parent[u]
    return u


def _close_seed(parent, generators, image):
    parent = parent.copy()
    pair = (0, image)
    seen, queue = {pair}, deque([pair])
    while queue:
        u, v = queue.popleft()
        a, b = _root(parent, u), _root(parent, v)
        parent[max(a, b)] = min(a, b)
        for g in generators:
            edge = tuple(sorted((g[u], g[v])))
            if edge not in seen:
                seen.add(edge)
                queue.append(edge)
    return parent


def _maximal_blocks(degree, generators):
    parent = list(range(degree))
    while True:
        for v in range(1, degree):
            if _root(parent, v) == _root(parent, 0):
                continue
            candidate = _close_seed(parent, generators, v)
            if len({_root(candidate, u) for u in range(degree)}) > 1:
                parent = candidate
                break
        else:
            blocks = {}
            for u in range(degree):
                blocks.setdefault(_root(parent, u), []).append(u)
            return tuple(map(tuple, blocks.values()))


def _pull(values, permutation):
    return tuple(values[u] for u in permutation)


def _elements(chain):
    transversals = [tuple(mover for mover, _ in level.values()) for level in chain.transversals]
    for factors in product(*transversals):
        g = chain.identity
        for mover in factors:
            g = compose(g, mover)
        yield g


def small_quotient_transport(generators, source, target, exponent):
    """Return a complete coset, or raise if a primitive quotient exceeds b**exponent.

    The exponent bounds quotient enumeration. A large-quotient result is not a
    negative answer. Recursive calls retain their full image kernels.
    """
    source, target = tuple(source), tuple(target)
    generators = tuple(map(tuple, generators))
    if len(source) != len(target):
        return None
    if exponent < 1:
        raise ValueError("the quotient exponent must be positive")
    if any(tuple(sorted(g)) != tuple(range(len(source))) for g in generators):
        raise ValueError("expected permutations of the string positions")
    return _transport(generators, source, target, exponent)


def _transport(generators, source, target, exponent):
    degree = len(source)
    identity = tuple(range(degree))
    if all(_pull(source, g) == source for g in generators):
        return (identity, generators) if source == target else None

    pieces = _orbits(degree, generators)
    if len(pieces) > 1:
        representative, group = identity, generators
        for orbit in pieces:
            action = InducedAction.on_subset(degree, group, orbit)
            answer = _transport(action.image_generators, _pull(source, orbit),
                                _pull(target, compose(representative, orbit)), exponent)
            if answer is None:
                return None
            mover, stabilizer = answer
            representative = compose(representative, action.lift(mover))
            group = action.pullback(stabilizer)
        return representative, group

    blocks = _maximal_blocks(degree, generators)
    locations = [0] * degree
    for i, block in enumerate(blocks):
        for u in block:
            locations[u] = i
    images = [tuple(locations[g[block[0]]] for block in blocks) for g in generators]
    quotient = StabilizerChain(len(blocks), images)
    order = quotient.order
    if exponent < order.bit_length() and order > len(blocks) ** exponent:
        raise LargePrimitiveQuotient((len(blocks), order))

    action = InducedAction(degree, generators, len(blocks), images)
    kernel = action.pullback(())
    for p in _elements(quotient):
        lift = action.lift(p)
        answer = _transport(kernel, source, _pull(target, lift), exponent)
        if answer is not None:
            representative = compose(lift, answer[0])
            kernel_stabilizer = answer[1]
            break
    else:
        return None

    own = {}
    for generator in kernel_stabilizer:
        add_generator(own, generator)
    for p in _elements(quotient):
        if p == quotient.identity:
            continue
        lift = action.lift(p)
        answer = _transport(kernel, source, _pull(source, lift), exponent)
        if answer is not None:
            add_generator(own, compose(lift, answer[0]))
    return representative, tuple(g for g, _ in own.values())
