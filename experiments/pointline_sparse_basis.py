#!/usr/bin/env python3
"""Exhaustive small-instance checks for the 2-WL adaptive PointLine search.

This is a reference test for the linear-basis extension subroutine. It is not
the full graph-isomorphism implementation.
"""

from itertools import product
import random


def iter_bases(k):
    """Yield every ordered basis of F_2^k as integer bitmasks."""
    n = (1 << k) - 1

    def visit(columns, span):
        if len(columns) == k:
            yield tuple(columns)
            return
        for value in range(1, n + 1):
            if value not in span:
                new_span = span | {x ^ value for x in span}
                yield from visit(columns + [value], new_span)

    yield from visit([], {0})


def map_from_basis(columns, k):
    """Return the linear map table induced by an ordered basis image."""
    result = [0] * (1 << k)
    for mask in range(1 << k):
        value = 0
        for j, column in enumerate(columns):
            if (mask >> j) & 1:
                value ^= column
        result[mask] = value
    return result


def complement_graph(graph):
    n = len(graph) - 1
    return [
        set() if u == 0 else {v for v in range(1, n + 1) if v != u and v not in graph[u]}
        for u in range(n + 1)
    ]


def connected(graph):
    n = len(graph) - 1
    if n == 0:
        return True
    seen = {1}
    stack = [1]
    while stack:
        u = stack.pop()
        for v in graph[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def paired_basis(k, pairs):
    """Build the paired partial bases determined by prescribed vector images."""
    left = [0]
    right = [0]
    for source, target in pairs:
        try:
            i = left.index(source)
        except ValueError:
            i = None
        try:
            j = right.index(target)
        except ValueError:
            j = None
        if i is not None or j is not None:
            if i != j:
                return None
            continue
        old_left = left[:]
        old_right = right[:]
        left = old_left + [x ^ source for x in old_left]
        right = old_right + [x ^ target for x in old_right]
    return left, right


def tables_agree(left, right, unary_source, unary_target, binary_source, binary_target):
    for x in range(1, len(left)):
        if unary_source[left[x]] != unary_target[right[x]]:
            return False
    for x in range(1, len(left)):
        for y in range(x + 1, len(left)):
            if binary_source[left[x]][left[y]] != binary_target[right[x]][right[y]]:
                return False
    return True


def pair_refine_2wl(unary_source, unary_target, binary_source, binary_target):
    """Joint 2-WL refinement on ordered pairs of nonzero vectors."""
    n = len(unary_source) - 1

    def compress(sig_x, sig_y):
        keys = sorted(set(
            [sig_x[u][v] for u in range(1, n + 1) for v in range(1, n + 1)] +
            [sig_y[u][v] for u in range(1, n + 1) for v in range(1, n + 1)]
        ))
        ids = {key: i for i, key in enumerate(keys)}
        cx = [[None] * (n + 1) for _ in range(n + 1)]
        cy = [[None] * (n + 1) for _ in range(n + 1)]
        for u in range(1, n + 1):
            for v in range(1, n + 1):
                cx[u][v] = ids[sig_x[u][v]]
                cy[u][v] = ids[sig_y[u][v]]
        return cx, cy

    sig_x = [[None] * (n + 1) for _ in range(n + 1)]
    sig_y = [[None] * (n + 1) for _ in range(n + 1)]
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if u == v:
                sig_x[u][v] = (0, unary_source[u])
                sig_y[u][v] = (0, unary_target[u])
            else:
                sig_x[u][v] = (1, binary_source[u][v])
                sig_y[u][v] = (1, binary_target[u][v])
    cx, cy = compress(sig_x, sig_y)

    while True:
        sig_x = [[None] * (n + 1) for _ in range(n + 1)]
        sig_y = [[None] * (n + 1) for _ in range(n + 1)]
        for u in range(1, n + 1):
            for v in range(1, n + 1):
                mx = tuple(sorted((cx[u][w], cx[w][v]) for w in range(1, n + 1)))
                my = tuple(sorted((cy[u][w], cy[w][v]) for w in range(1, n + 1)))
                sig_x[u][v] = (cx[u][v], mx)
                sig_y[u][v] = (cy[u][v], my)
        nx, ny = compress(sig_x, sig_y)
        old_count = len({cx[u][v] for u in range(1, n + 1) for v in range(1, n + 1)} |
                        {cy[u][v] for u in range(1, n + 1) for v in range(1, n + 1)})
        new_count = len({nx[u][v] for u in range(1, n + 1) for v in range(1, n + 1)} |
                        {ny[u][v] for u in range(1, n + 1) for v in range(1, n + 1)})
        cx, cy = nx, ny
        if new_count == old_count:
            break

    ux = [None] + [cx[u][u] for u in range(1, n + 1)]
    uy = [None] + [cy[u][u] for u in range(1, n + 1)]
    return ux, uy, cx, cy


def sparse_constraint_search(k, unary_source, unary_target,
                              binary_source, binary_target, initial_pairs=()):
    """Enumerate all linear table isomorphisms using adaptive small constraints."""
    n = (1 << k) - 1
    maps = set()
    nodes = 0
    unsupported = False

    unary_x, unary_y, pair_x, pair_y = pair_refine_2wl(
        unary_source, unary_target, binary_source, binary_target
    )
    unary_source_buckets = {}
    unary_target_buckets = {}
    for q in range(1, n + 1):
        unary_source_buckets.setdefault(unary_x[q], []).append(q)
        unary_target_buckets.setdefault(unary_y[q], []).append(q)

    pair_source_buckets = [dict() for _ in range(n + 1)]
    pair_target_buckets = [dict() for _ in range(n + 1)]
    for q in range(1, n + 1):
        for r in range(1, n + 1):
            if q == r:
                continue
            pair_source_buckets[q].setdefault(pair_x[q][r], []).append(r)
            pair_target_buckets[q].setdefault(pair_y[q][r], []).append(r)

    initial = paired_basis(k, initial_pairs)
    if initial is None:
        return maps, nodes, True
    left, right = initial
    fixed_dimension = len(left).bit_length() - 1

    if not tables_agree(left, right, unary_source, unary_target,
                        binary_source, binary_target):
        return maps, nodes, True

    def extend(left_basis, right_basis, dimension):
        nonlocal nodes, unsupported
        if unsupported:
            return
        nodes += 1

        if dimension == k:
            image = [0] * (n + 1)
            for mask in range(1, n + 1):
                image[left_basis[mask]] = right_basis[mask]
            maps.add(tuple(image[1:]))
            return

        source_span = set(left_basis[1:])
        target_span = set(right_basis[1:])
        unary_outside_counts = {}
        for value in range(1, n + 1):
            if value not in source_span:
                color = unary_x[value]
                unary_outside_counts[color] = unary_outside_counts.get(color, 0) + 1
        pair_outside_counts = [dict() for _ in range(n + 1)]
        for q in source_span:
            for r in range(1, n + 1):
                if r not in source_span:
                    label = pair_x[q][r]
                    pair_outside_counts[q][label] = pair_outside_counts[q].get(label, 0) + 1
        best = None

        for d in range(1, n + 1):
            if d in source_span:
                continue
            color = unary_x[d]
            count = unary_outside_counts[color]
            if count <= 5 and (best is None or count < best[0]):
                best = (count, "unary", d, color)

        for q in sorted(source_span):
            q_index = left_basis.index(q)
            for r in range(1, n + 1):
                if r in source_span:
                    continue
                label = pair_x[q][r]
                count = pair_outside_counts[q][label]
                if count <= 5 and (best is None or count < best[0]):
                    best = (count, "pair", q, r, label, q_index)

        if best is None:
            unsupported = True
            return

        count = best[0]
        if best[1] == "unary":
            _, _, d, color = best
            candidates = [value for value in unary_target_buckets.get(color, []) if value not in target_span]
            if len(candidates) != count:
                return
            for target_image in candidates:
                if target_image in target_span:
                    continue
                new_left = left_basis + [value ^ d for value in left_basis]
                new_right = right_basis + [value ^ target_image for value in right_basis]
                if tables_agree(new_left, new_right, unary_source, unary_target,
                                binary_source, binary_target):
                    extend(new_left, new_right, dimension + 1)
                    if unsupported:
                        return
        else:
            _, _, q, r, label, q_index = best
            q_target = right_basis[q_index]
            candidates = [value for value in pair_target_buckets[q_target].get(label, []) if value not in target_span]
            if len(candidates) != count:
                return
            d = q ^ r
            for z in candidates:
                target_image = q_target ^ z
                if target_image in target_span:
                    continue
                if unary_x[d] != unary_y[target_image]:
                    continue
                new_left = left_basis + [value ^ d for value in left_basis]
                new_right = right_basis + [value ^ target_image for value in right_basis]
                if tables_agree(new_left, new_right, unary_source, unary_target,
                                binary_source, binary_target):
                    extend(new_left, new_right, dimension + 1)
                    if unsupported:
                        return

    if fixed_dimension == 0:
        first_source_basis_vector = 1
        color = unary_x[first_source_basis_vector]
        candidates = unary_target_buckets.get(color, [])
        if len(candidates) != len(unary_source_buckets[color]):
            return maps, nodes, True
        for target_image in candidates:
            start_left = [0, first_source_basis_vector]
            start_right = [0, target_image]
            if tables_agree(start_left, start_right, unary_source, unary_target,
                            binary_source, binary_target):
                extend(start_left, start_right, 1)
                if unsupported:
                    return set(), nodes, False
    else:
        extend(left, right, fixed_dimension)

    if unsupported:
        return set(), nodes, False
    return maps, nodes, True


def brute_force_linear_transports(k, unary_source, unary_target,
                                  binary_source, binary_target, initial_pairs=()):
    n = (1 << k) - 1
    result = set()
    for basis_images in iter_bases(k):
        image = map_from_basis(basis_images, k)
        if any(image[u] != v for u, v in initial_pairs):
            continue
        if any(unary_source[u] != unary_target[image[u]] for u in range(1, n + 1)):
            continue
        valid = True
        for u in range(1, n + 1):
            for v in range(u + 1, n + 1):
                if binary_source[u][v] != binary_target[image[u]][image[v]]:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            result.add(tuple(image[1:]))
    return result


def gf16_multiply(a, b):
    """Multiply in GF(16) modulo x^4 + x + 1."""
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return result


def symplectic_form(x, y, k):
    """Standard nondegenerate alternating form on F_2^k, k even."""
    value = 0
    for i in range(0, k, 2):
        value ^= ((x >> i) & 1) * ((y >> (i + 1)) & 1)
        value ^= ((x >> (i + 1)) & 1) * ((y >> i) & 1)
    return value


def gf2_rank(rows, k):
    work = list(rows)
    rank = 0
    for col in range(k):
        pivot = next((i for i in range(rank, len(work))
                      if (work[i] >> col) & 1), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(len(work)):
            if i != rank and ((work[i] >> col) & 1):
                work[i] ^= work[rank]
        rank += 1
    return rank


def form_value(rows, x, y, k):
    jy = 0
    for i in range(k):
        if (rows[i] & y).bit_count() & 1:
            jy |= 1 << i
    return (x & jy).bit_count() & 1


def recognize_nondegenerate_alternating_form(binary, k):
    """Return the Gram rows if the edge field is a nondegenerate alternating form."""
    n = len(binary) - 1
    if n != (1 << k) - 1 or k % 2:
        return None

    rows = []
    for i in range(k):
        row = 0
        for j in range(k):
            value = 0 if i == j else binary[1 << i][1 << j][0]
            row |= (value & 1) << j
        rows.append(row)

    for i in range(k):
        if (rows[i] >> i) & 1:
            return None
        for j in range(k):
            if ((rows[i] >> j) & 1) != ((rows[j] >> i) & 1):
                return None
    if gf2_rank(rows, k) != k:
        return None

    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            if binary[x][y][0] != form_value(rows, x, y, k):
                return None
    return rows


def symplectic_basis(rows, k):
    """Find columns p1,q1,... with B(pi,qi)=1 and all other pairings zero."""
    basis = [1 << i for i in range(k)]
    result = []
    while basis:
        pair = None
        for i in range(len(basis)):
            for j in range(i + 1, len(basis)):
                if form_value(rows, basis[i], basis[j], k):
                    pair = (i, j)
                    break
            if pair is not None:
                break
        if pair is None:
            return None
        i, j = pair
        p, q = basis[i], basis[j]
        result.extend([p, q])
        remaining = [v for h, v in enumerate(basis) if h not in (i, j)]
        basis = [
            v ^ (p if form_value(rows, v, q, k) else 0)
              ^ (q if form_value(rows, v, p, k) else 0)
            for v in remaining
        ]
    return result


def symplectic_isometry_columns(source_rows, target_rows, k):
    """Return columns of D with B_target(Dx,Dy)=B_source(x,y)."""
    source_basis = symplectic_basis(source_rows, k)
    target_basis = symplectic_basis(target_rows, k)
    if source_basis is None or target_basis is None:
        return None
    source_coordinates = map_from_basis(source_basis, k)
    source_inverse = [0] * (1 << k)
    for mask, vector in enumerate(source_coordinates):
        source_inverse[vector] = mask
    target_coordinates = map_from_basis(target_basis, k)
    return [target_coordinates[source_inverse[1 << j]] for j in range(k)]


def compose_maps(left, right):
    """Return left after right; both tables include the zero vector."""
    return tuple(left[right[x]] for x in range(len(right)))


def symplectic_transvection_columns(rows, direction, k):
    return [
        (1 << i) ^ (direction if form_value(rows, 1 << i, direction, k) else 0)
        for i in range(k)
    ]


def generated_symplectic_group(rows, k):
    n = (1 << k) - 1
    generators = [
        map_from_basis(symplectic_transvection_columns(rows, v, k), k)
        for v in range(1, n + 1)
    ]
    identity = tuple(range(n + 1))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in generators:
            candidate = compose_maps(generator, current)
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    return seen


def observed_symplectic_addresses(graph, k):
    """Build E=F_2^N/ker(A) from the graph adjacency matrix and address each vertex."""
    n = len(graph) - 1
    if n != (1 << k) - 1:
        return None

    columns = [0] * (n + 1)
    for v in range(1, n + 1):
        column = 0
        for u in graph[v]:
            column |= 1 << (u - 1)
        columns[v] = column

    basis_vertices = []
    basis_columns = []
    for v in range(1, n + 1):
        if gf2_rank(basis_columns + [columns[v]], n) > len(basis_columns):
            basis_vertices.append(v)
            basis_columns.append(columns[v])
            if len(basis_columns) == k:
                break
    if len(basis_columns) != k:
        return None

    column_to_coordinate = {}
    for mask in range(1 << k):
        value = 0
        for i in range(k):
            if (mask >> i) & 1:
                value ^= basis_columns[i]
        if value in column_to_coordinate:
            return None
        column_to_coordinate[value] = mask

    addresses = [0] * (n + 1)
    address_to_vertex = {}
    for v in range(1, n + 1):
        if columns[v] not in column_to_coordinate:
            return None
        address = column_to_coordinate[columns[v]]
        if address == 0 or address in address_to_vertex:
            return None
        addresses[v] = address
        address_to_vertex[address] = v
    if len(address_to_vertex) != n:
        return None

    form_rows = [0] * k
    for i, u in enumerate(basis_vertices):
        for j, v in enumerate(basis_vertices):
            if v in graph[u]:
                form_rows[i] |= 1 << j
    if gf2_rank(form_rows, k) != k:
        return None
    for i in range(k):
        if (form_rows[i] >> i) & 1:
            return None
        for j in range(k):
            if ((form_rows[i] >> j) & 1) != ((form_rows[j] >> i) & 1):
                return None

    for u in range(1, n + 1):
        for v in range(u + 1, n + 1):
            if form_value(form_rows, addresses[u], addresses[v], k) != int(v in graph[u]):
                return None
    return addresses, address_to_vertex, form_rows


def observed_true_transvections(graph, k, unary_values=None, binary_values=None):
    """Find symplectic transvections preserving the full PointLine table."""
    data = observed_symplectic_addresses(graph, k)
    if data is None:
        return None
    addresses, address_to_vertex, rows = data
    n = len(graph) - 1
    directions = []
    permutations = {}
    for direction in range(1, n + 1):
        image = [0] * (n + 1)
        for q in range(1, n + 1):
            address = addresses[q]
            if form_value(rows, address, direction, k):
                address ^= direction
            image[q] = address_to_vertex[address]
        linear = True
        for x in range(1, n + 1):
            for y in range(x + 1, n + 1):
                if image[x ^ y] != (image[x] ^ image[y]):
                    linear = False
                    break
            if not linear:
                break
        if not linear:
            continue
        if unary_values is not None and any(
            unary_values[q] != unary_values[image[q]]
            for q in range(1, n + 1)
        ):
            continue
        if binary_values is not None and any(
            binary_values[q][r] != binary_values[image[q]][image[r]]
            for q in range(1, n + 1)
            for r in range(q + 1, n + 1)
        ):
            continue
        directions.append(direction)
        permutations[direction] = tuple(image)
    return directions, permutations, rows


def gf2_basis(vectors, k):
    basis = []
    for value in vectors:
        if gf2_rank(basis + [value], k) > len(basis):
            basis.append(value)
    return basis


def symplectic_basis_from_span(rows, spanning_vectors, k):
    basis = gf2_basis(spanning_vectors, k)
    if len(basis) % 2:
        return None
    work = list(basis)
    result = []
    while work:
        pair = None
        for i in range(len(work)):
            for j in range(i + 1, len(work)):
                if form_value(rows, work[i], work[j], k):
                    pair = (i, j)
                    break
            if pair is not None:
                break
        if pair is None:
            return None
        i, j = pair
        p, q = work[i], work[j]
        result.extend([p, q])
        remaining = [v for h, v in enumerate(work) if h not in (i, j)]
        work = [
            v ^ (p if form_value(rows, v, q, k) else 0)
              ^ (q if form_value(rows, v, p, k) else 0)
            for v in remaining
        ]
    return result


def certified_full_symplectic_components(directions, rows, k):
    """Return connected true-direction components equal to all nonzero vectors of S."""
    remaining = set(directions)
    components = []
    while remaining:
        seed = min(remaining)
        component = {seed}
        queue = [seed]
        remaining.remove(seed)
        for u in queue:
            neighbours = [
                v for v in list(remaining)
                if form_value(rows, u, v, k)
            ]
            for v in neighbours:
                remaining.remove(v)
                component.add(v)
                queue.append(v)
        basis = gf2_basis(component, k)
        dimension = len(basis)
        if len(component) != (1 << dimension) - 1:
            continue
        gram = [
            sum((form_value(rows, basis[i], basis[j], k) << j)
                for j in range(dimension))
            for i in range(dimension)
        ]
        if gf2_rank(gram, dimension) != dimension:
            continue
        symplectic_basis = symplectic_basis_from_span(rows, basis, k)
        if symplectic_basis is None:
            continue
        components.append({
            "directions": component,
            "basis": basis,
            "symplectic_basis": symplectic_basis,
            "dimension": dimension,
        })
    return components


def generated_permutation_group(generators, degree):
    identity = tuple(range(degree + 1))
    seen = {identity}
    queue = [identity]
    for current in queue:
        for generator in generators:
            candidate = compose_maps(generator, current)
            if candidate not in seen:
                seen.add(candidate)
                queue.append(candidate)
    return seen


def partial_component_basis_pairs(source_graph, target_graph, k,
                                   source_unary=None, target_unary=None,
                                   source_binary=None, target_binary=None):
    """Pin a single certified nondegenerate full transvection component."""
    source_data = observed_symplectic_addresses(source_graph, k)
    target_data = observed_symplectic_addresses(target_graph, k)
    if source_data is None or target_data is None:
        return None
    source_directions = observed_true_transvections(
        source_graph, k, source_unary, source_binary
    )
    target_directions = observed_true_transvections(
        target_graph, k, target_unary, target_binary
    )
    if source_directions is None or target_directions is None:
        return None
    source_components = certified_full_symplectic_components(
        source_directions[0], source_directions[2], k
    )
    target_components = certified_full_symplectic_components(
        target_directions[0], target_directions[2], k
    )
    if len(source_components) != 1 or len(target_components) != 1:
        return None
    source_component = source_components[0]
    target_component = target_components[0]
    if source_component["dimension"] != target_component["dimension"]:
        return None
    source_inverse = source_data[1]
    target_inverse = target_data[1]
    pairs = [
        (source_inverse[x], target_inverse[y])
        for x, y in zip(
            source_component["symplectic_basis"],
            target_component["symplectic_basis"],
        )
    ]
    generators = []
    for direction in sorted(source_component["directions"]):
        image = source_directions[1][direction]
        columns = [image[1 << i] for i in range(k)]
        generators.append(map_from_basis(columns, k))
    return {
        "pairs": pairs,
        "generators": generators,
        "source_component": source_component,
        "target_component": target_component,
        "source_directions": source_directions,
        "target_directions": target_directions,
    }


def observed_symplectic_isometry(graph_x, graph_y, k):
    source = observed_symplectic_addresses(graph_x, k)
    target = observed_symplectic_addresses(graph_y, k)
    if source is None or target is None:
        return None
    addresses_x, _, form_x = source
    addresses_y, inverse_y, form_y = target
    columns = symplectic_isometry_columns(form_x, form_y, k)
    if columns is None:
        return None
    hidden_map = map_from_basis(columns, k)
    n = len(graph_x) - 1
    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        point_map[q] = inverse_y[hidden_map[addresses_x[q]]]
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            if point_map[x ^ y] != (point_map[x] ^ point_map[y]):
                return None
    return tuple(point_map)


def symplectic_graph(k):
    n = (1 << k) - 1
    graph = [set() for _ in range(n + 1)]
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            if symplectic_form(x, y, k):
                graph[x].add(y)
                graph[y].add(x)
    return graph


def cycle_cube_over_gf16():
    n = 15
    powers = []
    value = 1
    for _ in range(n):
        powers.append(value)
        value = gf16_multiply(value, 2)
    assert value == 1 and len(set(powers)) == n

    graph = [set() for _ in range(n + 1)]
    for i in range(n):
        for offset in (1, 2, 3, n - 1, n - 2, n - 3):
            u = powers[i]
            v = powers[(i + offset) % n]
            graph[u].add(v)
            graph[v].add(u)
    return graph


def cycle_square_over_gf16():
    n = 15
    powers = []
    value = 1
    for _ in range(n):
        powers.append(value)
        value = gf16_multiply(value, 2)
    assert value == 1 and len(set(powers)) == n

    graph = [set() for _ in range(n + 1)]
    for i in range(n):
        for offset in (1, 2, n - 1, n - 2):
            u = powers[i]
            v = powers[(i + offset) % n]
            graph[u].add(v)
            graph[v].add(u)
    return graph


def relabel_graph(graph, permutation):
    n = len(graph) - 1
    result = [set() for _ in range(n + 1)]
    for u in range(1, n + 1):
        for v in graph[u]:
            result[permutation[u]].add(permutation[v])
    return result


def binary_table(graph, line_color=None, edge_field=None):
    n = len(graph) - 1
    table = [[None] * (n + 1) for _ in range(n + 1)]
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if u == v:
                continue
            edge = int(v in graph[u]) if edge_field is None else edge_field(u, v)
            color = 0 if line_color is None else line_color(u, v)
            table[u][v] = (edge, color)
    return table


def transform_binary_table(table, image):
    n = len(table) - 1
    result = [[None] * (n + 1) for _ in range(n + 1)]
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if u != v:
                result[image[u]][image[v]] = table[u][v]
    return result


def test_cycle_square_nonrigid():
    k = 4
    n = (1 << k) - 1
    source_graph = cycle_square_over_gf16()
    assert connected(source_graph)
    assert max(map(len, source_graph[1:])) == 4

    target_relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(source_graph, target_relabel)

    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = binary_table(source_graph)
    binary_target = transform_binary_table(binary_source, target_relabel)

    found, nodes, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert complete
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert found == expected
    assert len(found) == 15

    fixed_pairs = [(1, target_relabel[1])]
    found_fixed, _, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target,
        fixed_pairs
    )
    assert complete
    expected_fixed = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target,
        fixed_pairs
    )
    assert found_fixed == expected_fixed

    dense_source = complement_graph(source_graph)
    dense_target = complement_graph(target_graph)
    dense_binary_source = binary_table(dense_source)
    dense_binary_target = transform_binary_table(dense_binary_source, target_relabel)
    found_complement, _, complete = sparse_constraint_search(
        k, unary_source, unary_target, dense_binary_source, dense_binary_target
    )
    assert complete
    assert found_complement == expected
    return len(found), nodes


