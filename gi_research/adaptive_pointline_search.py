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


def _joint_wl_refinement(source_unary, target_unary,
                         source_binary, target_binary,
                         rounds=2):
    """Compute shared 1-WL colors on the two edge-colored relation tables.

    The source and target color IDs are interned jointly, so equality of IDs
    is a necessary isomorphism invariant. If labels are not hashable, safely
    fall back to one coarse color class.
    """
    size = len(source_unary)
    if (len(target_unary) != size or len(source_binary) != size or
            len(target_binary) != size):
        return None

    def intern_pair(left, right):
        ids = {}
        left_ids = []
        right_ids = []
        try:
            for value in left:
                if value not in ids:
                    ids[value] = len(ids)
                left_ids.append(ids[value])
            for value in right:
                if value not in ids:
                    ids[value] = len(ids)
                right_ids.append(ids[value])
        except TypeError:
            return None
        return tuple(left_ids), tuple(right_ids), len(ids)

    source_colors, target_colors, class_count = intern_pair(
        source_unary[1:], target_unary[1:])
    if source_colors is None:
        return (tuple([0] * (size - 1)),
                tuple([0] * (size - 1)), 1, 0)

    source_edge_ids = [[0] * size for _ in range(size)]
    target_edge_ids = [[0] * size for _ in range(size)]
    flat_source = []
    flat_target = []
    for x in range(1, size):
        for y in range(1, size):
            if x == y:
                continue
            flat_source.append(source_binary[x][y])
            flat_target.append(target_binary[x][y])
    encoded = intern_pair(flat_source, flat_target)
    if encoded is None:
        return (tuple([0] * (size - 1)),
                tuple([0] * (size - 1)), 1, 0)
    source_flat, target_flat, _ = encoded
    cursor = 0
    for x in range(1, size):
        for y in range(1, size):
            if x == y:
                continue
            source_edge_ids[x][y] = source_flat[cursor]
            target_edge_ids[x][y] = target_flat[cursor]
            cursor += 1

    used_rounds = 0
    for _ in range(max(0, rounds)):
        source_signatures = []
        target_signatures = []
        for x in range(1, size):
            source_counts = defaultdict(int)
            target_counts = defaultdict(int)
            for y in range(1, size):
                if x != y:
                    source_counts[(source_edge_ids[x][y],
                                   source_colors[y - 1])] += 1
                    target_counts[(target_edge_ids[x][y],
                                   target_colors[y - 1])] += 1
            source_signatures.append((
                source_colors[x - 1],
                tuple(sorted(source_counts.items())),
            ))
            target_signatures.append((
                target_colors[x - 1],
                tuple(sorted(target_counts.items())),
            ))
        refined = intern_pair(source_signatures, target_signatures)
        if refined is None:
            break
        new_source, new_target, new_count = refined
        used_rounds += 1
        source_colors, target_colors = new_source, new_target
        if new_count == class_count:
            class_count = new_count
            break
        class_count = new_count

    return source_colors, target_colors, class_count, used_rounds


def _permutation_inverse(permutation):
    inverse = [0] * len(permutation)
    for x, y in enumerate(permutation):
        inverse[y] = x
    return tuple(inverse)


def _small_permutation_group_closure(generators, degree, cap):
    """Return the exact generated group if its order is at most cap."""
    identity = tuple(range(degree))
    steps = []
    for generator in generators:
        steps.append(generator)
        steps.append(_permutation_inverse(generator))
    closure = {identity}
    queue = [identity]
    for current in queue:
        for generator in steps:
            candidate = tuple(generator[current[x]] for x in range(degree))
            if candidate not in closure:
                closure.add(candidate)
                if len(closure) > cap:
                    return None
                queue.append(candidate)
    return closure


def _permutation_orbit(point, generators):
    orbit = {point}
    queue = [point]
    for current in queue:
        for generator in generators:
            image = generator[current]
            if image not in orbit:
                orbit.add(image)
                queue.append(image)
    return orbit


def _extension_signature(unary, binary, vector, span):
    return (unary[vector],) + tuple(
        binary[vector][span[mask]] for mask in range(1, len(span)))


def _select_rarest_signature_pivot(
        source_unary, target_unary,
        source_binary, target_binary,
        source_span, source_span_set,
        target_span, target_span_set,
        source_vertex_colors=None, target_vertex_colors=None):
    """Select an exact minimum-branching source pivot and its target bucket."""
    target_histogram = defaultdict(list)
    target_scans = 0
    for target_value in range(1, len(target_unary)):
        target_scans += 1
        if target_value in target_span_set:
            continue
        key = _extension_signature(
            target_unary, target_binary, target_value, target_span)
        target_histogram[key].append(target_value)

    best = None
    for source_value in range(1, len(source_unary)):
        if source_value in source_span_set:
            continue
        source_signature = _extension_signature(
            source_unary, source_binary, source_value, source_span)
        key = (len(target_histogram.get(source_signature, ())), source_value)
        if best is None or key < best[0]:
            best = (key, source_value, source_signature)
    if best is None:
        return None, None, (), target_scans
    _, source_value, source_signature = best
    candidates = target_histogram.get(source_signature, ())
    if source_vertex_colors is not None and target_vertex_colors is not None:
        source_color = source_vertex_colors[source_value - 1]
        candidates = tuple(
            value for value in candidates
            if target_vertex_colors[value - 1] == source_color)
    return (source_value, source_signature,
            tuple(candidates), target_scans)


