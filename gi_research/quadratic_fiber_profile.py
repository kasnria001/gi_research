"""Necessary quadratic-fiber profile test for PointLine quotient maps.

The Lagrangian-fiber terminal recognizes maps whose polar operators have a
rank-one hyperplane radical. This module exposes that invariant as a
standalone, exact precheck. It is not itself a transporter algorithm.
"""

from .quadratic_jacobian import _is_quadratic_table, _rank


def polar_rank_profile(table, dimension):
    """Return (ranks, rank<=1 set), or None for malformed/nonquadratic tables."""
    size = 1 << dimension
    if len(table) != size or any(
            not isinstance(value, int) or value < 0 or value >= size
            for value in table):
        return None
    if not _is_quadratic_table(table, dimension):
        return None

    ranks = []
    low_rank = []
    for x in range(size):
        columns = tuple(
            table[x ^ (1 << j)] ^ table[x] ^
            table[1 << j] ^ table[0]
            for j in range(dimension)
        )
        rank = _rank(columns, dimension)
        ranks.append(rank)
        if rank <= 1:
            low_rank.append(x)
    return tuple(ranks), tuple(low_rank)


def recognize_quadratic_lagrangian_fiber_profile(table, dimension):
    """Recognize the necessary rank-one-hyperplane profile.

    Returns the candidate hyperplane set when exactly 2^(t-1) inputs have
    polar rank at most one; otherwise returns None. Full normal-form
    recognition and transporter recovery are a separate stage.
    """
    profile = polar_rank_profile(table, dimension)
    if profile is None:
        return None
    ranks, low_rank = profile
    if len(low_rank) != (1 << (dimension - 1)):
        return None
    if 0 not in low_rank:
        return None
    return {
        "low_rank_set": low_rank,
        "rank_histogram": tuple(
            (r, ranks.count(r)) for r in sorted(set(ranks))
        ),
    }