def test_nonuniform_line_color_relation():
    k = 4
    n = (1 << k) - 1
    source_graph = cycle_square_over_gf16()
    target_relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(source_graph, target_relabel)

    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    line_color = lambda u, v: int(v in source_graph[u])
    binary_source = binary_table(source_graph, line_color, edge_field=lambda u, v: 0)
    binary_target = transform_binary_table(binary_source, target_relabel)

    # The sparse relation is the line-color=1 graph, not the constant adjacency field.
    found, _, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert complete
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert found == expected
    assert len(found) == 15
    return len(found)


def test_rigid_linear_transport():
    k = 4
    n = (1 << k) - 1
    source_graph = cycle_square_over_gf16()
    permutation = list(range(n + 1))
    values = list(range(1, n + 1))
    random.Random(11).shuffle(values)
    for old, new in zip(range(1, n + 1), values):
        permutation[old] = new
    source_graph = relabel_graph(source_graph, permutation)

    target_relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(source_graph, target_relabel)
    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = binary_table(source_graph)
    binary_target = transform_binary_table(binary_source, target_relabel)

    found, _, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert complete
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert found == expected
    assert len(found) == 1
    return len(found)


def test_cycle_cube_rescued_by_2wl():
    k = 4
    n = (1 << k) - 1
    source_graph = cycle_cube_over_gf16()
    assert connected(source_graph)
    assert max(map(len, source_graph[1:])) == 6
    target_relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(source_graph, target_relabel)

    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = binary_table(source_graph)
    binary_target = transform_binary_table(binary_source, target_relabel)

    raw_counts = [sum(1 for r in range(1, n + 1)
                      if r != q and binary_source[q][r][0] == 1)
                  for q in range(1, n + 1)]
    assert min(raw_counts) == 6

    ux, uy, px, py = pair_refine_2wl(
        unary_source, unary_target, binary_source, binary_target
    )
    bucket_sizes = []
    for q in range(1, n + 1):
        labels = {px[q][r] for r in range(1, n + 1) if r != q}
        for label in labels:
            bucket_sizes.append(sum(
                1 for r in range(1, n + 1)
                if r != q and px[q][r] == label
            ))
    assert max(bucket_sizes) <= 5
    assert sorted(set(bucket_sizes)) == [2]

    found, nodes, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert complete
    assert found == expected
    assert len(found) == 15
    return len(found), nodes, max(raw_counts), max(bucket_sizes)



