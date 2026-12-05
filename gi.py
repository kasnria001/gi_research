"""Deterministic graph isomorphism on explicit simple adjacency matrices."""

from __future__ import annotations

import json
import sys
from collections import Counter, deque
from dataclasses import dataclass
from itertools import combinations
from math import factorial

import point_line


@dataclass(frozen=True)
class Graph:
    adjacency: tuple[tuple[int, ...], ...]
    colors: tuple[int, ...]


def _joint_names(left, right):
    names = {}
    return tuple(tuple(names.setdefault(value, len(names)) for value in side)
                 for side in (left, right))


def _matrix(rows):
    n = len(rows)
    matrix = tuple(tuple(row) for row in rows)
    for i, row in enumerate(matrix):
        if len(row) != n or any(type(bit) is not int or bit not in (0, 1) for bit in row):
            raise ValueError("expected a square matrix of integer adjacency bits")
        if row[i] or any(row[j] != matrix[j][i] for j in range(i)):
            raise ValueError("the adjacency matrix must be symmetric with a zero diagonal")
    return matrix


def _color_list(colors, order):
    if colors is None:
        return (0,) * order
    if (isinstance(colors, (str, bytes)) or len(colors) != order
            or any(type(color) not in (int, str) for color in colors)):
        raise ValueError("expected one integer or string color per vertex")
    return tuple(colors)


def isomorphism(x, y, colors_x=None, colors_y=None, pins=()):
    """Return a tuple mapping source indices to target indices, or None."""
    x, y = _matrix(x), _matrix(y)
    cx, cy = _color_list(colors_x, len(x)), _color_list(colors_y, len(y))
    n = len(x)
    if n != len(y):
        return None
    left_pins, right_pins = {}, {}
    for a, b in pins:
        if type(a) is not int or type(b) is not int or not (0 <= a < n and 0 <= b < n):
            return None
        if cx[a] != cy[b] or left_pins.get(a, b) != b or right_pins.get(b, a) != a:
            return None
        left_pins[a], right_pins[b] = b, a
    tags_x, tags_y = [0] * n, [0] * n
    for tag, (a, b) in enumerate(left_pins.items(), 1):
        tags_x[a], tags_y[b] = tag, tag
    cx, cy = _joint_names(zip(cx, tags_x), zip(cy, tags_y))
    original_x, original_y = Graph(x, cx), Graph(y, cy)
    stack = [_compare(original_x, original_y)]
    answer = None
    while stack:
        try:
            child_x, child_y = stack[-1].send(answer)
        except StopIteration as finished:
            stack.pop()
            answer = finished.value
        else:
            stack.append(_compare(child_x, child_y))
            answer = None
    if answer is not None and not _valid_map(original_x, original_y, answer):
        raise RuntimeError("internal error: the lifted map failed verification")
    return answer


def _valid_map(x, y, mapping):
    return (len(mapping) == len(x.colors) == len(y.colors)
            and set(mapping) == set(range(len(y.colors)))
            and all(x.colors[u] == y.colors[v] for u, v in enumerate(mapping))
            and all(x.adjacency[u][v] == y.adjacency[mapping[u]][mapping[v]]
                    for u in range(len(mapping)) for v in range(u)))


def _classes(colors):
    classes = {}
    for vertex, color in enumerate(colors):
        classes.setdefault(color, []).append(vertex)
    return classes


def _alignment(cx, cy):
    blocks_y = _classes(cy)
    aligned = [0] * len(cx)
    for color, source in _classes(cx).items():
        for u, v in zip(source, blocks_y[color]):
            aligned[u] = v
    return tuple(aligned)


def _refine(x, y, cx, cy):
    while True:
        sizes = Counter(cx)
        if sizes != Counter(cy):
            return None
        signatures = []
        width = max(sizes, default=-1) + 1
        for adjacency, colors in ((x, cx), (y, cy)):
            side = []
            for u, row in enumerate(adjacency):
                counts = [0] * width
                for v, edge in enumerate(row):
                    if edge:
                        counts[colors[v]] += 1
                side.append((colors[u], tuple(counts)))
            signatures.append(side)
        cx, cy = _joint_names(*signatures)
        if len(set(cx) | set(cy)) == len(sizes):
            return cx, cy


