"""Deterministic polynomial-time isomorphism for forests.

The public functions accept an undirected graph as an adjacency list.  They
validate that the input is a simple forest, compute the AHU bottom-up
canonical labels, and return an explicit vertex bijection when one exists.

This module deliberately implements the forest case.  A deterministic
polynomial-time algorithm for general graph isomorphism is not currently
known.  See ``docs/polynomial-forest-gi.md`` for the proof and the exact
complexity bound.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import deque
from dataclasses import dataclass
from typing import Iterable, Sequence


class GraphInputError(ValueError):
    """Raised when an adjacency list is not a simple undirected forest."""


class _SignatureInterner:
    """Deterministic comparison-based interning of integer signatures.

    A hash table would be faster in practice but would make a worst-case
    analysis depend on hashing assumptions.  The sorted key list gives a
    deterministic upper bound.  IDs remain stable when a key is inserted.
    """

    def __init__(self) -> None:
        self._keys: list[tuple[int, ...]] = []
        self._ids: list[int] = []

    def intern(self, signature: tuple[int, ...]) -> int:
        position = bisect_left(self._keys, signature)
        if position < len(self._keys) and self._keys[position] == signature:
            return self._ids[position]
        identifier = len(self._ids) + 1
        self._keys.insert(position, signature)
        self._ids.insert(position, identifier)
        return identifier


@dataclass(frozen=True)
class _Component:
    vertices: tuple[int, ...]
    centers: tuple[int, ...]


def _normalise_and_validate(
    adjacency: Sequence[Iterable[int]],
) -> list[list[int]]:
    """Copy, sort, and validate a simple undirected adjacency list."""

    try:
        n = len(adjacency)
    except TypeError as exc:  # pragma: no cover - defensive API guard
        raise GraphInputError("adjacency must be a sized sequence") from exc

    result: list[list[int]] = []
    for vertex, row in enumerate(adjacency):
        try:
            values = list(row)
        except TypeError as exc:
            raise GraphInputError(f"row {vertex} is not iterable") from exc
        if any(not isinstance(neighbour, int) or isinstance(neighbour, bool)
               for neighbour in values):
            raise GraphInputError("vertex identifiers must be integers")
        if len(set(values)) != len(values):
            raise GraphInputError(f"row {vertex} contains a duplicate edge")
        if any(neighbour < 0 or neighbour >= n for neighbour in values):
            raise GraphInputError(f"row {vertex} contains an out-of-range vertex")
        if vertex in values:
            raise GraphInputError(f"self-loop at vertex {vertex}")
        result.append(sorted(values))

    for vertex, row in enumerate(result):
        for neighbour in row:
            if vertex not in result[neighbour]:
                raise GraphInputError(
                    f"edge {vertex}-{neighbour} is not represented symmetrically"
                )

    # A forest has |E| = |V| - number_of_components.  Detecting cycles by
    # parent-aware DFS is explicit and avoids relying on that identity alone.
    visited = [False] * n
    for start in range(n):
        if visited[start]:
            continue
        stack: list[tuple[int, int]] = [(start, -1)]
        visited[start] = True
        while stack:
            vertex, parent = stack.pop()
            for neighbour in result[vertex]:
                if not visited[neighbour]:
                    visited[neighbour] = True
                    stack.append((neighbour, vertex))
                elif neighbour != parent:
                    raise GraphInputError("the input graph contains a cycle")
    return result


def _components(adjacency: list[list[int]]) -> list[_Component]:
    """Return connected components and their one or two tree centers."""

    n = len(adjacency)
    seen = [False] * n
    components: list[_Component] = []
    for start in range(n):
        if seen[start]:
            continue
        vertices: list[int] = []
        stack = [start]
        seen[start] = True
        while stack:
            vertex = stack.pop()
            vertices.append(vertex)
            for neighbour in adjacency[vertex]:
                if not seen[neighbour]:
                    seen[neighbour] = True
                    stack.append(neighbour)

        if len(vertices) == 1:
            centers = (vertices[0],)
        else:
            active = set(vertices)
            degree = {vertex: len(adjacency[vertex]) for vertex in vertices}
            leaves = deque(vertex for vertex in vertices if degree[vertex] <= 1)
            remaining = len(vertices)
            while remaining > 2:
                layer_size = len(leaves)
                if layer_size == 0:  # Should be impossible after validation.
                    raise GraphInputError("failed to find tree centers")
                remaining -= layer_size
                for _ in range(layer_size):
                    leaf = leaves.popleft()
                    active.remove(leaf)
                    for neighbour in adjacency[leaf]:
                        if neighbour in active:
                            degree[neighbour] -= 1
                            if degree[neighbour] == 1:
                                leaves.append(neighbour)
            centers = tuple(sorted(active))
            if len(centers) not in (1, 2):  # pragma: no cover - defensive
                raise GraphInputError("a tree must have one or two centers")
        components.append(_Component(tuple(sorted(vertices)), centers))
    return components


def _rooted_data(
    adjacency: list[list[int]],
    root: int,
    interner: _SignatureInterner,
) -> tuple[list[int], list[int]]:
    """Return bottom-up labels and parent pointers for one rooted component."""

    parent = [-2] * len(adjacency)
    parent[root] = -1
    order = [root]
    for vertex in order:
        for neighbour in adjacency[vertex]:
            if parent[neighbour] == -2:
                parent[neighbour] = vertex
                order.append(neighbour)
    labels = [0] * len(adjacency)
    for vertex in reversed(order):
        child_labels = [
            labels[neighbour]
            for neighbour in adjacency[vertex]
            if parent[neighbour] == vertex
        ]
        child_labels.sort()
        labels[vertex] = interner.intern(tuple(child_labels))
    return labels, parent


def _component_code(
    adjacency: list[list[int]],
    component: _Component,
    interner: _SignatureInterner,
) -> tuple[int, ...]:
    labels = []
    for center in component.centers:
        rooted_labels, _ = _rooted_data(adjacency, center, interner)
        labels.append(rooted_labels[center])
    return tuple(sorted(labels))


def _rooted_mapping(
    adjacency_a: list[list[int]],
    adjacency_b: list[list[int]],
    root_a: int,
    root_b: int,
    interner: _SignatureInterner,
) -> list[int] | None:
    """Map two rooted trees with equal AHU root labels."""

    labels_a, parent_a = _rooted_data(adjacency_a, root_a, interner)
    labels_b, parent_b = _rooted_data(adjacency_b, root_b, interner)
    if labels_a[root_a] != labels_b[root_b]:
        return None

    mapping = [-1] * len(adjacency_a)
    reverse = [-1] * len(adjacency_b)
    mapping[root_a] = root_b
    reverse[root_b] = root_a
    stack = [(root_a, root_b)]
    while stack:
        vertex_a, vertex_b = stack.pop()
        children_a = [
            neighbour for neighbour in adjacency_a[vertex_a]
            if parent_a[neighbour] == vertex_a
        ]
        children_b = [
            neighbour for neighbour in adjacency_b[vertex_b]
            if parent_b[neighbour] == vertex_b
        ]
        by_label_a: dict[int, list[int]] = {}
        by_label_b: dict[int, list[int]] = {}
        for child in children_a:
            by_label_a.setdefault(labels_a[child], []).append(child)
        for child in children_b:
            by_label_b.setdefault(labels_b[child], []).append(child)
        if set(by_label_a) != set(by_label_b):
            return None
        for label in by_label_a:
            left = sorted(by_label_a[label])
            right = sorted(by_label_b[label])
            if len(left) != len(right):
                return None
            for child_a, child_b in zip(left, right):
                if mapping[child_a] != -1 or reverse[child_b] != -1:
                    return None
                mapping[child_a] = child_b
                reverse[child_b] = child_a
                stack.append((child_a, child_b))
    if any(parent_a[vertex] != -2 and mapping[vertex] == -1
           for vertex in range(len(adjacency_a))):
        return None
    return mapping


def _component_mapping(
    adjacency_a: list[list[int]],
    adjacency_b: list[list[int]],
    component_a: _Component,
    component_b: _Component,
    interner: _SignatureInterner,
) -> list[int] | None:
    """Try all (at most four) center alignments for two equal components."""

    for root_a in component_a.centers:
        for root_b in component_b.centers:
            result = _rooted_mapping(
                adjacency_a, adjacency_b, root_a, root_b, interner
            )
            if result is not None:
                # Mapping is defined on the complete input arrays.  Restrict
                # the caller's verification to this component by returning it.
                return result
    return None


def _verify_mapping(
    adjacency_a: list[list[int]],
    adjacency_b: list[list[int]],
    mapping: list[int],
) -> bool:
    if len(mapping) != len(adjacency_a):
        return False
    if sorted(mapping) != list(range(len(adjacency_b))):
        return False
    image = [set(row) for row in adjacency_b]
    for vertex, row in enumerate(adjacency_a):
        if {mapping[neighbour] for neighbour in row} != image[mapping[vertex]]:
            return False
    return True


def find_forest_isomorphism(
    adjacency_a: Sequence[Iterable[int]],
    adjacency_b: Sequence[Iterable[int]],
) -> list[int] | None:
    """Return ``mapping[a] = b`` for a forest isomorphism, or ``None``.

    The two inputs must be simple undirected forests.  A ``GraphInputError``
    is raised for malformed input or for a graph containing a cycle.
    """

    graph_a = _normalise_and_validate(adjacency_a)
    graph_b = _normalise_and_validate(adjacency_b)
    if len(graph_a) != len(graph_b):
        return None

    components_a = _components(graph_a)
    components_b = _components(graph_b)
    if len(components_a) != len(components_b):
        return None

    interner = _SignatureInterner()
    coded_a = [(_component_code(graph_a, component, interner), component)
               for component in components_a]
    coded_b = [(_component_code(graph_b, component, interner), component)
               for component in components_b]
    coded_a.sort(key=lambda item: item[0])
    coded_b.sort(key=lambda item: item[0])
    if [code for code, _ in coded_a] != [code for code, _ in coded_b]:
        return None

    mapping = [-1] * len(graph_a)
    for (code_a, component_a), (code_b, component_b) in zip(coded_a, coded_b):
        if code_a != code_b or len(component_a.vertices) != len(component_b.vertices):
            return None
        candidate = _component_mapping(
            graph_a, graph_b, component_a, component_b, interner
        )
        if candidate is None:
            return None
        for vertex in component_a.vertices:
            image = candidate[vertex]
            if image < 0 or mapping[vertex] != -1:
                return None
            mapping[vertex] = image

    if not _verify_mapping(graph_a, graph_b, mapping):
        return None
    return mapping


def are_isomorphic(
    adjacency_a: Sequence[Iterable[int]],
    adjacency_b: Sequence[Iterable[int]],
) -> bool:
    """Return whether two simple forests are isomorphic."""

    return find_forest_isomorphism(adjacency_a, adjacency_b) is not None


__all__ = ["GraphInputError", "are_isomorphic", "find_forest_isomorphism"]