def test_observed_symplectic_transvections():
    k = 4
    n = (1 << k) - 1
    aligned = observed_true_transvections(symplectic_graph(k), k)
    assert aligned is not None
    directions, permutations, _ = aligned
    assert len(directions) == n
    assert len(permutations) == n

    permutation = [0, 8, 9, 1, 14, 2, 7, 6, 10, 12, 4, 3, 13, 11, 15, 5]
    conjugate = relabel_graph(symplectic_graph(k), permutation)
    hidden = observed_true_transvections(conjugate, k)
    assert hidden is not None
    assert hidden[0] == []
    return len(directions), len(hidden[0])


def test_observed_symplectic_transport():
    k = 4
    n = (1 << k) - 1
    source = symplectic_graph(k)
    relabel = map_from_basis((3, 5, 9, 8), k)
    target = relabel_graph(source, relabel)
    point_map = observed_symplectic_isometry(source, target, k)
    assert point_map is not None
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            assert point_map[x ^ y] == (point_map[x] ^ point_map[y])
            assert (y in source[x]) == (point_map[y] in target[point_map[x]])
    expected = brute_force_linear_transports(
        k, [None] + [0] * n, [None] + [0] * n,
        binary_table(source), transform_binary_table(binary_table(source), relabel)
    )
    assert tuple(point_map[1:]) in expected
    return len(expected)


def lagrangian_parabolic_extension(linear_map, t):
    """Extend A on U by A^{-T} on U* in the standard symplectic space."""
    size = 1 << t
    k = 2 * t
    result = [0] * (1 << k)
    for mask in range(1 << k):
        u = mask & (size - 1)
        xi = mask >> t
        target_u = linear_map[u]
        target_xi = None
        for candidate in range(size):
            if all(
                ((candidate & linear_map[v]).bit_count() & 1)
                == ((xi & v).bit_count() & 1)
                for v in range(size)
            ):
                target_xi = candidate
                break
        assert target_xi is not None
        result[mask] = target_u | (target_xi << t)
    return result