def _twins(graph):
    open_rows, closed_rows, blocks = {}, {}, {}
    for u, row in enumerate(graph.adjacency):
        color = graph.colors[u]
        open_rep = open_rows.setdefault((color, row), u)
        closed_row = row[:u] + (1,) + row[u + 1:]
        closed_rep = closed_rows.setdefault((color, closed_row), u)
        blocks.setdefault(min(open_rep, closed_rep), []).append(u)
    return tuple(blocks.values())


def _quotient(graph, blocks):
    roots = [block[0] for block in blocks]
    adjacency = tuple(tuple(graph.adjacency[u][v] for v in roots) for u in roots)
    colors = [(graph.colors[block[0]], len(block),
               graph.adjacency[block[0]][block[1]] if len(block) > 1 else 0)
              for block in blocks]
    return adjacency, colors


def _components(adjacency):
    seen = set()
    components = []
    for start in range(len(adjacency)):
        if start in seen:
            continue
        seen.add(start)
        component = [start]
        for u in component:
            for v, edge in enumerate(adjacency[u]):
                if edge and v not in seen:
                    seen.add(v)
                    component.append(v)
        components.append(sorted(component))
    return components


def _complement(adjacency):
    return tuple(tuple(1 - bit if u != v else 0 for v, bit in enumerate(row))
                 for u, row in enumerate(adjacency))


def _dense_rectangles(graph):
    classes = _classes(graph.colors)
    dense = set()
    for i, left in classes.items():
        for j, right in classes.items():
            if j < i:
                continue
            slots = len(left) * (len(right) - (i == j))
            ones = sum(graph.adjacency[u][v] for u in left for v in right)
            if 2 * ones > slots:
                dense.add((i, j))
                dense.add((j, i))
    return dense


def _flip_rectangles(graph, dense):
    return tuple(tuple(bit ^ int(u != v and (graph.colors[u], graph.colors[v]) in dense)
                       for v, bit in enumerate(row))
                 for u, row in enumerate(graph.adjacency))


def _best_split(x, y):
    n = len(x.colors)
    if n < 2:
        return None
    left = x.adjacency
    blocks = _components(left)
    right = y.adjacency
    best = max(map(len, blocks))
    if best == n:
        complement = _complement(left)
        comp_blocks = _components(complement)
        comp_size = max(map(len, comp_blocks))
        if comp_size < best:
            left, right, blocks, best = complement, _complement(right), comp_blocks, comp_size

    if len(set(x.colors)) > 1 and best > 1:
        dense = _dense_rectangles(x)
        if dense:
            minority = _flip_rectangles(x, dense)
            minority_blocks = _components(minority)
            if max(map(len, minority_blocks)) < best:
                left, right, blocks = minority, _flip_rectangles(y, dense), minority_blocks
    if len(blocks) == 1:
        return None
    return left, right, blocks, _components(right)


def _induced(adjacency, colors, block):
    return Graph(tuple(tuple(adjacency[u][v] for v in block) for u in block),
                 tuple(colors[u] for u in block))


def _match_components(x, y, split):
    left, right, left_blocks, right_blocks = split
    source = [(block, _induced(left, x.colors, block)) for block in left_blocks]
    target = [(block, _induced(right, y.colors, block)) for block in right_blocks]

    def key(graph):
        return tuple(sorted(graph.colors))

    if Counter(key(graph) for _, graph in source) != Counter(key(graph) for _, graph in target):
        return None
    candidates = {}
    for i, (_, graph) in enumerate(target):
        candidates.setdefault(key(graph), []).append(i)
    mapping = [0] * len(x.colors)
    for a, gx in source:
        bucket = candidates[key(gx)]
        for j in bucket:
            b, gy = target[j]
            local = yield gx, gy
            if local is not None:
                for i, u in enumerate(a):
                    mapping[u] = b[local[i]]
                bucket.remove(j)
                break
        else:
            return None
    return tuple(mapping)


