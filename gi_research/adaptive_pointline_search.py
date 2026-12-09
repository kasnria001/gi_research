"""Exact adaptive linear-basis search for PointLine tables.

Unlike the legacy exhaustive fallback, this search checks the complete unary
and binary tables on each growing subspace before recursing. Every true
linear transporter survives every extension, while impossible partial maps
are pruned immediately.

The per-input branching profile is recorded at every depth. The worst case
remains 2^(O(k^2)), but structured inputs can have much smaller search trees.
"""

from collections import defaultdict


def _rank(vectors, dimension):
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


def _span_table(columns):
    values = [0]
    for column in columns:
        values += [value ^ column for value in values]
    return tuple(values)


def _tables_agree(source_unary, target_unary,
                  source_binary, target_binary,
                  source_span, target_span):
    if len(source_span) != len(target_span):
        return False
    count = len(source_span)
    for i in range(1, count):
        if source_unary[source_span[i]] != target_unary[target_span[i]]:
            return False
    for i in range(1, count):
        x = source_span[i]
        y = target_span[i]
        for j in range(i + 1, count):
            if source_binary[x][source_span[j]] != target_binary[y][target_span[j]]:
                return False
    return True


def adaptive_exact_pointline_transport(
        source_unary, target_unary,
        source_binary, target_binary,
        dimension, source_basis=None):
    """Return an exact transporter and complete source-group generators.

    Tables are indexed by all vectors in F_2^dimension, including zero.
    Binary tables are square and symmetric. Only nonzero unary entries and
    unordered distinct nonzero binary entries constrain the map.

    The deterministic source basis defaults to the standard bit basis.
    At depth j, every target basis extension is tested against the complete
    unary/binary tables on the new 2^(j+1)-vector subspace.

    Returns:
      {
        "isomorphic": bool,
        "vector_map": tuple or None,
        "automorphism_generators": tuple of vector permutations,
        "automorphism_order": int,
        "stats": {
          "nodes_by_depth": tuple,
          "max_branching_by_depth": tuple,
          "candidate_tests": int,
          "leaf_maps": int,
        }
      }
    """
    size = 1 << dimension
    if (dimension < 1 or len(source_unary) != size or
            len(target_unary) != size or len(source_binary) != size or
            len(target_binary) != size):
        return None
    if any(len(row) != size for row in source_binary):
        return None
    if any(len(row) != size for row in target_binary):
        return None

    if source_basis is None:
        source_basis = tuple(1 << i for i in range(dimension))
    else:
        source_basis = tuple(source_basis)
    if (len(source_basis) != dimension or
            _rank(source_basis, dimension) != dimension or
            any(value <= 0 or value >= size for value in source_basis)):
        return None

    nodes_by_depth = [0] * (dimension + 1)
    max_branching = [0] * dimension
    candidate_tests = 0
    target_scans = 0
    representative = None
    representative_inverse = None
    source_generators = []
    automorphism_order = 0

    def visit(depth, target_columns, target_span, target_span_set):
        nonlocal candidate_tests, target_scans, representative
        nonlocal representative_inverse, automorphism_order

        if depth == dimension:
            mapping = [0] * size
            source_values = _span_table(source_basis)
            source_coordinates = {
                value: mask for mask, value in enumerate(source_values)
            }
            if len(source_coordinates) != size:
                return
            for value in range(size):
                mapping[value] = target_span[source_coordinates[value]]

            # The complete table has been checked incrementally, but keep an
            # independent final certificate at the leaf.
            if not _tables_agree(
                    source_unary, target_unary,
                    source_binary, target_binary,
                    source_values, target_span):
                return

            automorphism_order += 1
            current = tuple(mapping)
            if representative is None:
                representative = current
                inverse = [0] * size
                for x, y in enumerate(current):
                    inverse[y] = x
                representative_inverse = tuple(inverse)
            else:
                source_generators.append(tuple(
                    representative_inverse[current[x]]
                    for x in range(size)
                ))
            return

        source_new_columns = source_basis[:depth + 1]
        source_new_span = _span_table(source_new_columns)
        source_old_span = _span_table(source_basis[:depth])
        next_source = source_basis[depth]
        # next_source is outside the current source span by the basis contract.
        if next_source in source_new_span[:1 << depth]:
            return

        candidates = []
        for target_value in range(1, size):
            target_scans += 1
            if target_value in target_span_set:
                continue
            if source_unary[next_source] != target_unary[target_value]:
                continue
            pair_signature_matches = True
            for mask in range(1, len(source_old_span)):
                if (source_binary[next_source][source_old_span[mask]] !=
                        target_binary[target_value][target_span[mask]]):
                    pair_signature_matches = False
                    break
            if not pair_signature_matches:
                continue
            candidate_tests += 1
            new_columns = target_columns + (target_value,)
            new_span = _span_table(new_columns)
            if _tables_agree(
                    source_unary, target_unary,
                    source_binary, target_binary,
                    source_new_span, new_span):
                candidates.append((target_value, new_span))

        nodes_by_depth[depth + 1] += len(candidates)
        if len(candidates) > max_branching[depth]:
            max_branching[depth] = len(candidates)

        for target_value, new_span in candidates:
            visit(
                depth + 1,
                target_columns + (target_value,),
                new_span,
                set(new_span),
            )

    visit(0, tuple(), (0,), {0})

    return {
        "isomorphic": representative is not None,
        "vector_map": representative,
        "automorphism_generators": tuple(source_generators),
        "automorphism_order": automorphism_order,
        "stats": {
            "nodes_by_depth": tuple(nodes_by_depth),
            "max_branching_by_depth": tuple(max_branching),
            "candidate_tests": candidate_tests,
            "target_scans": target_scans,
            "leaf_maps": automorphism_order,
        },
    }