def test_lagrangian_conjugate_partial_maps():
    k = 4
    t = 2
    n = (1 << k) - 1
    permutation = [0, 1, 2, 3, 15, 14, 12, 5, 11, 13, 6, 7, 9, 8, 4, 10]
    inverse = [0] * (n + 1)
    for q in range(1, n + 1):
        inverse[permutation[q]] = q

    graph = relabel_graph(symplectic_graph(k), permutation)
    unary = [None] + [0] * n
    binary = binary_table(graph)
    linear_automorphisms = brute_force_linear_transports(
        k, unary, unary, binary, binary
    )
    assert len(linear_automorphisms) == 1
    assert tuple(range(1, n + 1)) in linear_automorphisms

    true_transvections = observed_true_transvections(graph, k)
    assert true_transvections is not None and true_transvections[0] == []

    partial_maps = []
    U = {1, 2, 3}
    for basis in iter_bases(t):
        A = map_from_basis(basis, t)
        extension = lagrangian_parabolic_extension(A, t)
        phi = [0] * (n + 1)
        for q in range(1, n + 1):
            phi[q] = permutation[extension[inverse[q]]]

        for q in range(1, n + 1):
            assert phi[q] in range(1, n + 1)
        for q in U:
            assert phi[q] == A[q]
        for x in range(1, n + 1):
            for y in range(x + 1, n + 1):
                assert (y in graph[x]) == (phi[y] in graph[phi[x]])
        partial_maps.append(tuple(phi[1:]))

    assert len(set(partial_maps)) == 6
    linear_partial = [
        f for f in partial_maps
        if all(
            f[(x ^ y) - 1] == (f[x - 1] ^ f[y - 1])
            for x in range(1, n + 1)
            for y in range(x + 1, n + 1)
        )
    ]
    assert len(linear_partial) == 1
    return len(linear_automorphisms), len(partial_maps), len(true_transvections[0])


def test_partial_symplectic_component_reduction():
    k = 6
    n = (1 << k) - 1
    sigma = list(range(1 << 4))
    sigma[1], sigma[2] = sigma[2], sigma[1]
    hidden = [0] * (n + 1)
    for q in range(1, n + 1):
        s_part = q & 0b11
        w_part = q >> 2
        hidden[q] = s_part | (sigma[w_part] << 2)

    graph = [set() for _ in range(n + 1)]
    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            if symplectic_form(hidden[q], hidden[r], k):
                graph[q].add(r)
                graph[r].add(q)

    unary = [None] + [0] * n
    binary = binary_table(graph)
    data = partial_component_basis_pairs(
        graph, graph, k, unary, unary, binary, binary
    )
    assert data is not None
    paired = paired_basis(k, data["pairs"])
    assert paired is not None
    left_basis, right_basis = paired
    fixed_dimension = len(data["pairs"])
    assert fixed_dimension == 2
    assert len(left_basis) == (1 << fixed_dimension) and len(right_basis) == (1 << fixed_dimension)
    assert all(
        left_basis[1 << i] == q and right_basis[1 << i] == r
        for i, (q, r) in enumerate(data["pairs"])
    )
    assert len(data["source_component"]["directions"]) == 3
    assert data["source_component"]["dimension"] == 2
    assert data["source_component"]["symplectic_basis"] is not None
    assert len(data["generators"]) == 3
    component_group = generated_permutation_group(data["generators"], n)
    assert len(component_group) == 6

    for generator in data["generators"]:
        for q in range(1, n + 1):
            assert unary[q] == unary[generator[q]]
        for q in range(1, n + 1):
            for r in range(q + 1, n + 1):
                assert binary[q][r] == binary[generator[q]][generator[r]]
                assert generator[q ^ r] == (generator[q] ^ generator[r])

    linear_columns = (1, 2, 5, 10, 20, 40)
    relabel = map_from_basis(linear_columns, k)
    target = relabel_graph(graph, relabel)
    target_binary = transform_binary_table(binary, relabel)
    target_unary = [None] + [0] * n
    target_data = partial_component_basis_pairs(
        graph, target, k, unary, target_unary, binary, target_binary
    )
    assert target_data is not None
    assert target_data["source_component"]["dimension"] == 2
    assert target_data["target_component"]["dimension"] == 2

    normalized = None
    for g in component_group:
        candidate = compose_maps(relabel, g)
        if all(candidate[q] == r for q, r in target_data["pairs"]):
            normalized = candidate
            break
    assert normalized is not None
    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            assert (r in graph[q]) == (normalized[r] in target[normalized[q]])
            assert normalized[q ^ r] == (normalized[q] ^ normalized[r])
    assert len(data["pairs"]) == 2
    return len(data["source_component"]["directions"]), len(component_group), k - fixed_dimension


def symplectic_pair_orbit_type(a, b, rows, k):
    """Orbit of an ordered vector pair under the full symplectic group."""
    if a == 0:
        return 0 if b == 0 else 1
    if b == 0:
        return 2
    if a == b:
        return 3
    return 5 if form_value(rows, a, b, k) else 4


def span_vectors(basis):
    values = [0]
    for vector in basis:
        values += [value ^ vector for value in values]
    return sorted(values)


def project_to_symplectic_component(value, basis, rows, k):
    """Orthogonal projection using a paired symplectic basis e_1,f_1,... ."""
    result = 0
    for i in range(0, len(basis), 2):
        e, f = basis[i], basis[i + 1]
        if form_value(rows, value, f, k):
            result ^= e
        if form_value(rows, value, e, k):
            result ^= f
    return result


def build_component_auxiliary_structure(graph, k, unary, binary, allow_empty_components=False):
    """Build the orbit-record colored graph for all complete nondegenerate components."""
    n = len(graph) - 1
    address_data = observed_symplectic_addresses(graph, k)
    if address_data is None:
        return None
    addresses, inverse_address, rows = address_data
    true_data = observed_true_transvections(graph, k, unary, binary)
    if true_data is None:
        return None
    directions, direction_permutations, _ = true_data
    components = certified_full_symplectic_components(directions, rows, k)
    if not components and not allow_empty_components:
        return None

    component_bases = [item["symplectic_basis"] for item in components]
    component_dimensions = [item["dimension"] for item in components]
    for i in range(len(component_bases)):
        for j in range(i + 1, len(component_bases)):
            if any(
                form_value(rows, x, y, k)
                for x in component_bases[i]
                for y in component_bases[j]
            ):
                return None

    selected_basis = [v for basis in component_bases for v in basis]
    orthogonal_vectors = [
        value for value in range(1 << k)
        if all(form_value(rows, value, basis_vector, k) == 0
               for basis_vector in selected_basis)
    ]
    residual_basis = gf2_basis(orthogonal_vectors, k)
    residual_vectors = span_vectors(residual_basis)
    residual_set = set(residual_vectors)

    projections = {}
    residual_projection = {}
    for q in range(n + 1):
        address = 0 if q == 0 else addresses[q]
        component_values = tuple(
            project_to_symplectic_component(address, basis, rows, k)
            for basis in component_bases
        )
        residual = address
        for value in component_values:
            residual ^= value
        if residual not in residual_set:
            return None
        projections[q] = component_values
        residual_projection[q] = residual

    unary_records = {}
    for q in range(n + 1):
        support = tuple(int(value != 0) for value in projections[q])
        key = (residual_projection[q], support)
        value = ("POINT_ZERO",) if q == 0 else unary[q]
        if key in unary_records and unary_records[key][0] != value:
            return None
        old_count = unary_records.get(key, (value, 0))[1]
        unary_records[key] = (value, old_count + 1)

    pair_records = {}
    for q in range(n + 1):
        for r in range(n + 1):
            pair_type = tuple(
                symplectic_pair_orbit_type(
                    projections[q][i], projections[r][i], rows, k
                )
                for i in range(len(components))
            )
            key = (residual_projection[q], residual_projection[r], pair_type)
            value = ("PAIR_SENTINEL",) if q == 0 or r == 0 or q == r else binary[q][r]
            if key in pair_records and pair_records[key][0] != value:
                return None
            old_count = pair_records.get(key, (value, 0))[1]
            pair_records[key] = (value, old_count + 1)

    nodes = {}
    edges = set()

    def add_edge(left, right, color):
        if left == right:
            raise AssertionError("auxiliary incidence graph must be loop-free")
        edges.add((frozenset((left, right)), color))

    for i, dimension in enumerate(component_dimensions):
        nodes[("COMPONENT", i)] = ("COMPONENT", dimension)

    for value in residual_vectors:
        nodes[("RESIDUAL", value)] = ("RESIDUAL", int(value == 0))

    for key, (value, multiplicity) in unary_records.items():
        residual, support = key
        record = ("UNARY_RECORD", key)
        nodes[record] = ("UNARY_RECORD", repr(value), multiplicity)
        add_edge(record, ("RESIDUAL", residual), ("UNARY_AT",))
        for i, bit in enumerate(support):
            add_edge(record, ("COMPONENT", i), ("UNARY_SUPPORT", bit))

    for key, (value, multiplicity) in pair_records.items():
        left_residual, right_residual, pair_type = key
        record = ("PAIR_RECORD", key)
        nodes[record] = ("PAIR_RECORD", repr(value), multiplicity)
        if left_residual == right_residual:
            add_edge(record, ("RESIDUAL", left_residual), ("PAIR_RESIDUAL_BOTH",))
        else:
            add_edge(record, ("RESIDUAL", left_residual), ("PAIR_RESIDUAL_LEFT",))
            add_edge(record, ("RESIDUAL", right_residual), ("PAIR_RESIDUAL_RIGHT",))
        for i, pair_code in enumerate(pair_type):
            add_edge(record, ("COMPONENT", i), ("PAIR_TYPE", pair_code))

    for i, left in enumerate(residual_vectors):
        for right in residual_vectors[i + 1:]:
            if form_value(rows, left, right, k):
                add_edge(("RESIDUAL", left), ("RESIDUAL", right), ("RESIDUAL_FORM",))

    return {
        "k": k,
        "n": n,
        "rows": rows,
        "addresses": addresses,
        "inverse_address": inverse_address,
        "components": components,
        "component_bases": component_bases,
        "component_dimensions": component_dimensions,
        "projections": projections,
        "residual_basis": residual_basis,
        "residual_vectors": residual_vectors,
        "residual_projection": residual_projection,
        "unary_records": unary_records,
        "pair_records": pair_records,
        "nodes": nodes,
        "edges": edges,
        "true_directions": directions,
        "true_direction_permutations": direction_permutations,
    }


