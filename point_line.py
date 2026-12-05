"""Coordinate recovery and exact binary point-line transport."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import combinations

DECLINED = object()


@dataclass(frozen=True)
class PointLine:
    order: int
    dimension: int
    root: int
    root_color: int
    isolated: tuple[tuple[int, int], ...]
    points: tuple[int, ...]
    private: tuple[int, ...]
    line_of: dict[tuple[int, int], int]
    unary: tuple[tuple[int, ...], ...]
    binary: tuple[tuple[tuple[int, int], ...], ...]
    edges: tuple[tuple[int, int], ...]


def _pair(u, v):
    return (u, v) if u < v else (v, u)


def recover(adjacency, colors):
    n = len(adjacency)
    if n < 8:
        return None
    neighbors = [{v for v, bit in enumerate(row) if bit} for row in adjacency]
    degrees = list(map(len, neighbors))
    top = max(degrees)
    if degrees.count(top) != 1:
        return None
    root = degrees.index(top)
    layers = [{root}]
    seen = {root}
    for _ in range(3):
        following = set()
        for u in layers[-1]:
            following.update(neighbors[u])
        following.difference_update(seen)
        layers.append(following)
        seen.update(following)
    if any(degrees[u] and u not in seen for u in range(n)):
        return None
    _, lines, points, private = layers
    size = len(points) + 1
    if size < 4 or size & (size - 1) or len(private) != len(points):
        return None

    third, line_at = {}, {}
    for line in sorted(lines):
        triple = sorted(neighbors[line] & points)
        if len(triple) != 3 or neighbors[line] != {root, *triple}:
            return None
        for i, j in combinations(range(3), 2):
            key = (triple[i], triple[j])
            if key in third:
                return None
            third[key] = triple[3 - i - j]
            line_at[key] = line
    if len(third) != len(points) * (len(points) - 1) // 2:
        return None

    partner = {}
    for u in sorted(points):
        mates = neighbors[u] & private
        if len(mates) != 1 or neighbors[u] - lines != mates:
            return None
        partner[u] = next(iter(mates))
    if len(set(partner.values())) != len(points):
        return None

    indexed = [-1]
    coordinates = {-1: 0}
    for u in sorted(points):
        if u in coordinates:
            continue
        added = [u if v == -1 else third[_pair(u, v)] for v in indexed]
        if len(set(added)) != len(added) or any(v in coordinates for v in added):
            return None
        for i, v in enumerate(added, len(indexed)):
            coordinates[v] = i
        indexed.extend(added)
    for (u, v), w in third.items():
        if coordinates[u] ^ coordinates[v] != coordinates[w]:
            return None

    line_of = {_pair(coordinates[u], coordinates[v]): line for (u, v), line in line_at.items()}
    mates = [-1, *(partner[u] for u in indexed[1:])]
    unary = ((), *((colors[u], colors[v]) for u, v in zip(indexed[1:], mates[1:])))
    binary = []
    edges = []
    for u in range(size):
        row = []
        for v in range(size):
            line = line_of.get(_pair(u, v))
            edge = adjacency[mates[u]][mates[v]] if u and v else 0
            row.append((edge, -1 if line is None else colors[line]))
            if edge and u < v:
                edges.append((u, v))
        binary.append(tuple(row))
    isolated = tuple((colors[u], u) for u, degree in enumerate(degrees) if degree == 0)
    return PointLine(n, size.bit_length() - 1, root, colors[root], isolated,
                     tuple(indexed), tuple(mates), line_of, unary, tuple(binary), tuple(edges))


def _extend_basis(order, indices, direction):
    offset = len(order)
    added = [point ^ direction for point in order]
    for i, point in enumerate(added, offset):
        indices[point] = i
    order.extend(added)


def _paired_bases(size, pairs):
    left, right = [0], [0]
    cx, cy = {0: 0}, {0: 0}
    for u, v in pairs:
        if u in cx or v in cy:
            if cx.get(u) != cy.get(v):
                return None
        else:
            _extend_basis(left, cx, u)
            _extend_basis(right, cy, v)
    rank = len(left).bit_length() - 1
    for order, indices in ((left, cx), (right, cy)):
        for u in range(1, size):
            if u not in indices:
                _extend_basis(order, indices, u)
    return left, right, rank


def _cycle(edges):
    neighbors = {}
    for u, v in edges:
        neighbors.setdefault(u, []).append(v)
        neighbors.setdefault(v, []).append(u)
    if not neighbors or any(len(row) != 2 for row in neighbors.values()):
        return None
    start = min(neighbors)
    order = [start]
    previous, u = start, min(neighbors[start])
    while u != start:
        order.append(u)
        a, b = neighbors[u]
        previous, u = u, b if a == previous else a
    return order if len(order) == len(neighbors) else None


def _lift(source, target, vector_map):
    result = [0] * source.order
    result[source.root] = target.root
    for (_, u), (_, v) in zip(sorted(source.isolated), sorted(target.isolated)):
        result[u] = v
    for u, v in enumerate(vector_map[1:], 1):
        result[source.points[u]] = target.points[v]
        result[source.private[u]] = target.private[v]
    for (u, v), line in source.line_of.items():
        result[line] = target.line_of[_pair(vector_map[u], vector_map[v])]
    return tuple(result)


def _vector_map(left, right):
    result = [0] * len(left)
    for u, v in zip(left, right):
        result[u] = v
    return result


def _preserves_tables(source, target, vector_map):
    return (all(source.unary[u] == target.unary[v] for u, v in enumerate(vector_map))
            and all(source.binary[u][v] == target.binary[a][b]
                    for u, a in enumerate(vector_map) for v, b in enumerate(vector_map)))


class _BinarySystem:
    def __init__(self, width):
        self.width = width
        self.rows = {}

    def add(self, mask, value):
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in self.rows:
                self.rows[pivot] = mask, value
                return True
            row, bit = self.rows[pivot]
            mask ^= row
            value ^= bit
        return value == 0

    def solution(self, free=0):
        result = free
        for pivot, (mask, value) in sorted(self.rows.items()):
            result |= (value ^ ((mask & result).bit_count() % 2)) << pivot
        return result

    def kernel_basis(self):
        return [self.solution(1 << i) for i in range(self.width) if i not in self.rows]


def _shift_conditions(source, target):
    width = len(source).bit_length() - 1
    seed = None
    differences = _BinarySystem(width)
    for shift in range(len(source)):
        if all(value == target[i ^ shift] for i, value in enumerate(source)):
            if seed is None:
                seed = shift
            else:
                differences.add(seed ^ shift, 0)
    if seed is None:
        return None
    return [(normal, (normal & seed).bit_count() % 2) for normal in differences.kernel_basis()]


def _blocks(model, order, rank):
    inner = 1 << rank
    outer = len(order) // inner
    unary, binary = {}, {}
    for q in range(outer):
        unary[(q,)] = tuple(model.unary[order[q * inner + u]] for u in range(inner))
        for r in range(q, outer):
            binary[(q, r)] = tuple(model.binary[order[q * inner + u]][order[r * inner + v]]
                                   for v in range(inner) for u in range(inner))
            if r != q:
                binary[(r, q)] = tuple(binary[(q, r)][v + u * inner]
                                       for v in range(inner) for u in range(inner))
    return {**unary, **binary}


def _linear_images(dimension):
    size = 1 << dimension
    frontier = [(0,)]
    while frontier:
        images = frontier.pop()
        if len(images) == size:
            yield images
        else:
            span = set(images)
            for direction in reversed(range(1, size)):
                if direction not in span:
                    frontier.append(images + tuple(u ^ direction for u in images))


def _shears(source, target, left, right, rank):
    a = rank
    t = source.dimension - a
    left_blocks = _blocks(source, left, a)
    right_blocks = _blocks(target, right, a)

    def coefficient(outer, inner_bit):
        mask = 0
        for bit in range(t):
            if (outer >> bit) & 1:
                mask |= 1 << (bit * a + inner_bit)
        return mask

    inject = {q: tuple(coefficient(q, i) for i in range(a)) for q in range(1 << t)}
    conditions = {}
    for linear in _linear_images(t):
        system = _BinarySystem(a * t)
        possible = True
        for fields, source_block in left_blocks.items():
            images = tuple(linear[q] for q in fields)
            key = fields, images
            if key not in conditions:
                conditions[key] = _shift_conditions(source_block, right_blocks[images])
            rules = conditions[key]
            if rules is None:
                possible = False
                break
            positions = tuple(mask for q in fields for mask in inject[q])
            for normal, bit in rules:
                equation = 0
                for i, mask in enumerate(positions):
                    if (normal >> i) & 1:
                        equation ^= mask
                if not system.add(equation, bit):
                    possible = False
                    break
            if not possible:
                break
        if possible:
            solution = system.solution()
            vector_map = [0] * len(left)
            mask = (1 << a) - 1
            for q, image in enumerate(linear):
                shift = sum(((row & solution).bit_count() % 2) << i
                            for i, row in enumerate(inject[q]))
                for u in range(mask + 1):
                    vector_map[left[(q << a) | u]] = right[(image << a) | (u ^ shift)]
            return vector_map
    return None


def transport(source, target, general_bound):
    if (source.dimension != target.dimension or source.root_color != target.root_color
            or Counter(c for c, _ in source.isolated) != Counter(c for c, _ in target.isolated)
            or len(source.edges) != len(target.edges)):
        return None

    size = 1 << source.dimension
    cycle = _cycle(source.edges)
    if cycle is not None and _paired_bases(size, zip(cycle, cycle))[2] == source.dimension:
        other = _cycle(target.edges)
        if other is None or len(other) != len(cycle):
            return None
        for i in range(len(cycle)):
            for step in (1, -1):
                pairs = zip(cycle, (other[(i + step * j) % len(other)] for j in range(len(cycle))))
                bases = _paired_bases(size, pairs)
                if bases is not None:
                    vector_map = _vector_map(bases[0], bases[1])
                    if _preserves_tables(source, target, vector_map):
                        return _lift(source, target, vector_map)
        return None

    left_buckets, right_buckets = {}, {}
    for u in range(1, size):
        left_buckets.setdefault(source.unary[u], []).append(u)
        right_buckets.setdefault(target.unary[u], []).append(u)
    if {key: len(value) for key, value in left_buckets.items()} != {
            key: len(value) for key, value in right_buckets.items()}:
        return None
    forced = [(bucket[0], right_buckets[key][0])
              for key, bucket in left_buckets.items() if len(bucket) == 1]
    cases = [forced]
    if len(source.edges) == 1:
        u, v = source.edges[0]
        a, b = target.edges[0]
        cases = [forced + [(u, a), (v, b)], forced + [(u, b), (v, a)]]
    residuals = []
    for pairs in cases:
        bases = _paired_bases(size, pairs)
        if bases is None:
            continue
        left, right, rank = bases
        candidate = _vector_map(left, right)
        if _preserves_tables(source, target, candidate):
            return _lift(source, target, candidate)
        if rank < source.dimension:
            residuals.append(bases)
    if residuals and max(1 << ((source.dimension - rank) ** 2)
                         for _, _, rank in residuals) > general_bound:
        return DECLINED
    for left, right, rank in residuals:
        candidate = _shears(source, target, left, right, rank)
        if candidate is not None:
            return _lift(source, target, candidate)
    return None