@dataclass(frozen=True)
class ParityClouds:
    quotient: tuple[tuple[int, ...], ...]
    blocks: list[list[int]]
    ports: list[tuple[int, ...]]
    vertices: list[dict[int, int]]
    parity: tuple[int, ...]


def _codes(adjacency):
    return tuple(sum(bit << v for v, bit in enumerate(row)) for row in adjacency)


def _parity_clouds(adjacency):
    n = len(adjacency)
    if n < 40:
        return None
    degree = sum(adjacency[0])
    d = 3
    while d * (1 << (d - 2)) < degree:
        d += 1
    size = 1 << (d - 1)
    if (degree != d * (size // 2) or n % size or n // size < d * d + 1
            or any(sum(row) != degree for row in adjacency)):
        return None

    codes = _codes(adjacency)
    cutoff = 1 << (d - 3)
    close = tuple(tuple(int(u != v and (codes[u] & codes[v]).bit_count() > cutoff)
                        for v in range(n)) for u in range(n))
    blocks = _components(close)
    if any(len(block) != size or any(adjacency[u][v] for u in block for v in block)
           for block in blocks):
        return None

    m = len(blocks)
    quotient = [[0] * m for _ in blocks]
    labels = [dict() for _ in blocks]
    for i, j in combinations(range(m), 2):
        a, b = blocks[i], blocks[j]
        rows = [tuple(adjacency[u][v] for v in b) for u in a]
        if not any(any(row) for row in rows):
            continue
        reference = rows[0]
        if sum(reference) != size // 2:
            return None
        opposite = tuple(1 - bit for bit in reference)
        if rows.count(reference) != size // 2 or rows.count(opposite) != size // 2:
            return None
        quotient[i][j] = quotient[j][i] = 1
        labels[i][j] = tuple(int(row == opposite) for row in rows)
        labels[j][i] = opposite
    quotient = tuple(map(tuple, quotient))
    if any(sum(row) != d for row in quotient) or len(_components(quotient)) != 1:
        return None
    codes = _codes(quotient)
    for i, j in combinations(range(m), 2):
        common = (codes[i] & codes[j]).bit_count()
        if common > 1 or (common and quotient[i][j]):
            return None

    ports, vertices, parity = [], [], []
    for i, block in enumerate(blocks):
        neighbors = tuple(sorted(labels[i]))
        words = {sum(labels[i][j][k] << b for b, j in enumerate(neighbors)): u
                 for k, u in enumerate(block)}
        parity_values = {word.bit_count() % 2 for word in words}
        if len(words) != size or len(parity_values) != 1:
            return None
        ports.append(neighbors)
        vertices.append(words)
        parity.append(parity_values.pop())
    return ParityClouds(quotient, blocks, ports, vertices, tuple(parity))


def _uniform_cloud_colors(graph, model):
    colors = tuple(graph.colors[block[0]] for block in model.blocks)
    if any(graph.colors[u] != colors[i] for i, block in enumerate(model.blocks) for u in block):
        return None
    return colors


def _lift_parity(source, target, quotient_map):
    m = len(quotient_map)
    need = [source.parity[i] ^ target.parity[j] for i, j in enumerate(quotient_map)]
    parents = {0: 0}
    traversal = [0]
    for i in traversal:
        for j in source.ports[i]:
            if j not in parents:
                parents[j] = i
                traversal.append(j)
    flips = {}
    for i in reversed(traversal[1:]):
        j = parents[i]
        flips[frozenset((i, j))] = need[i]
        need[j] ^= need[i]

    result = [0] * sum(map(len, source.blocks))
    for i, j in enumerate(quotient_map):
        target_port = {v: k for k, v in enumerate(target.ports[j])}
        for word, u in source.vertices[i].items():
            image = 0
            for k, v in enumerate(source.ports[i]):
                bit = ((word >> k) & 1) ^ flips.get(frozenset((i, v)), 0)
                image |= bit << target_port[quotient_map[v]]
            result[u] = target.vertices[j][image]
    return tuple(result)


def _compose(g, h):
    return tuple(g[u] for u in h)


def _inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return tuple(result)


def _insert_generator(slots, candidate):
    for i in range(len(candidate)):
        v = candidate[i]
        if i == v:
            continue
        key = (i, v)
        if key not in slots:
            slots[key] = (candidate, _inverse(candidate))
            return
        candidate = _compose(slots[key][1], candidate)


def _table_leaf(root, bits):
    node = root
    for bit in bits:
        if node[bit] is None:
            node[bit] = [None, None, None]
        node = node[bit]
    return node


def _orbit_constraint(source, target, a, b, generators, identity, need_stabilizer):
    if source == target and not need_stabilizer:
        return identity, []
    actions = []
    indexes_a = {u: i for i, u in enumerate(a)}
    indexes_b = {v: j for j, v in enumerate(b)}
    for gen in generators:
        inv = _inverse(gen)
        lookup = tuple(indexes_a[inv[u]] * len(b) + indexes_b[inv[v]] for u in a for v in b)
        actions.append((gen, lookup))
    if all(tuple(source[i] for i in lookup) == source for _, lookup in actions):
        return (identity, generators) if source == target else None

    records = [None, None, None]
    _table_leaf(records, source)[2] = (identity, identity)
    queue = deque([(source, identity)])
    stabilizer = {}
    while queue:
        table, rep = queue.popleft()
        for gen, lookup in actions:
            neighbor = tuple(table[i] for i in lookup)
            proposed = _compose(gen, rep)
            leaf = _table_leaf(records, neighbor)
            if leaf[2] is None:
                if neighbor == target and not need_stabilizer:
                    return proposed, []
                leaf[2] = (proposed, _inverse(proposed))
                queue.append((neighbor, proposed))
            if need_stabilizer:
                _insert_generator(stabilizer, _compose(leaf[2][1], proposed))
    match = _table_leaf(records, target)[2]
    if match is None:
        return None
    return match[0], [pair[0] for pair in stabilizer.values()]


def _solve_tables(x, y, blocks, alignment):
    identity = tuple(range(len(x.colors)))
    generators = []
    for block in blocks:
        for a, b in zip(block, block[1:]):
            swap = list(identity)
            swap[a], swap[b] = b, a
            generators.append(tuple(swap))
    rectangles = [(a, b) for i, a in enumerate(blocks) for b in blocks[i:]]
    sizes = {len(block): factorial(len(block)) for block in blocks}
    def orbit_bound(pair):
        a, b = pair
        return sizes[len(a)] if a is b else sizes[len(a)] * sizes[len(b)]

    rectangles.sort(key=orbit_bound)
    for i, (a, b) in enumerate(rectangles):
        left = tuple(x.adjacency[u][v] for u in a for v in b)
        right = tuple(y.adjacency[alignment[u]][alignment[v]] for u in a for v in b)
        found = _orbit_constraint(left, right, a, b, generators, identity,
                                  i + 1 < len(rectangles))
        if found is None:
            return None
        representative, generators = found
        alignment = _compose(alignment, representative)
    return alignment


def _choose_pivot(adjacency, colors, classes):
    best = None
    for block in classes.values():
        first = block[0]
        for other in block[1:]:
            for v, (a, b) in enumerate(zip(adjacency[first], adjacency[other])):
                if v == first or v == other or a == b:
                    continue
                candidate = (len(classes[colors[v]]), v)
                if best is None or candidate < best:
                    best = candidate
    return None if best is None else best[1]


def _pin(colors, vertex, new_color):
    return colors[:vertex] + (new_color,) + colors[vertex + 1:]


def _search(x, y):
    frontier = [(x.colors, y.colors, True)]
    while frontier:
        cx, cy, prepared = frontier.pop()
        if not prepared:
            refined = _refine(x.adjacency, y.adjacency, cx, cy)
            if refined is None:
                continue
            cx, cy = refined
            alignment = _alignment(cx, cy)
            if _valid_map(Graph(x.adjacency, cx), Graph(y.adjacency, cy), alignment):
                return alignment
        classes = _classes(cx)
        vertex = _choose_pivot(x.adjacency, cx, classes)
        if vertex is None:
            continue
        label = max(cx) + 1
        next_cx = _pin(cx, vertex, label)
        for candidate in reversed(_classes(cy)[cx[vertex]]):
            frontier.append((next_cx, _pin(cy, candidate, label), False))
    return None


def _compare(x, y):
    n = len(x.colors)
    if n != len(y.colors) or Counter(x.colors) != Counter(y.colors):
        return None
    degrees_x = Counter(map(sum, x.adjacency))
    if degrees_x != Counter(map(sum, y.adjacency)):
        return None
    if n == 0 or degrees_x.get(0) == n:
        return _alignment(x.colors, y.colors)
    refined = _refine(x.adjacency, y.adjacency, x.colors, y.colors)
    if refined is None:
        return None
    cx, cy = refined
    x, y = Graph(x.adjacency, cx), Graph(y.adjacency, cy)
    alignment = _alignment(cx, cy)
    if _valid_map(x, y, alignment):
        return alignment
    if len(set(cx)) == n:
        return None

    twins_x, twins_y = _twins(x), _twins(y)
    if len(twins_x) != len(twins_y):
        return None
    if len(twins_x) < n:
        ax, tags_x = _quotient(x, twins_x)
        ay, tags_y = _quotient(y, twins_y)
        qx, qy = _joint_names(tags_x, tags_y)
        quotient_map = yield Graph(ax, qx), Graph(ay, qy)
        if quotient_map is None:
            return None
        lifted = [0] * n
        for i, j in enumerate(quotient_map):
            for u, v in zip(twins_x[i], twins_y[j]):
                lifted[u] = v
        return tuple(lifted)

    split = _best_split(x, y)
    if split is not None:
        return (yield from _match_components(x, y, split))

    blocks = tuple(_classes(cx).values())
    sizes = sorted(map(len, blocks), reverse=True)
    if sizes[0] <= 2:
        return _solve_tables(x, y, blocks, alignment)

    parity_x = _parity_clouds(x.adjacency)
    if parity_x is not None:
        parity_y = _parity_clouds(y.adjacency)
        if parity_y is None or sum(parity_x.parity) % 2 != sum(parity_y.parity) % 2:
            return None
        labels_x = _uniform_cloud_colors(x, parity_x)
        labels_y = _uniform_cloud_colors(y, parity_y)
        if (labels_x is None) != (labels_y is None):
            return None
        if labels_x is not None:
            quotient_map = yield Graph(parity_x.quotient, labels_x), Graph(parity_y.quotient, labels_y)
            if quotient_map is None:
                return None
            return _lift_parity(parity_x, parity_y, quotient_map)

    orbit_bound = factorial(sizes[0])
    if len(sizes) > 1:
        orbit_bound *= factorial(sizes[1])
    # The square also covers scans of the orbit records on sequential work tapes.
    table_bound = orbit_bound ** 2
    search_bound = sizes[0] ** ((n - len(sizes)) // 2)
    geometry = point_line.recover(x.adjacency, x.colors)
    if geometry is not None:
        other = point_line.recover(y.adjacency, y.colors)
        if other is None:
            return None
        geometric = point_line.transport(geometry, other, min(table_bound, search_bound))
        if geometric is not point_line.DECLINED:
            return geometric

    if table_bound <= search_bound:
        return _solve_tables(x, y, blocks, alignment)
    return _search(x, y)


def main():
    try:
        request = json.load(sys.stdin)
        mapping = isomorphism(request["x"], request["y"], request.get("colors_x"),
                              request.get("colors_y"), request.get("pins", ()))
    except (KeyError, TypeError, ValueError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        return 2
    json.dump({"isomorphic": mapping is not None, "map": mapping}, sys.stdout)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