def build_faithful_component_auxiliary_structure(graph, k, unary, binary, pins=None):
    """Encode the full PointLine addition/table structure with explicit component vectors."""
    profile = build_component_auxiliary_structure(
        graph, k, unary, binary, allow_empty_components=True
    )
    if profile is None:
        return None

    n = len(graph) - 1
    rows = profile["rows"]
    components = profile["components"]
    component_bases = profile["component_bases"]
    component_vectors = [
        span_vectors(gf2_basis(basis, k))
        for basis in component_bases
    ]
    residual_vectors = profile["residual_vectors"]
    pins = {} if pins is None else dict(pins)
    if any(
        not isinstance(vertex, int) or vertex < 0 or vertex > n
        or not isinstance(label, int) or label < 0
        for vertex, label in pins.items()
    ):
        raise ValueError("pin keys and labels must be nonnegative integer masks")
    if len(set(pins.values())) != len(pins):
        raise ValueError("each pin label must identify exactly one address")
    nodes = {}
    edges = set()

    def add_edge(left, right, color):
        if left == right:
            raise AssertionError("faithful auxiliary graph must be loop-free")
        edges.add((frozenset((left, right)), color))

    for i, component in enumerate(components):
        dimension = component["dimension"]
        marker = ("COMPONENT", i)
        nodes[marker] = ("COMPONENT", dimension)
        for value in component_vectors[i]:
            vector_node = ("COMPONENT_VECTOR", i, value)
            nodes[vector_node] = ("COMPONENT_VECTOR", int(value == 0))
            add_edge(marker, vector_node, ("IN_COMPONENT",))
        values = component_vectors[i]
        for index, left in enumerate(values):
            for right in values[index + 1:]:
                if form_value(rows, left, right, k):
                    add_edge(
                        ("COMPONENT_VECTOR", i, left),
                        ("COMPONENT_VECTOR", i, right),
                        ("COMPONENT_FORM",),
                    )

    for value in residual_vectors:
        node = ("RESIDUAL_VECTOR", value)
        nodes[node] = ("RESIDUAL_VECTOR", int(value == 0))
    for index, left in enumerate(residual_vectors):
        for right in residual_vectors[index + 1:]:
            if form_value(rows, left, right, k):
                add_edge(
                    ("RESIDUAL_VECTOR", left),
                    ("RESIDUAL_VECTOR", right),
                    ("RESIDUAL_FORM",),
                )

    for q in range(n + 1):
        address = ("ADDRESS", q)
        value = ("POINT_ZERO",) if q == 0 else unary[q]
        pin_color = ("PIN", pins[q]) if q in pins else ("UNPINNED",)
        nodes[address] = (
            "ADDRESS", repr(value), int(q == 0), pin_color
        )
        add_edge(
            address,
            ("RESIDUAL_VECTOR", profile["residual_projection"][q]),
            ("ADDRESS_RESIDUAL",),
        )
        for i in range(len(components)):
            slot = ("ADDRESS_SLOT", q, i)
            nodes[slot] = ("ADDRESS_SLOT",)
            add_edge(slot, address, ("SLOT_ADDRESS",))
            add_edge(slot, ("COMPONENT", i), ("SLOT_COMPONENT",))
            add_edge(
                slot,
                ("COMPONENT_VECTOR", i, profile["projections"][q][i]),
                ("SLOT_VALUE",),
            )

    for q in range(n + 1):
        for r in range(n + 1):
            record = ("PAIR_RECORD", q, r)
            value = (
                ("PAIR_SENTINEL",)
                if q == 0 or r == 0 or q == r
                else binary[q][r]
            )
            nodes[record] = ("PAIR_RECORD", repr(value))
            add_edge(record, ("ADDRESS", q), ("PAIR_LEFT",))
            add_edge(record, ("ADDRESS", r), ("PAIR_RIGHT",))

            total = q ^ r
            addition = ("ADDITION_RECORD", q, r)
            nodes[addition] = ("ADDITION_RECORD",)
            add_edge(addition, ("ADDRESS", q), ("ADD_LEFT",))
            add_edge(addition, ("ADDRESS", r), ("ADD_RIGHT",))
            add_edge(addition, ("ADDRESS", total), ("ADD_SUM",))

    return {
        "k": k,
        "n": n,
        "components": components,
        "component_dimensions": profile["component_dimensions"],
        "addresses": profile["addresses"],
        "inverse_address": profile["inverse_address"],
        "pins": pins,
        "component_vectors": component_vectors,
        "residual_vectors": residual_vectors,
        "nodes": nodes,
        "edges": edges,
        "profile": profile,
    }


def build_pointline_relation_auxiliary_structure(unary, binary, pins=None):
    """Exact incidence encoding of PointLine unary, binary, and vector addition."""
    n = len(unary) - 1
    if n < 1 or (n + 1) & n:
        return None
    if len(binary) != n + 1 or any(len(row) != n + 1 for row in binary):
        return None

    pins = {} if pins is None else dict(pins)
    if any(
        not isinstance(vertex, int) or vertex < 0 or vertex > n
        or not isinstance(label, int) or label < 0
        for vertex, label in pins.items()
    ):
        raise ValueError("pin keys and labels must be nonnegative integer masks")
    if len(set(pins.values())) != len(pins):
        raise ValueError("each pin label must identify exactly one address")

    nodes = {}
    edges = set()

    def add_edge(left, right, color):
        if left == right:
            raise AssertionError("PointLine relation graph must be loop-free")
        edges.add((frozenset((left, right)), color))

    for q in range(n + 1):
        pin_color = ("PIN", pins[q]) if q in pins else ("UNPINNED",)
        value = ("ZERO_ADDRESS",) if q == 0 else unary[q]
        nodes[("ADDRESS", q)] = (
            "ADDRESS", repr(value), int(q == 0), pin_color
        )

    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            if binary[q][r] != binary[r][q]:
                return None
            add_edge(
                ("ADDRESS", q),
                ("ADDRESS", r),
                ("BINARY", repr(binary[q][r])),
            )

            total = q ^ r
            addition = ("ADDITION_RECORD", q, r)
            nodes[addition] = ("ADDITION_RECORD",)
            add_edge(addition, ("ADDRESS", q), ("ADD_ENDPOINT",))
            add_edge(addition, ("ADDRESS", r), ("ADD_ENDPOINT",))
            add_edge(addition, ("ADDRESS", total), ("ADD_SUM",))

    return {
        "n": n,
        "k": (n + 1).bit_length() - 1,
        "pins": pins,
        "nodes": nodes,
        "edges": edges,
    }


def colored_auxiliary_isomorphism(source, target, all_mappings=False, limit=10000):
    """Exact individualization-refinement isomorphism for small colored multigraphs."""
    def unpack(aux):
        keys = sorted(aux["nodes"], key=repr)
        index = {key: i for i, key in enumerate(keys)}
        labels = [aux["nodes"][key] for key in keys]
        adjacency = [[] for _ in keys]
        for endpoints, edge_color in aux["edges"]:
            left, right = sorted(endpoints, key=repr)
            u, v = index[left], index[right]
            adjacency[u].append((v, edge_color))
            adjacency[v].append((u, edge_color))
        return keys, labels, adjacency

    keys_x, labels_x, adj_x = unpack(source)
    keys_y, labels_y, adj_y = unpack(target)
    if len(keys_x) != len(keys_y) or len(source["edges"]) != len(target["edges"]):
        return None

    def compress(sig_x, sig_y):
        palette = sorted(set(sig_x + sig_y), key=repr)
        color_id = {signature: i for i, signature in enumerate(palette)}
        return (
            [color_id[signature] for signature in sig_x],
            [color_id[signature] for signature in sig_y],
        )

    initial_x, initial_y = compress(labels_x, labels_y)
    truncated = False

    def refine(colors_x, colors_y):
        while True:
            signatures_x = [
                (colors_x[u], tuple(sorted(
                    ((edge_color, colors_x[v]) for v, edge_color in adj_x[u]),
                    key=repr,
                )))
                for u in range(len(keys_x))
            ]
            signatures_y = [
                (colors_y[u], tuple(sorted(
                    ((edge_color, colors_y[v]) for v, edge_color in adj_y[u]),
                    key=repr,
                )))
                for u in range(len(keys_y))
            ]
            next_x, next_y = compress(signatures_x, signatures_y)
            counts_x = {}
            counts_y = {}
            for color in next_x:
                counts_x[color] = counts_x.get(color, 0) + 1
            for color in next_y:
                counts_y[color] = counts_y.get(color, 0) + 1
            if counts_x != counts_y:
                return None
            old_count = len(set(colors_x + colors_y))
            new_count = len(set(next_x + next_y))
            colors_x, colors_y = next_x, next_y
            if new_count == old_count:
                return colors_x, colors_y

    def verify(mapping):
        if any(labels_x[u] != labels_y[mapping[u]] for u in range(len(keys_x))):
            return False
        mapped_edges = {
            (frozenset((keys_y[mapping[u]], keys_y[mapping[v]])), edge_color)
            for u in range(len(keys_x))
            for v, edge_color in adj_x[u]
            if u < v
        }
        return mapped_edges == target["edges"]

    def search(colors_x, colors_y):
        nonlocal truncated
        refined = refine(colors_x, colors_y)
        if refined is None:
            return []
        colors_x, colors_y = refined
        classes_x = {}
        classes_y = {}
        for u, color in enumerate(colors_x):
            classes_x.setdefault(color, []).append(u)
        for u, color in enumerate(colors_y):
            classes_y.setdefault(color, []).append(u)
        if set(classes_x) != set(classes_y):
            return []
        if any(len(classes_x[c]) != len(classes_y[c]) for c in classes_x):
            return []

        ambiguous = [c for c in classes_x if len(classes_x[c]) > 1]
        if not ambiguous:
            target_by_color = {colors_y[u]: u for u in range(len(keys_y))}
            mapping = [target_by_color[colors_x[u]] for u in range(len(keys_x))]
            return [mapping] if verify(mapping) else []

        color = min(
            ambiguous,
            key=lambda c: (
                len(classes_x[c]),
                -max(len(adj_x[u]) for u in classes_x[c]),
            ),
        )
        source_vertex = max(classes_x[color], key=lambda u: len(adj_x[u]))
        next_color = max(colors_x + colors_y) + 1
        solutions = []
        for target_vertex in classes_y[color]:
            individualized_x = list(colors_x)
            individualized_y = list(colors_y)
            individualized_x[source_vertex] = next_color
            individualized_y[target_vertex] = next_color
            branch_solutions = search(individualized_x, individualized_y)
            if branch_solutions:
                if not all_mappings:
                    return branch_solutions[:1]
                solutions.extend(branch_solutions)
                if len(solutions) >= limit:
                    truncated = True
                    return solutions[:limit]
        return solutions

    mappings = search(initial_x, initial_y)
    if not mappings:
        return None
    node_maps = [
        {
            keys_x[u]: keys_y[mapping[u]]
            for u in range(len(keys_x))
        }
        for mapping in mappings
    ]
    if all_mappings:
        return {"node_maps": node_maps, "complete": not truncated}
    return {"node_map": node_maps[0], "branching_witness": mappings[0]}