def adaptive_exact_pointline_transport(
        source_unary, target_unary,
        source_binary, target_binary,
        dimension, source_basis=None, wl_rounds=2):
    """Return an exact transporter and complete source-group generators.

    Tables are indexed by all vectors in F_2^dimension, including zero.
    Binary tables are square and symmetric. Only nonzero unary entries and
    unordered distinct nonzero binary entries constrain the map.

    If source_basis is supplied, its order is respected. Otherwise the next
    source vector is selected adaptively: among all vectors outside the
    current source span, choose one with the fewest target vectors matching
    its unary and complete pair signature against the current span (ties are
    broken by vector value). The exact extension check then certifies each
    surviving candidate on the full new subspace.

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

    wl = _joint_wl_refinement(
        source_unary, target_unary,
        source_binary, target_binary, rounds=wl_rounds)
    if wl is None:
        source_vertex_colors = target_vertex_colors = None
        wl_class_count = wl_used_rounds = 0
    else:
        (source_vertex_colors, target_vertex_colors,
         wl_class_count, wl_used_rounds) = wl

    fixed_source_basis = source_basis is not None
    if fixed_source_basis:
        source_basis = tuple(source_basis)
        if (len(source_basis) != dimension or
                _rank(source_basis, dimension) != dimension or
                any(value <= 0 or value >= size for value in source_basis)):
            return None
    else:
        source_basis = ()

    nodes_by_depth = [0] * (dimension + 1)
    max_branching = [0] * dimension
    candidate_tests = 0
    target_scans = 0
    representative = None
    representative_inverse = None
    source_generators = []
    source_group_closure = {tuple(range(size))}
    source_group_closure_complete = True
    source_group_closure_cap = min(10000, max(1, 10_000_000 // size))
    target_automorphism_generators = []
    target_group_closure = {tuple(range(size))}
    target_group_closure_complete = True
    orbit_pruned_candidates = 0
    orbit_work = 0
    stabilizer_filter_work = 0
    pivot_choices_by_depth = [None] * dimension

    def visit(depth, source_columns, source_span, source_span_set,
              target_columns, target_span, target_span_set):
        nonlocal candidate_tests, target_scans, representative
        nonlocal representative_inverse, orbit_pruned_candidates, orbit_work
        nonlocal stabilizer_filter_work, source_group_closure
        nonlocal source_group_closure_complete
        nonlocal target_group_closure, target_group_closure_complete

        if depth == dimension:
            mapping = [0] * size
            source_coordinates = {
                value: mask for mask, value in enumerate(source_span)
            }
            if len(source_coordinates) != size:
                return 0
            for value in range(size):
                mapping[value] = target_span[source_coordinates[value]]

            # The complete table has been checked incrementally, but keep an
            # independent final certificate at the leaf.
            if not _tables_agree(
                    source_unary, target_unary,
                    source_binary, target_binary,
                    source_span, target_span):
                return 0

            current = tuple(mapping)
            if representative is None:
                representative = current
                inverse = [0] * size
                for x, y in enumerate(current):
                    inverse[y] = x
                representative_inverse = tuple(inverse)
            else:
                source_generator = tuple(
                    representative_inverse[current[x]]
                    for x in range(size)
                )
                target_generator = tuple(
                    current[representative_inverse[y]]
                    for y in range(size)
                )
                if source_group_closure_complete:
                    if source_generator not in source_group_closure:
                        trial_generators = source_generators + [source_generator]
                        trial_closure = _small_permutation_group_closure(
                            trial_generators, size, source_group_closure_cap)
                        source_generators.append(source_generator)
                        if trial_closure is None:
                            source_group_closure_complete = False
                            source_group_closure = set()
                        else:
                            source_group_closure = trial_closure
                        target_automorphism_generators.append(target_generator)
                        target_automorphism_generators.append(
                            _permutation_inverse(target_generator))
                        if source_group_closure_complete:
                            target_trial = _small_permutation_group_closure(
                                target_automorphism_generators, size,
                                source_group_closure_cap)
                            if target_trial is None:
                                target_group_closure_complete = False
                                target_group_closure = set()
                            else:
                                target_group_closure = target_trial
                        else:
                            target_group_closure_complete = False
                            target_group_closure = set()
                else:
                    source_generators.append(source_generator)
                    target_automorphism_generators.append(target_generator)
                    target_automorphism_generators.append(
                        _permutation_inverse(target_generator))
                    target_group_closure_complete = False
                    target_group_closure = set()
            return 1

        if fixed_source_basis:
            next_source = source_basis[depth]
        else:
            # Build a histogram of target signatures once. The signature
            # records unary data and all pair values against the current span.
            selected = _select_rarest_signature_pivot(
                source_unary, target_unary,
                source_binary, target_binary,
                source_span, source_span_set,
                target_span, target_span_set,
                source_vertex_colors, target_vertex_colors)
            if selected[0] is None:
                return 0
            next_source, selected_signature, target_candidates, scans = selected
            target_scans += scans
            if pivot_choices_by_depth[depth] is None:
                pivot_choices_by_depth[depth] = next_source

        source_new_columns = source_columns + (next_source,)
        source_new_span = _span_table(source_new_columns)

        if fixed_source_basis:
            selected_signature = _extension_signature(
                source_unary, source_binary, next_source, source_span)
            target_candidates = []
            for target_value in range(1, size):
                target_scans += 1
                if target_value in target_span_set:
                    continue
                target_signature = _extension_signature(
                    target_unary, target_binary,
                    target_value, target_span)
                colors_match = (
                    source_vertex_colors is None or
                    target_vertex_colors is None or
                    source_vertex_colors[next_source - 1] ==
                    target_vertex_colors[target_value - 1])
                if target_signature == selected_signature and colors_match:
                    target_candidates.append(target_value)
        # In adaptive mode target_candidates was returned directly by the
        # signature-histogram selector above.

        # Only use already certified target automorphisms that fix the
        # current target basis pointwise. Their orbits preserve every
        # extension test, so one branch per known orbit is sufficient.
        processed_branch_counts = {}
        explored_branches = 0
        total_leaf_maps = 0
        for target_value in target_candidates:
            if target_group_closure_complete:
                stabilizer_generators = [
                    generator for generator in target_group_closure
                    if all(generator[basis_vector] == basis_vector
                           for basis_vector in target_columns)
                ]
                stabilizer_filter_work += (
                    len(target_group_closure) *
                    max(1, len(target_columns)))
                orbit = {generator[target_value]
                         for generator in stabilizer_generators}
                orbit_work += len(stabilizer_generators)
            else:
                stabilizer_filter_work += (
                    len(target_automorphism_generators) *
                    max(1, len(target_columns)))
                stabilizer_generators = [
                    generator for generator in target_automorphism_generators
                    if all(generator[basis_vector] == basis_vector
                           for basis_vector in target_columns)
                ]
                orbit = _permutation_orbit(
                    target_value, stabilizer_generators)
                orbit_work += (len(stabilizer_generators) *
                               (len(target_columns) + len(orbit)))
            previous = [value for value in orbit
                        if value in processed_branch_counts]
            if previous:
                branch_count = processed_branch_counts[previous[0]]
                if any(processed_branch_counts[value] != branch_count
                       for value in previous[1:]):
                    raise AssertionError(
                        "automorphism-equivalent branches have unequal leaf counts")
                processed_branch_counts[target_value] = branch_count
                total_leaf_maps += branch_count
                orbit_pruned_candidates += 1
                continue

            candidate_tests += 1
            new_columns = target_columns + (target_value,)
            new_span = _span_table(new_columns)
            if not _tables_agree(
                    source_unary, target_unary,
                    source_binary, target_binary,
                    source_new_span, new_span):
                processed_branch_counts[target_value] = 0
                continue

            explored_branches += 1
            branch_count = visit(
                depth + 1,
                source_new_columns,
                source_new_span,
                set(source_new_span),
                target_columns + (target_value,),
                new_span,
                set(new_span),
            )
            processed_branch_counts[target_value] = branch_count
            total_leaf_maps += branch_count

        nodes_by_depth[depth + 1] += explored_branches
        if explored_branches > max_branching[depth]:
            max_branching[depth] = explored_branches
        return total_leaf_maps

    automorphism_order = visit(
        0, tuple(), (0,), {0}, tuple(), (0,), {0})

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
            "orbit_pruned_candidates": orbit_pruned_candidates,
            "orbit_work": orbit_work,
            "stabilizer_filter_work": stabilizer_filter_work,
            "discovered_target_automorphism_generators": len(target_automorphism_generators),
            "source_group_closure_complete": source_group_closure_complete,
            "target_group_closure_complete": target_group_closure_complete,
            "source_group_closure_size": (len(source_group_closure)
                                          if source_group_closure_complete else None),
            "source_pivots_by_depth": tuple(pivot_choices_by_depth),
            "pivot_strategy": "rarest-exact-signature+joint-1wl" if not fixed_source_basis else "fixed+joint-1wl",
            "wl_rounds": wl_used_rounds,
            "wl_color_classes": wl_class_count,
        },
    }
