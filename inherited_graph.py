"""Rooted ball reduction from graph isomorphism to string transport.

The string procedure takes generators on the explicit string positions and two
strings. It returns a representative and a complete source stabilizer, or None.
"""

from permutation_group import add_generator, generators_compact, orbit_transversal


def _slots(adjacency, ball, width):
    inside = set(ball)
    slots = []
    for u in ball:
        outgoing = [v for v, edge in enumerate(adjacency[u]) if edge and v not in inside]
        slots.extend(outgoing)
        slots.extend([-1] * (width - len(outgoing)))
    return tuple(slots)


def _slot_labels(adjacency, colors, slots):
    names = [(0,) if u == -1 else (1, colors[u]) for u in slots]
    labels = []
    for i, u in enumerate(slots):
        for j, v in enumerate(slots):
            both_live = u != -1 and v != -1
            labels.append((names[i], names[j], both_live and u == v,
                           adjacency[u][v] if both_live else 0))
    return tuple(labels)


def _wreath_generators(old_generators, sites, width):
    size = sites * width
    for generator in old_generators:
        yield tuple(generator[i] * width + s for i in range(sites) for s in range(width))
    for i in range(sites):
        for a in range(i * width, (i + 1) * width - 1):
            swap = list(range(size))
            swap[a], swap[a + 1] = a + 1, a
            yield tuple(swap)


def _pair_action(slot_permutation):
    size = len(slot_permutation)
    return tuple(u * size + v for u in slot_permutation for v in slot_permutation)


def _recover_slots(pair_permutation, size):
    slot_map = []
    for i in range(size):
        a, b = divmod(pair_permutation[i * size + i], size)
        if a != b:
            raise ValueError("the string representative must preserve slot-pair diagonals")
        slot_map.append(a)
    return tuple(slot_map)


def _project(g, width, source_ends, target_ends, source_frontier, target_indices):
    slots = _recover_slots(g, len(source_ends))
    image = [slots[i] // width for i in range(0, len(slots), width)]
    image.extend(target_indices[target_ends[slots[i]]] for i in source_frontier)
    return tuple(image)


def rooted_transport(x, y, colors_x, colors_y, root_x, root_y, string_transport):
    """Compare rooted connected graphs, returning a map and source root stabilizer."""
    n = len(x)
    if (n != len(y) or colors_x[root_x] != colors_y[root_y]
            or sum(x[root_x]) != sum(y[root_y])):
        return None
    width = max(2, max(map(sum, x)), max(map(sum, y)))
    ball_x, ball_y = [root_x], [root_y]
    stabilizer = ()
    while len(ball_x) < n:
        ends_x = _slots(x, ball_x, width)
        ends_y = _slots(y, ball_y, width)
        new_x = sorted(set(ends_x) - {-1})
        new_y = sorted(set(ends_y) - {-1})
        if len(new_x) != len(new_y):
            return None
        if not new_x:
            raise ValueError("rooted ball transport requires connected graphs")

        labels_x = _slot_labels(x, colors_x, ends_x)
        labels_y = _slot_labels(y, colors_y, ends_y)
        allowed = tuple(_pair_action(g) for g in _wreath_generators(stabilizer, len(ball_x), width))
        answer = string_transport(allowed, labels_x, labels_y)
        if answer is None:
            return None
        representative, generators = answer

        first_slot = {}
        for i, vertex in enumerate(ends_x):
            first_slot.setdefault(vertex, i)
        frontier = tuple(first_slot[v] for v in new_x)
        expanded_x = ball_x + new_x
        expanded_y = ball_y + new_y
        indices_y = {v: i for i, v in enumerate(expanded_y)}
        transport = _project(representative, width, ends_x, ends_y, frontier, indices_y)
        ball_y = [expanded_y[j] for j in transport]

        indices_x = {v: i for i, v in enumerate(expanded_x)}
        stabilizer = generators_compact(_project(g, width, ends_x, ends_x, frontier, indices_x)
                                        for g in generators)
        ball_x = expanded_x

    original = {v: i for i, v in enumerate(ball_x)}
    mapping = tuple(ball_y[original[u]] for u in range(n))
    physical = tuple(tuple(ball_x[g[original[u]]] for u in range(n)) for g in stabilizer)
    return mapping, physical


def connected_transport(x, y, colors_x, colors_y, string_transport):
    """Compare connected graphs and generate all source automorphisms on success."""
    n = len(x)
    if n != len(y):
        return None
    if n == 0:
        return (), ()

    for target in range(n):
        result = rooted_transport(x, y, colors_x, colors_y, 0, target, string_transport)
        if result is not None:
            mapping, rooted_generators = result
            break
    else:
        return None

    slots = {}
    for g in rooted_generators:
        add_generator(slots, g)
    orbit = {0}
    for root in range(1, n):
        if root in orbit:
            continue
        self_match = rooted_transport(x, x, colors_x, colors_x, 0, root, string_transport)
        if self_match is not None:
            mover, _ = self_match
            add_generator(slots, mover)
            generators = tuple(g for g, _ in slots.values())
            orbit = orbit_transversal(n, generators, 0)
    return mapping, tuple(g for g, _ in slots.values())


def _components(adjacency, colors):
    unseen = set(range(len(adjacency)))
    result = []
    while unseen:
        start = min(unseen)
        part = [start]
        unseen.remove(start)
        for u in part:
            for v, edge in enumerate(adjacency[u]):
                if edge and v in unseen:
                    unseen.remove(v)
                    part.append(v)
        part.sort()
        matrix = tuple(tuple(adjacency[u][v] for v in part) for u in part)
        result.append((part, matrix, tuple(colors[u] for u in part)))
    return result


def graph_transport(x, y, colors_x, colors_y, string_transport):
    """Return a graph isomorphism and generators of the complete source group."""
    size = len(x)
    if size != len(y):
        return None
    source = _components(x, colors_x)
    target = _components(y, colors_y)
    if len(source) != len(target):
        return None
    used = set()
    groups = []
    mapping = [0] * size
    for vertices, ax, cx in source:
        for i, (other, ay, cy) in enumerate(target):
            if i in used or len(vertices) != len(other):
                continue
            matches = connected_transport(ax, ay, cx, cy, string_transport)
            if matches is not None:
                representative, stabilizer = matches
                used.add(i)
                for j, u in enumerate(vertices):
                    mapping[u] = other[representative[j]]
                groups.append(stabilizer)
                break
        else:
            return None

    generators = {}
    for j, (vertices, ax, cx) in enumerate(source):
        for g in groups[j]:
            extended = list(range(size))
            for u, v in enumerate(g):
                extended[vertices[u]] = vertices[v]
            add_generator(generators, tuple(extended))
        for other, ay, cy in source[:j]:
            if len(vertices) != len(other):
                continue
            matches = connected_transport(ax, ay, cx, cy, string_transport)
            if matches is not None:
                exchange = list(range(size))
                for u, v in enumerate(matches[0]):
                    a, b = vertices[u], other[v]
                    exchange[a], exchange[b] = b, a
                add_generator(generators, tuple(exchange))
                break
    return tuple(mapping), tuple(g for g, _ in generators.values())