def check_component_auxiliary_transport(source, target, point_map):
    """Check the induced isomorphism of compressed auxiliary structures."""
    n = source["n"]
    if target["n"] != n or len(point_map) != n + 1:
        return None
    if point_map[0] != 0 or set(point_map[1:]) != set(range(1, n + 1)):
        return None

    source_components = source["components"]
    target_components = target["components"]
    d = len(source_components)
    if len(target_components) != d:
        return None

    component_permutation = []
    for i in range(d):
        candidates = []
        if source["component_dimensions"][i] < 2:
            return None
        for j in range(d):
            if source["component_dimensions"][i] != target["component_dimensions"][j]:
                continue
            preserves_gram = True
            for q in range(n + 1):
                for r in range(n + 1):
                    left = source["projections"][q][i]
                    right = source["projections"][r][i]
                    target_left = target["projections"][point_map[q]][j]
                    target_right = target["projections"][point_map[r]][j]
                    if form_value(source["rows"], left, right, source["k"]) != form_value(
                        target["rows"], target_left, target_right, target["k"]
                    ):
                        preserves_gram = False
                        break
                if not preserves_gram:
                    break
            if preserves_gram:
                candidates.append(j)
        if len(candidates) != 1:
            return None
        component_permutation.append(candidates[0])
    if len(set(component_permutation)) != d:
        return None

    residual_map = {}
    for q in range(n + 1):
        left = source["residual_projection"][q]
        right = target["residual_projection"][point_map[q]]
        if left in residual_map and residual_map[left] != right:
            return None
        residual_map[left] = right
    if set(residual_map) != set(source["residual_vectors"]):
        return None
    if set(residual_map.values()) != set(target["residual_vectors"]):
        return None
    for left in source["residual_vectors"]:
        for right in source["residual_vectors"]:
            if form_value(source["rows"], left, right, source["k"]) != form_value(
                target["rows"], residual_map[left], residual_map[right], target["k"]
            ):
                return None

    node_map = {}
    for i, j in enumerate(component_permutation):
        node_map[("COMPONENT", i)] = ("COMPONENT", j)
    for value, image in residual_map.items():
        node_map[("RESIDUAL", value)] = ("RESIDUAL", image)

    for key, record_value in source["unary_records"].items():
        residual, support = key
        target_support = [0] * d
        for i, bit in enumerate(support):
            target_support[component_permutation[i]] = bit
        target_key = (residual_map[residual], tuple(target_support))
        if target["unary_records"].get(target_key) != record_value:
            return None
        node_map[("UNARY_RECORD", key)] = ("UNARY_RECORD", target_key)

    for key, record_value in source["pair_records"].items():
        left_residual, right_residual, pair_type = key
        target_type = [0] * d
        for i, code in enumerate(pair_type):
            target_type[component_permutation[i]] = code
        target_key = (
            residual_map[left_residual],
            residual_map[right_residual],
            tuple(target_type),
        )
        if target["pair_records"].get(target_key) != record_value:
            return None
        node_map[("PAIR_RECORD", key)] = ("PAIR_RECORD", target_key)

    if set(node_map) != set(source["nodes"]):
        return None
    if set(node_map.values()) != set(target["nodes"]):
        return None
    for node, image in node_map.items():
        if source["nodes"][node] != target["nodes"][image]:
            return None

    mapped_edges = {
        (frozenset(node_map[node] for node in edge_nodes), color)
        for edge_nodes, color in source["edges"]
    }
    if mapped_edges != target["edges"]:
        return None

    return {
        "component_permutation": component_permutation,
        "residual_map": residual_map,
        "auxiliary_node_map": node_map,
    }


def test_pair_orbit_profile_loses_triple_dependence():
    k = 6
    rows = [0] * k
    for i in range(0, k, 2):
        rows[i] |= 1 << (i + 1)
        rows[i + 1] |= 1 << i

    independent = (1, 4, 16)
    dependent = (1, 4, 5)
    independent_types = tuple(
        symplectic_pair_orbit_type(
            independent[i], independent[j], rows, k
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    dependent_types = tuple(
        symplectic_pair_orbit_type(
            dependent[i], dependent[j], rows, k
        )
        for i, j in ((0, 1), (0, 2), (1, 2))
    )
    assert independent_types == dependent_types == (4, 4, 4)
    assert gf2_rank(independent, k) == 3
    assert gf2_rank(dependent, k) == 2
    return independent_types, 3, 2


def test_faithful_component_auxiliary_transport():
    k = 4
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n

    def component_pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2),
        )

    source_binary = binary_table(graph, line_color=component_pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(component_pairings(u, v))),
    )
    source_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, source_binary
    )
    target_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, target_binary
    )
    assert source_aux is not None and target_aux is not None
    assert source_aux["component_dimensions"] == [2, 2]

    def swap_planes(q):
        return ((q & 3) << 2) | ((q >> 2) & 3)

    source_to_target = [0] + [
        swap_planes(q) for q in range(1, n + 1)
    ]
    for q in range(1, n + 1):
        for r in range(1, n + 1):
            assert source_binary[q][r] == target_binary[
                source_to_target[q]
            ][source_to_target[r]]

    cross = colored_auxiliary_isomorphism(
        source_aux, target_aux, all_mappings=True, limit=1000
    )
    assert cross is not None and cross["complete"]
    assert len(cross["node_maps"]) == 36

    source_aut = colored_auxiliary_isomorphism(
        source_aux, source_aux, all_mappings=True, limit=1000
    )
    assert source_aut is not None and source_aut["complete"]
    assert len(source_aut["node_maps"]) == 36

    for node_map in cross["node_maps"]:
        point_map = [
            node_map[("ADDRESS", q)][1]
            for q in range(n + 1)
        ]
        assert point_map[0] == 0
        assert set(point_map[1:]) == set(range(1, n + 1))
        for q in range(1, n + 1):
            for r in range(1, n + 1):
                assert point_map[q ^ r] == (point_map[q] ^ point_map[r])
                assert source_binary[q][r] == target_binary[
                    point_map[q]
                ][point_map[r]]

    symmetric_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(sorted(component_pairings(u, v))),
    )
    symmetric_aux = build_faithful_component_auxiliary_structure(
        graph, k, unary, symmetric_binary
    )
    symmetric_aut = colored_auxiliary_isomorphism(
        symmetric_aux, symmetric_aux, all_mappings=True, limit=1000
    )
    assert symmetric_aut is not None and symmetric_aut["complete"]
    assert len(symmetric_aut["node_maps"]) == 72
    return (
        len(source_aux["nodes"]),
        len(source_aux["edges"]),
        len(cross["node_maps"]),
        len(source_aut["node_maps"]),
        len(symmetric_aut["node_maps"]),
    )


def test_anonymous_heterogeneous_component_dimensions():
    k = 6
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n

    def component_pairings(u, v):
        return (
            symplectic_form(u & 3, v & 3, 2),
            symplectic_form((u >> 2) & 15, (v >> 2) & 15, 4),
        )

    binary = binary_table(graph, line_color=component_pairings)
    auxiliary = build_component_auxiliary_structure(graph, k, unary, binary)
    assert auxiliary is not None
    assert sorted(auxiliary["component_dimensions"]) == [2, 4]
    assert len(auxiliary["true_directions"]) == 3 + 15

    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        a, b, c = q & 3, (q >> 2) & 3, (q >> 4) & 3
        point_map[q] = a | (c << 2) | (b << 4)

    for q in range(1, n + 1):
        assert unary[q] == unary[point_map[q]]
        for r in range(q + 1, n + 1):
            assert binary[q][r] == binary[point_map[q]][point_map[r]]
            assert point_map[q ^ r] == (point_map[q] ^ point_map[r])

    normalized = check_component_auxiliary_transport(
        auxiliary, auxiliary, point_map
    )
    assert normalized is not None
    assert normalized["component_permutation"] == [0, 1]
    assert normalized["residual_map"] == {0: 0}

    exact = colored_auxiliary_isomorphism(
        auxiliary, auxiliary, all_mappings=True
    )
    assert exact is not None and exact["complete"]
    assert len(exact["node_maps"]) == 1
    return (
        tuple(sorted(auxiliary["component_dimensions"])),
        len(auxiliary["true_directions"]),
        len(auxiliary["pair_records"]),
        len(auxiliary["nodes"]),
        len(auxiliary["edges"]),
    )


