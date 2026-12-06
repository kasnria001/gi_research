"""Exact colored-graph transport through python-igraph's Bliss backend.

Input format:
    {"nodes": {node_key: node_color}, "edges": {(frozenset({u, v}), edge_color)}}

Edge colors are converted to subdivision-vertex colors. This lets Bliss use
its exact vertex-colored graph routines without losing edge roles or endpoint
orientation labels.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Hashable


class BlissBackendUnavailable(RuntimeError):
    """Raised when python-igraph (with its Bliss support) is unavailable."""


class InvalidColoredGraph(ValueError):
    """Raised when an auxiliary graph is malformed or cannot be encoded."""


@dataclass(frozen=True)
class ColoredTransportResult:
    """One cross-graph map and generators for the source automorphism group."""

    isomorphic: bool
    mapping: dict[Hashable, Hashable] | None
    automorphism_generators: tuple[dict[Hashable, Hashable], ...]
    automorphism_order: int | None
    stats: dict[str, int]


@dataclass(frozen=True)
class _EncodedGraph:
    graph: Any
    colors: list[int]
    node_keys: tuple[Hashable, ...]
    node_index: dict[Hashable, int]
    original_edge_count: int


def _freeze(value: Any) -> tuple:
    """Return a deterministic, hashable token for supported color values."""
    if value is None:
        return ("none",)
    if isinstance(value, bool):
        return ("bool", value)
    if isinstance(value, int):
        return ("int", value)
    if isinstance(value, float):
        return ("float", value.hex())
    if isinstance(value, str):
        return ("str", value)
    if isinstance(value, bytes):
        return ("bytes", value.hex())
    if isinstance(value, tuple):
        return ("tuple", tuple(_freeze(item) for item in value))
    if isinstance(value, list):
        return ("list", tuple(_freeze(item) for item in value))
    if isinstance(value, (set, frozenset)):
        return ("set", tuple(sorted((_freeze(item) for item in value), key=repr)))
    if isinstance(value, Mapping):
        items = [(_freeze(key), _freeze(item)) for key, item in value.items()]
        return ("mapping", tuple(sorted(items, key=repr)))
    raise TypeError(
        "Bliss colors must use JSON-like values (None, bool, int, float, "
        "str, bytes, tuple, list, set, or mapping); got "
        f"{type(value).__module__}.{type(value).__qualname__}"
    )


def _stable_key(value: Any) -> str:
    return repr(_freeze(value))


def _normalize_graph(aux: Mapping[str, Any]) -> tuple:
    if not isinstance(aux, Mapping):
        raise InvalidColoredGraph("colored graph must be a mapping")
    nodes = aux.get("nodes")
    edges = aux.get("edges")
    if not isinstance(nodes, Mapping):
        raise InvalidColoredGraph("colored graph must contain a nodes mapping")
    if edges is None:
        raise InvalidColoredGraph("colored graph must contain an edges collection")

    node_keys = tuple(sorted(nodes.keys(), key=_stable_key))
    try:
        node_index = {key: index for index, key in enumerate(node_keys)}
    except TypeError as exc:
        raise InvalidColoredGraph("node keys must be hashable") from exc
    if len(node_index) != len(node_keys):
        raise InvalidColoredGraph("node keys are not unique")

    node_tokens = tuple(_freeze(nodes[key]) for key in node_keys)
    normalized_edges = []
    seen_edges = set()
    for item in edges:
        try:
            endpoints, edge_color = item
            endpoints = tuple(endpoints)
        except (TypeError, ValueError) as exc:
            raise InvalidColoredGraph(
                "each edge must be (two_endpoints, edge_color)"
            ) from exc
        if len(endpoints) != 2:
            raise InvalidColoredGraph("colored graph must be loop-free")
        left, right = endpoints
        if left == right:
            raise InvalidColoredGraph("colored graph must be loop-free")
        if left not in node_index or right not in node_index:
            raise InvalidColoredGraph("edge references an unknown node")
        if _stable_key(right) < _stable_key(left):
            left, right = right, left
        edge_token = _freeze(edge_color)
        signature = (_freeze(left), _freeze(right), edge_token)
        if signature in seen_edges:
            raise InvalidColoredGraph(
                "duplicate edges with identical endpoints and color are not allowed"
            )
        seen_edges.add(signature)
        normalized_edges.append((left, right, edge_token))

    normalized_edges.sort(
        key=lambda edge: (
            _stable_key(edge[0]),
            _stable_key(edge[1]),
            repr(edge[2]),
        )
    )
    return node_keys, node_index, node_tokens, tuple(normalized_edges)


def _prepare_pair(source: Mapping[str, Any], target: Mapping[str, Any]):
    source_data = _normalize_graph(source)
    target_data = _normalize_graph(target)

    source_keys, source_index, source_node_tokens, source_edges = source_data
    target_keys, target_index, target_node_tokens, target_edges = target_data

    palette = set()
    for token in source_node_tokens + target_node_tokens:
        palette.add(("NODE", token))
    for _, _, token in source_edges + target_edges:
        palette.add(("EDGE", token))
    color_ids = {
        token: index
        for index, token in enumerate(sorted(palette, key=repr))
    }

    def encode(node_keys, node_index, node_tokens, edges):
        original_count = len(node_keys)
        vertex_colors = [
            color_ids[("NODE", token)] for token in node_tokens
        ]
        graph_edges = []
        for offset, (left, right, edge_token) in enumerate(edges):
            edge_vertex = original_count + offset
            vertex_colors.append(color_ids[("EDGE", edge_token)])
            graph_edges.append((node_index[left], edge_vertex))
            graph_edges.append((node_index[right], edge_vertex))

        try:
            import igraph as ig
        except ImportError as exc:
            raise BlissBackendUnavailable(
                "Install the optional backend with: "
                "python -m pip install -r requirements-gi.txt"
            ) from exc

        graph = ig.Graph(
            n=len(vertex_colors),
            edges=graph_edges,
            directed=False,
        )
        return _EncodedGraph(
            graph=graph,
            colors=vertex_colors,
            node_keys=node_keys,
            node_index=node_index,
            original_edge_count=len(edges),
        )

    return (
        encode(source_keys, source_index, source_node_tokens, source_edges),
        encode(target_keys, target_index, target_node_tokens, target_edges),
        source_data,
        target_data,
    )


def _verify_mapping(
    source_data: tuple,
    target_data: tuple,
    mapping: Mapping[Hashable, Hashable],
) -> bool:
    source_keys, _, source_node_tokens, source_edges = source_data
    target_keys, _, target_node_tokens, target_edges = target_data

    if len(mapping) != len(source_keys):
        return False
    if set(mapping) != set(source_keys):
        return False
    if set(mapping.values()) != set(target_keys):
        return False

    target_labels = {
        key: token for key, token in zip(target_keys, target_node_tokens)
    }
    if any(
        source_node_tokens[index] != target_labels[mapping[key]]
        for index, key in enumerate(source_keys)
    ):
        return False

    target_edge_set = {
        (frozenset((left, right)), token)
        for left, right, token in target_edges
    }
    mapped_edge_set = {
        (frozenset((mapping[left], mapping[right])), token)
        for left, right, token in source_edges
    }
    return mapped_edge_set == target_edge_set


def colored_graph_transport(
    source: Mapping[str, Any],
    target: Mapping[str, Any],
    *,
    splitting_heuristic: str = "fl",
) -> ColoredTransportResult:
    """Return a source-to-target isomorphism and source automorphism generators.

    The returned generator maps are restricted to original auxiliary vertices;
    edge-subdivision vertices are omitted. This restriction is faithful because
    every subdivision vertex is uniquely determined by its two original
    endpoints and its edge-color class.
    """
    (
        source_encoded,
        target_encoded,
        source_data,
        target_data,
    ) = _prepare_pair(source, target)

    source_graph = source_encoded.graph
    target_graph = target_encoded.graph
    source_vertex_count = len(source_encoded.node_keys)
    target_vertex_count = len(target_encoded.node_keys)

    stats = {
        "source_nodes": source_vertex_count,
        "target_nodes": target_vertex_count,
        "source_colored_edges": source_encoded.original_edge_count,
        "target_colored_edges": target_encoded.original_edge_count,
        "source_bliss_vertices": source_graph.vcount(),
        "target_bliss_vertices": target_graph.vcount(),
        "source_bliss_edges": source_graph.ecount(),
        "target_bliss_edges": target_graph.ecount(),
    }

    if (
        source_graph.vcount() != target_graph.vcount()
        or source_graph.ecount() != target_graph.ecount()
    ):
        return ColoredTransportResult(False, None, (), None, stats)

    result = source_graph.isomorphic_bliss(
        target_graph,
        return_mapping_12=True,
        return_mapping_21=False,
        sh1=splitting_heuristic,
        color1=source_encoded.colors,
        color2=target_encoded.colors,
    )
    isomorphic, mapping_12, _ = result
    if not isomorphic:
        return ColoredTransportResult(False, None, (), None, stats)
    if mapping_12 is None:
        raise RuntimeError("Bliss reported isomorphism without a requested map")

    mapping = {}
    for source_index, source_key in enumerate(source_encoded.node_keys):
        target_index = int(mapping_12[source_index])
        if target_index < 0 or target_index >= target_vertex_count:
            raise RuntimeError(
                "Bliss mapped an original vertex to an edge-subdivision vertex"
            )
        mapping[source_key] = target_encoded.node_keys[target_index]

    if not _verify_mapping(source_data, target_data, mapping):
        raise RuntimeError("Bliss cross-map failed the original colored-graph verifier")

    raw_generators = source_graph.automorphism_group(
        sh=splitting_heuristic,
        color=source_encoded.colors,
    )
    generators = []
    seen = set()
    identity = tuple(range(source_vertex_count))
    for raw_generator in raw_generators:
        if len(raw_generator) != source_graph.vcount():
            raise RuntimeError("Bliss returned a malformed automorphism generator")
        restricted = tuple(
            int(raw_generator[index]) for index in range(source_vertex_count)
        )
        if any(
            image < 0 or image >= source_vertex_count
            for image in restricted
        ):
            raise RuntimeError(
                "Bliss generator does not preserve original-vertex roles"
            )
        if sorted(restricted) != list(range(source_vertex_count)):
            raise RuntimeError("restricted Bliss generator is not a permutation")
        if restricted == identity or restricted in seen:
            continue
        generator_map = {
            source_encoded.node_keys[index]:
                source_encoded.node_keys[restricted[index]]
            for index in range(source_vertex_count)
        }
        if not _verify_mapping(source_data, source_data, generator_map):
            raise RuntimeError(
                "Bliss generator failed the original colored-graph verifier"
            )
        seen.add(restricted)
        generators.append(generator_map)

    automorphism_order = int(
        source_graph.count_automorphisms(
            sh=splitting_heuristic,
            color=source_encoded.colors,
        )
    )
    stats["source_automorphism_generators"] = len(generators)
    stats["source_automorphism_order"] = automorphism_order

    return ColoredTransportResult(
        isomorphic=True,
        mapping=mapping,
        automorphism_generators=tuple(generators),
        automorphism_order=automorphism_order,
        stats=stats,
    )