def test_anonymous_components_with_residual_space():
    k = 6
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary_source = [None] + [q >> 4 for q in range(1, n + 1)]

    def residual_isometry(w):
        return ((w & 1) << 1) | ((w & 2) >> 1)

    unary_target = [None] + [
        residual_isometry(q >> 4) for q in range(1, n + 1)
    ]

    def component_pairings(u, v):
        first = symplectic_form(u & 3, v & 3, 2)
        second = symplectic_form((u >> 2) & 3, (v >> 2) & 3, 2)
        return first, second

    source_binary = binary_table(graph, line_color=component_pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(component_pairings(u, v))),
    )
    source_aux = build_component_auxiliary_structure(
        graph, k, unary_source, source_binary
    )
    target_aux = build_component_auxiliary_structure(
        graph, k, unary_target, target_binary
    )
    assert source_aux is not None and target_aux is not None
    assert source_aux["component_dimensions"] == [2, 2]
    assert len(source_aux["residual_vectors"]) == 4

    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        a, b, w = q & 3, (q >> 2) & 3, q >> 4
        point_map[q] = b | (a << 2) | (residual_isometry(w) << 4)

    for q in range(1, n + 1):
        assert unary_source[q] == unary_target[point_map[q]]
        for r in range(q + 1, n + 1):
            assert source_binary[q][r] == target_binary[point_map[q]][point_map[r]]

    known = check_component_auxiliary_transport(
        source_aux, target_aux, point_map
    )
    assert known is not None
    assert known["component_permutation"] == [1, 0]
    assert known["residual_map"] == {
        0: 0, 16: 32, 32: 16, 48: 48
    }

    exact = colored_auxiliary_isomorphism(
        source_aux, target_aux, all_mappings=True
    )
    assert exact is not None and exact["complete"]
    assert len(exact["node_maps"]) == 1
    node_map = exact["node_maps"][0]
    assert [node_map[("COMPONENT", i)][1] for i in range(2)] == [1, 0]
    assert all(
        node_map[("RESIDUAL", w)] == ("RESIDUAL", known["residual_map"][w])
        for w in source_aux["residual_vectors"]
    )

    source_aut = colored_auxiliary_isomorphism(
        source_aux, source_aux, all_mappings=True
    )
    assert source_aut is not None and source_aut["complete"]
    assert len(source_aut["node_maps"]) == 1
    return (
        len(source_aux["components"]),
        len(source_aux["residual_vectors"]),
        len(source_aux["pair_records"]),
        len(source_aux["nodes"]),
        len(source_aux["edges"]),
        len(exact["node_maps"]),
    )



def test_multiple_anonymous_component_transport():

    k = 6
    n = (1 << k) - 1
    graph = symplectic_graph(k)
    unary = [None] + [0] * n

    def block_pairings(u, v):
        return tuple(
            symplectic_form((u >> (2 * i)) & 3, (v >> (2 * i)) & 3, 2)
            for i in range(3)
        )

    source_binary = binary_table(graph, line_color=block_pairings)
    target_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(reversed(block_pairings(u, v))),
    )

    source_aux = build_component_auxiliary_structure(graph, k, unary, source_binary)
    target_aux = build_component_auxiliary_structure(graph, k, unary, target_binary)
    assert source_aux is not None and target_aux is not None
    assert len(source_aux["components"]) == 3
    assert source_aux["component_dimensions"] == [2, 2, 2]
    assert len(source_aux["true_directions"]) == 9

    point_map = [0] * (n + 1)
    for q in range(1, n + 1):
        a, b, c = q & 3, (q >> 2) & 3, (q >> 4) & 3
        point_map[q] = c | (b << 2) | (a << 4)

    for q in range(1, n + 1):
        for r in range(q + 1, n + 1):
            assert source_binary[q][r] == target_binary[point_map[q]][point_map[r]]

    transported = check_component_auxiliary_transport(source_aux, target_aux, point_map)
    assert transported is not None
    exact_transports = colored_auxiliary_isomorphism(
        source_aux, target_aux, all_mappings=True
    )
    assert exact_transports is not None and exact_transports["complete"]
    assert len(exact_transports["node_maps"]) == 1
    exact_transport = exact_transports["node_maps"][0]
    exact_component_permutation = [
        exact_transport[("COMPONENT", i)][1]
        for i in range(3)
    ]
    assert exact_component_permutation == transported["component_permutation"]
    permutation = transported["component_permutation"]
    assert sorted(permutation) == [0, 1, 2]
    assert sum(permutation[i] == i for i in range(3)) == 1
    assert all(permutation[permutation[i]] == i for i in range(3))

    identity_map = list(range(n + 1))
    assert check_component_auxiliary_transport(source_aux, target_aux, identity_map) is None
    auxiliary_aut = colored_auxiliary_isomorphism(
        source_aux, source_aux, all_mappings=True
    )
    assert auxiliary_aut is not None and auxiliary_aut["complete"]
    assert len(auxiliary_aut["node_maps"]) == 1

    asymmetric_binary = binary_table(
        graph,
        line_color=lambda u, v: block_pairings(u, v)[0],
    )
    asymmetric_aux = build_component_auxiliary_structure(graph, k, unary, asymmetric_binary)
    assert asymmetric_aux is not None
    assert colored_auxiliary_isomorphism(asymmetric_aux, target_aux) is None
    assert check_component_auxiliary_transport(asymmetric_aux, asymmetric_aux, identity_map) is not None
    assert check_component_auxiliary_transport(asymmetric_aux, asymmetric_aux, point_map) is None

    symmetric_binary = binary_table(
        graph,
        line_color=lambda u, v: tuple(sorted(block_pairings(u, v))),
    )
    symmetric_aux = build_component_auxiliary_structure(
        graph, k, unary, symmetric_binary
    )
    assert symmetric_aux is not None
    symmetric_aut = colored_auxiliary_isomorphism(
        symmetric_aux, symmetric_aux, all_mappings=True
    )
    assert symmetric_aut is not None and symmetric_aut["complete"]
    assert len(symmetric_aut["node_maps"]) == 6
    symmetric_component_permutations = {
        tuple(
            symmetric_aut_map[("COMPONENT", i)][1]
            for i in range(3)
        )
        for symmetric_aut_map in symmetric_aut["node_maps"]
    }
    assert len(symmetric_component_permutations) == 6

    generators = []
    for component in source_aux["components"]:
        for direction in component["directions"]:
            image = source_aux["true_direction_permutations"][direction]
            columns = [image[1 << i] for i in range(k)]
            generators.append(map_from_basis(columns, k))
    product_group = generated_permutation_group(generators, n)
    assert len(product_group) == 6 ** 3

    def block_permutation_map(permutation):
        image = [0] * (n + 1)
        for q in range(1, n + 1):
            blocks = [(q >> (2 * i)) & 3 for i in range(3)]
            target = 0
            for i, block in enumerate(blocks):
                target |= block << (2 * permutation[i])
            image[q] = target
        return tuple(image)

    quotient_generators = [
        block_permutation_map((1, 0, 2)),
        block_permutation_map((0, 2, 1)),
    ]
    for generator in quotient_generators:
        for q in range(1, n + 1):
            assert unary[q] == unary[generator[q]]
            for r in range(q + 1, n + 1):
                assert symmetric_binary[q][r] == symmetric_binary[generator[q]][generator[r]]
                assert generator[q ^ r] == (generator[q] ^ generator[r])
    full_generators = generators + [list(g) for g in quotient_generators]
    full_group = generated_permutation_group(full_generators, n)
    assert len(full_group) == 6 ** 3 * 6

    return (
        len(source_aux["components"]),
        len(source_aux["pair_records"]),
        len(source_aux["nodes"]),
        len(source_aux["edges"]),
        len(product_group),
        permutation,
        len(exact_transports["node_maps"]),
        len(auxiliary_aut["node_maps"]),
        len(symmetric_aut["node_maps"]),
        len(full_group),
    )


def test_symplectic_form_terminal():
    k = 4
    n = (1 << k) - 1
    source_graph = symplectic_graph(k)
    target_relabel = map_from_basis((3, 5, 9, 8), k)
    target_graph = relabel_graph(source_graph, target_relabel)

    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = binary_table(source_graph)
    binary_target = transform_binary_table(binary_source, target_relabel)

    source_form = recognize_nondegenerate_alternating_form(binary_source, k)
    target_form = recognize_nondegenerate_alternating_form(binary_target, k)
    assert source_form is not None and target_form is not None

    columns = symplectic_isometry_columns(source_form, target_form, k)
    assert columns is not None
    isometry = map_from_basis(columns, k)
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            assert binary_source[x][y][0] == binary_target[isometry[x]][isometry[y]][0]

    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    source_group = generated_symplectic_group(source_form, k)
    transported = {
        compose_maps(isometry, g)[1:]
        for g in source_group
    }
    assert transported == expected
    assert len(source_group) == 720
    return len(expected), len(source_group)


def test_symplectic_form_terminal_rejects_random_conjugate():
    k = 4
    permutation = [0, 8, 9, 1, 14, 2, 7, 6, 10, 12, 4, 3, 13, 11, 15, 5]
    graph = relabel_graph(symplectic_graph(k), permutation)
    table = binary_table(graph)
    assert recognize_nondegenerate_alternating_form(table, k) is None
    return True


def test_symplectic_pointline_lift():
    k = 4
    n = (1 << k) - 1
    private_graph = symplectic_graph(k)

    triples = set()
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            triples.add(tuple(sorted((x, y, x ^ y))))
    lines = sorted(triples)
    m = len(lines)
    assert m == n * (n - 1) // 6

    root = 0
    point0 = 1 + m
    private0 = point0 + n
    total = private0 + n
    adjacency = [set() for _ in range(total)]

    def add_edge(u, v):
        adjacency[u].add(v)
        adjacency[v].add(u)

    for index, triple in enumerate(lines, start=1):
        add_edge(root, index)
        for x in triple:
            add_edge(index, point0 + x - 1)
    for x in range(1, n + 1):
        add_edge(point0 + x - 1, private0 + x - 1)
        for y in private_graph[x]:
            if x < y:
                add_edge(private0 + x - 1, private0 + y - 1)

    assert total == 66
    assert sorted(set(map(len, adjacency))) == [4, 8, 9, 35]

    distance = {root: 0}
    queue = [root]
    for u in queue:
        for v in adjacency[u]:
            if v not in distance:
                distance[v] = distance[u] + 1
                queue.append(v)
    assert len(distance) == total
    assert [sum(value == layer for value in distance.values()) for layer in range(4)] == [1, m, n, n]
    for x in range(1, n + 1):
        point = point0 + x - 1
        outside = [v for v in adjacency[point] if distance[v] != 1]
        assert outside == [private0 + x - 1]
    line_index = {triple: index for index, triple in enumerate(lines, start=1)}
    private_table = binary_table(private_graph)
    private_form = recognize_nondegenerate_alternating_form(private_table, k)
    assert private_form is not None
    for direction in range(1, n + 1):
        columns = symplectic_transvection_columns(private_form, direction, k)
        point_map = map_from_basis(columns, k)
        physical_map = [None] * total
        physical_map[root] = root
        for index, triple in enumerate(lines, start=1):
            image_triple = tuple(sorted(point_map[x] for x in triple))
            physical_map[index] = line_index[image_triple]
        for x in range(1, n + 1):
            physical_map[point0 + x - 1] = point0 + point_map[x] - 1
            physical_map[private0 + x - 1] = private0 + point_map[x] - 1
        for u in range(total):
            assert {physical_map[v] for v in adjacency[u]} == adjacency[physical_map[u]]
    return total, m


def test_symplectic_2wl_obstruction():
    k = 4
    n = (1 << k) - 1
    permutation = [0, 8, 9, 1, 14, 2, 7, 6, 10, 12, 4, 3, 13, 11, 15, 5]
    base = symplectic_graph(k)
    graph = relabel_graph(base, permutation)
    assert max(map(len, graph[1:])) == 8
    assert min(map(len, graph[1:])) == 8

    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = binary_table(graph)
    binary_target = binary_source

    ux, uy, px, py = pair_refine_2wl(
        unary_source, unary_target, binary_source, binary_target
    )
    bucket_sizes = []
    for q in range(1, n + 1):
        labels = {px[q][r] for r in range(1, n + 1) if r != q}
        for label in labels:
            bucket_sizes.append(sum(
                1 for r in range(1, n + 1)
                if r != q and px[q][r] == label
            ))
    assert sorted(set(bucket_sizes)) == [6, 8]

    found, nodes, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert not complete
    assert not found

    # Exhaustive GL(4,2) check: this random conjugate has only the identity
    # among its linear automorphisms.
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert len(expected) == 1
    identity = tuple(range(1, n + 1))
    assert identity in expected
    return len(expected), max(bucket_sizes), nodes


def test_disconnected_unique_pair_labels():
    k = 3
    n = (1 << k) - 1
    target_relabel = map_from_basis((3, 5, 4), k)
    unary_source = [None] + [0] * n
    unary_target = [None] + [0] * n
    binary_source = [[None] * (n + 1) for _ in range(n + 1)]
    binary_target = [[None] * (n + 1) for _ in range(n + 1)]

    for u in range(1, n + 1):
        for v in range(u + 1, n + 1):
            label = (u, v)
            binary_source[u][v] = label
            binary_source[v][u] = label
            a, b = sorted((target_relabel[u], target_relabel[v]))
            binary_target[a][b] = label
            binary_target[b][a] = label

    found, nodes, complete = sparse_constraint_search(
        k, unary_source, unary_target, binary_source, binary_target
    )
    expected = brute_force_linear_transports(
        k, unary_source, unary_target, binary_source, binary_target
    )
    assert complete
    assert found == expected
    assert len(found) == 1
    return len(found), nodes


if __name__ == "__main__":
    count, nodes = test_cycle_square_nonrigid()
    line_color_count = test_nonuniform_line_color_relation()
    rigid_count = test_rigid_linear_transport()
    cube_count, cube_nodes, cube_degree, cube_bucket = test_cycle_cube_rescued_by_2wl()
    symplectic_count, symplectic_bucket, symplectic_nodes = test_symplectic_2wl_obstruction()
    true_transvection_count, conjugate_true_count = test_observed_symplectic_transvections()
    observed_transport_count = test_observed_symplectic_transport()
    lagrangian_linear_count, lagrangian_extensions, lagrangian_true_count = test_lagrangian_conjugate_partial_maps()
    coarse_triple_types, independent_rank, dependent_rank = test_pair_orbit_profile_loses_triple_dependence()
    faithful_nodes, faithful_edges, faithful_cross_count, faithful_aut_count, faithful_symmetric_aut_count = test_faithful_component_auxiliary_transport()
    heterogeneous_dimensions, heterogeneous_directions, heterogeneous_pair_records, heterogeneous_aux_nodes, heterogeneous_aux_edges = test_anonymous_heterogeneous_component_dimensions()
    residual_components, residual_vectors, residual_pair_records, residual_aux_nodes, residual_aux_edges, residual_iso_count = test_anonymous_components_with_residual_space()
    anonymous_components, anonymous_pair_records, anonymous_aux_nodes, anonymous_aux_edges, anonymous_group_order, anonymous_permutation, anonymous_iso_count, anonymous_aut_order, symmetric_quotient_order, full_group_order = test_multiple_anonymous_component_transport()
    partial_component_directions, partial_component_group, residual_dimension = test_partial_symplectic_component_reduction()
    symplectic_iso_count, symplectic_group_count = test_symplectic_form_terminal()
    random_form_rejected = test_symplectic_form_terminal_rejects_random_conjugate()
    pointline_vertices, pointline_lines = test_symplectic_pointline_lift()
    unique_count, unique_nodes = test_disconnected_unique_pair_labels()
    print(f"cycle-square: {count} linear transports, {nodes} search nodes")
    print(f"nonuniform line-color relation: {line_color_count} linear transports")
    print(f"rigid relabelled relation: {rigid_count} linear transport")
    print(f"cycle-cube (raw degree {cube_degree}, refined bucket max {cube_bucket}): {cube_count} linear transports, {cube_nodes} search nodes after 2-WL")
    print(f"symplectic obstruction: {symplectic_count} linear automorphism, 2-WL bucket max {symplectic_bucket}, fast-path nodes {symplectic_nodes}")
    print(f"observed true transvections: {true_transvection_count} aligned, {conjugate_true_count} after random conjugation")
    print(f"observed-address symplectic transport: verified in a {observed_transport_count}-map coset")
    print(f"Lagrangian-conjugate obstruction: {lagrangian_linear_count} linear automorphism, {lagrangian_extensions} symplectic extensions on U, {lagrangian_true_count} true transvections")
    print(f"coarse pair-orbit counterexample: pair types {coarse_triple_types}, linear ranks {independent_rank} vs {dependent_rank}")
    print(f"faithful component auxiliary graph: {faithful_nodes} nodes, {faithful_edges} edges, cross transports {faithful_cross_count}, source automorphisms {faithful_aut_count}, symmetric automorphisms {faithful_symmetric_aut_count}")
    print(f"anonymous heterogeneous components: dimensions {heterogeneous_dimensions}, {heterogeneous_directions} true directions, {heterogeneous_pair_records} pair records, {heterogeneous_aux_nodes} auxiliary nodes, {heterogeneous_aux_edges} edges")
    print(f"anonymous residual transport: {residual_components} components, {residual_vectors} residual vectors, {residual_pair_records} pair records, {residual_aux_nodes} auxiliary nodes, {residual_aux_edges} edges, exact auxiliary isomorphisms {residual_iso_count}")
    print(f"coarse anonymous profile: {anonymous_components} components, {anonymous_pair_records} pair records, {anonymous_aux_nodes} auxiliary nodes, {anonymous_aux_edges} edges, product Sp subgroup order {anonymous_group_order}, profile cross-isomorphisms {anonymous_iso_count}, asymmetric profile automorphisms {anonymous_aut_order}, symmetric profile automorphisms {symmetric_quotient_order}, generated subgroup order {full_group_order}, permutation {anonymous_permutation}")
    print(f"partial symplectic component: {partial_component_directions} true directions, group order {partial_component_group}, residual dimension {residual_dimension}")
    print(f"symplectic-form terminal: {symplectic_iso_count} transports, generated group order {symplectic_group_count}")
    print(f"randomly conjugated form rejected by coordinate-bilinear terminal: {random_form_rejected}")
    print(f"symplectic PointLine lift: {pointline_vertices} vertices, {pointline_lines} lines, transvection checks passed")
    print(f"disconnected unique pair labels: {unique_count} linear transport, {unique_nodes} search nodes")
    print("all exhaustive checks passed")
