"""Executable raw-graph PointLine recognition and Gold-cube transport.

The recognizer follows the rooted four-layer PointLine encoding. It then
recovers the private symplectic address table, extracts the additive-root
quotient, invokes the Jacobian/fiber lift, and verifies the resulting raw
graph vertex map. Unsupported graphs decline without affecting the caller's
exact general graph-isomorphism fallback.
"""

from .pointline_fiber_lift import (
    gold_cube_source_automorphism_generators,
    lift_pointline_quotient_transport,
)
from .pointline_graph_lift import lift_pointline_vertex_map


def _gf2_rank(vectors, dimension):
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


def _form_value(rows, left, right):
    result = 0
    for i, row in enumerate(rows):
        if (left >> i) & 1:
            result ^= (row & right).bit_count() & 1
    return result


def _validate_graph(graph):
    if not isinstance(graph, (list, tuple)) or not graph:
        return None
    n = len(graph)
    adjacency = []
    for v, neighbours in enumerate(graph):
        try:
            row = set(neighbours)
        except TypeError:
            return None
        if v in row or any(not isinstance(u, int) or u < 0 or u >= n
                           for u in row):
            return None
        adjacency.append(row)
    for v in range(n):
        for u in adjacency[v]:
            if v not in adjacency[u]:
                return None
    return adjacency


def recover_pointline_coordinates(graph, vertex_colors=None):
    """Recover the exact PointLine coordinate tables from a raw graph.

    Graph vertices are indexed by integers 0..n-1. The result includes the
    unique root, point/private vertex arrays indexed by vector masks, the
    pair-to-line table, unary/binary relation tables, and the private graph
    in local vector-mask order.
    """
    adjacency = _validate_graph(graph)
    if adjacency is None:
        return None
    n = len(adjacency)
    if vertex_colors is None:
        colors = [0] * n
    else:
        if len(vertex_colors) != n:
            return None
        colors = list(vertex_colors)

    degrees = [len(row) for row in adjacency]
    maximum = max(degrees)
    roots = [v for v, degree in enumerate(degrees) if degree == maximum]
    if len(roots) != 1:
        return None
    root = roots[0]

    distance = [-1] * n
    distance[root] = 0
    queue = [root]
    for v in queue:
        for u in adjacency[v]:
            if distance[u] == -1:
                distance[u] = distance[v] + 1
                queue.append(u)
    if any(value < 0 or value > 3 for value in distance):
        return None

    lines = [v for v, d in enumerate(distance) if d == 1]
    points = [v for v, d in enumerate(distance) if d == 2]
    private = [v for v, d in enumerate(distance) if d == 3]
    if len(points) + 1 < 4 or (len(points) + 1) & len(points):
        return None
    # The point count must be 2^k-1.
    point_count = len(points)
    if (point_count + 1) & point_count:
        return None
    if len(private) != point_count:
        return None

    point_set = set(points)
    third = {}
    line_of_pair = {}
    for line in lines:
        neighbours = adjacency[line]
        point_neighbours = sorted(neighbours & point_set)
        if len(neighbours) != 4 or root not in neighbours or len(point_neighbours) != 3:
            return None
        a, b, c = point_neighbours
        for x, y, z in ((a, b, c), (a, c, b), (b, c, a)):
            key = (x, y) if x < y else (y, x)
            if key in third:
                return None
            third[key] = z
            line_of_pair[key] = line
    if len(third) != point_count * (point_count - 1) // 2:
        return None

    point_to_private = {}
    private_seen = set()
    for point in points:
        outside_lines = adjacency[point] - set(lines)
        if len(outside_lines) != 1:
            return None
        mate = next(iter(outside_lines))
        if mate not in set(private) or mate in private_seen:
            return None
        private_seen.add(mate)
        point_to_private[point] = mate
    if len(private_seen) != point_count:
        return None

    # Deterministically build the binary vector labeling by extending the
    # current subspace with each first still-unlabeled physical point.
    indexing = [None]
    point_to_mask = {}
    for point in points:
        if point in point_to_mask:
            continue
        old = list(indexing)
        added = []
        for known in old:
            if known is None:
                added.append(point)
            else:
                key = (point, known) if point < known else (known, point)
                if key not in third:
                    return None
                added.append(third[key])
        if len(set(added)) != len(added):
            return None
        if any(value in point_to_mask for value in added):
            return None
        offset = len(indexing)
        for j, value in enumerate(added):
            point_to_mask[value] = offset + j
        indexing.extend(added)

    if len(indexing) != point_count + 1:
        return None
    point_vertices = tuple(indexing)
    for (x, y), z in third.items():
        if point_to_mask[z] != (point_to_mask[x] ^ point_to_mask[y]):
            return None

    vector_count = point_count + 1
    private_vertices = [None] * vector_count
    unary = [None] * vector_count
    for vector in range(1, vector_count):
        point = point_vertices[vector]
        mate = point_to_private[point]
        private_vertices[vector] = mate
        unary[vector] = (colors[point], colors[mate])

    line_at_index = {}
    binary = [[(0, None) for _ in range(vector_count)]
              for _ in range(vector_count)]
    private_graph = [set() for _ in range(vector_count)]
    for (point_a, point_b), line in line_of_pair.items():
        x = point_to_mask[point_a]
        y = point_to_mask[point_b]
        key = (x, y) if x < y else (y, x)
        line_at_index[key] = line
        edge = int(private_vertices[y] in adjacency[private_vertices[x]])
        line_color = colors[line]
        binary[x][y] = binary[y][x] = (edge, line_color)
        if edge:
            private_graph[x].add(y)
            private_graph[y].add(x)

    if (len(line_at_index) != point_count * (point_count - 1) // 2 or
            len(set(line_at_index.values())) !=
            point_count * (point_count - 1) // 6):
        # Every point pair has a line, with three pairs per 2D subspace.
        return None
    if len(private_graph) != point_count + 1:
        return None

    return {
        "root_vertex": root,
        "root_color": colors[root],
        "point_vertices": point_vertices,
        "private_vertices": tuple(private_vertices),
        "line_at_index": line_at_index,
        "unary": tuple(unary),
        "binary": tuple(tuple(row) for row in binary),
        "private_graph": tuple(tuple(sorted(row)) for row in private_graph),
        "vertex_colors": tuple(colors),
        "adjacency": tuple(tuple(sorted(row)) for row in adjacency),
        "dimension": (point_count + 1).bit_length() - 1,
    }


def recover_observed_symplectic_addresses(private_graph, dimension):
    """Recover a nondegenerate symplectic address labeling from private edges."""
    graph = [set(row) for row in private_graph]
    n = len(graph) - 1
    if n != (1 << dimension) - 1:
        return None

    columns = [0] * (n + 1)
    for v in range(1, n + 1):
        column = 0
        for u in graph[v]:
            if u <= 0 or u > n:
                return None
            column |= 1 << (u - 1)
        columns[v] = column

    basis_vertices = []
    basis_columns = []
    for v in range(1, n + 1):
        if _gf2_rank(basis_columns + [columns[v]], n) > len(basis_columns):
            basis_vertices.append(v)
            basis_columns.append(columns[v])
            if len(basis_columns) == dimension:
                break
    if len(basis_columns) != dimension:
        return None

    column_to_coordinate = {}
    for mask in range(1 << dimension):
        value = 0
        for i in range(dimension):
            if (mask >> i) & 1:
                value ^= basis_columns[i]
        if value in column_to_coordinate:
            return None
        column_to_coordinate[value] = mask

    addresses = [0] * (n + 1)
    for v in range(1, n + 1):
        if columns[v] not in column_to_coordinate:
            return None
        address = column_to_coordinate[columns[v]]
        if address == 0:
            return None
        addresses[v] = address
    if len(set(addresses[1:])) != n:
        return None

    form_rows = [0] * dimension
    for i, u in enumerate(basis_vertices):
        for j, v in enumerate(basis_vertices):
            if v in graph[u]:
                form_rows[i] |= 1 << j
    if _gf2_rank(form_rows, dimension) != dimension:
        return None
    for i in range(dimension):
        if (form_rows[i] >> i) & 1:
            return None
        for j in range(dimension):
            if ((form_rows[i] >> j) & 1) != ((form_rows[j] >> i) & 1):
                return None

    for u in range(1, n + 1):
        for v in range(u + 1, n + 1):
            if _form_value(form_rows, addresses[u], addresses[v]) != int(v in graph[u]):
                return None
    return tuple(addresses), tuple(form_rows)


def _verify_raw_vertex_map(source, target, mapping, diagnostics=False):
    source_adj = source["adjacency"]
    target_adj = target["adjacency"]
    source_colors = source["vertex_colors"]
    target_colors = target["vertex_colors"]
    if len(mapping) != len(source_adj) or len(target_adj) != len(source_adj):
        return (False, 'vertex count mismatch') if diagnostics else False
    if sorted(mapping) != list(range(len(mapping))):
        return (False, 'mapping is not a permutation') if diagnostics else False
    for v in range(len(mapping)):
        image = mapping[v]
        if source_colors[v] != target_colors[image]:
            return (False, f'color mismatch at source vertex {v}') if diagnostics else False
        mapped_neighbours = {mapping[u] for u in source_adj[v]}
        target_neighbours = set(target_adj[image])
        if mapped_neighbours != target_neighbours:
            missing = sorted(mapped_neighbours - target_neighbours)[:5]
            extra = sorted(target_neighbours - mapped_neighbours)[:5]
            return (False, f'adjacency mismatch at source {v}->target {image}; missing={missing}; extra={extra}') if diagnostics else False
    return (True, None) if diagnostics else True


def gold_cube_graph_transport(
        source_graph, target_graph, field_modulus=None,
        source_colors=None, target_colors=None, primitive_element=None,
        diagnostics=False, gold_exponent_index=1):
    """Attempt a complete Gold-power PointLine graph transporter.

    Returns a raw graph vertex map, two source automorphism generators, and
    the exact group order, only after complete adjacency/color verification.
    Unsupported inputs return None so the caller can safely use its exact
    general fallback.
    """
    def decline(reason):
        return {"error": reason} if diagnostics else None

    source = recover_pointline_coordinates(source_graph, source_colors)
    target = recover_pointline_coordinates(target_graph, target_colors)
    if source is None or target is None:
        return decline('raw PointLine coordinate recognition failed')
    if source["dimension"] != target["dimension"]:
        return decline('PointLine dimensions differ')
    dimension = source["dimension"]
    source_symplectic = recover_observed_symplectic_addresses(
        source["private_graph"], dimension)
    target_symplectic = recover_observed_symplectic_addresses(
        target["private_graph"], dimension)
    if source_symplectic is None or target_symplectic is None:
        return decline('private symplectic address recovery failed')
    source_addresses, source_form = source_symplectic
    target_addresses, target_form = target_symplectic

    vector_result = lift_pointline_quotient_transport(
        source_addresses, source_form,
        target_addresses, target_form, dimension,
        source["unary"], target["unary"],
        source["binary"], target["binary"])
    if vector_result is None:
        return decline('quotient/fiber vector transport declined')

    vertex_map = lift_pointline_vertex_map(
        vector_result["vector_map"],
        source["point_vertices"], target["point_vertices"],
        source["private_vertices"], target["private_vertices"],
        source["line_at_index"], target["line_at_index"],
        source["root_vertex"], target["root_vertex"])
    if vertex_map is None:
        return decline('vector-to-graph role lift failed')
    verified = _verify_raw_vertex_map(source, target, vertex_map, diagnostics=True)
    if not verified[0]:
        return decline('cross graph map failed full adjacency/color verification: ' + verified[1])

    source_quotient = vector_result["quotient_equivalence"]["source_quotient"]
    group = gold_cube_source_automorphism_generators(
        source_addresses, source_form, source_quotient, field_modulus,
        primitive_element=primitive_element,
        unary_values=source["unary"], binary_values=source["binary"],
        gold_exponent_index=gold_exponent_index)
    if group is None:
        return decline('complete Gold source group certification failed')

    graph_generators = []
    for vector_generator in group["generators"]:
        graph_generator = lift_pointline_vertex_map(
            vector_generator,
            source["point_vertices"], source["point_vertices"],
            source["private_vertices"], source["private_vertices"],
            source["line_at_index"], source["line_at_index"],
            source["root_vertex"], source["root_vertex"])
        if graph_generator is None or not _verify_raw_vertex_map(
                source, source, graph_generator):
            return decline('source group generator failed raw graph verification')
        graph_generators.append(tuple(graph_generator[i] for i in range(len(source_graph))))

    return {
        "isomorphic": True,
        "vertex_map": tuple(vertex_map[i] for i in range(len(source_graph))),
        "automorphism_generators": tuple(graph_generators),
        "automorphism_order": group["group_order"],
        "vector_map": vector_result["vector_map"],
        "gold_exponent_index": gold_exponent_index,
    }



def adaptive_pointline_graph_transport(
        source_graph, target_graph,
        source_colors=None, target_colors=None):
    """Exact raw-graph PointLine solver with per-input adaptive basis pruning.

    If either graph is not recognized as a PointLine graph, returns None so
    the outer general-graph solver can continue. If both are recognized, the
    adaptive linear search is complete: False is a certified non-isomorphism
    result for this PointLine pair.
    """
    from .adaptive_pointline_search import adaptive_exact_pointline_transport

    source = recover_pointline_coordinates(source_graph, source_colors)
    target = recover_pointline_coordinates(target_graph, target_colors)
    if source is None or target is None:
        return None
    if (source["dimension"] != target["dimension"] or
            source["root_color"] != target["root_color"]):
        return {
            "isomorphic": False,
            "reason": "PointLine dimensions or root colors differ",
            "stats": None,
        }

    dimension = source["dimension"]
    search = adaptive_exact_pointline_transport(
        source["unary"], target["unary"],
        source["binary"], target["binary"],
        dimension,
    )
    if not search["isomorphic"]:
        return {
            "isomorphic": False,
            "reason": "exhaustive adaptive PointLine search found no map",
            "stats": search["stats"],
        }

    vertex_map = lift_pointline_vertex_map(
        search["vector_map"],
        source["point_vertices"], target["point_vertices"],
        source["private_vertices"], target["private_vertices"],
        source["line_at_index"], target["line_at_index"],
        source["root_vertex"], target["root_vertex"])
    if vertex_map is None:
        raise RuntimeError("adaptive vector transporter failed graph-role lift")
    mapping = tuple(vertex_map[i] for i in range(len(source_graph)))
    if not _verify_raw_vertex_map(source, target, mapping):
        raise RuntimeError("adaptive transporter failed raw graph verification")

    graph_generators = []
    for vector_generator in search["automorphism_generators"]:
        graph_generator = lift_pointline_vertex_map(
            vector_generator,
            source["point_vertices"], source["point_vertices"],
            source["private_vertices"], source["private_vertices"],
            source["line_at_index"], source["line_at_index"],
            source["root_vertex"], source["root_vertex"])
        if graph_generator is None:
            raise RuntimeError("adaptive source generator failed graph-role lift")
        graph_generator = tuple(
            graph_generator[i] for i in range(len(source_graph)))
        if not _verify_raw_vertex_map(source, source, graph_generator):
            raise RuntimeError("adaptive source generator failed raw verification")
        graph_generators.append(graph_generator)

    return {
        "isomorphic": True,
        "vertex_map": mapping,
        "automorphism_generators": tuple(graph_generators),
        "automorphism_order": search["automorphism_order"],
        "search_stats": search["stats"],
    }



def quadratic_lagrangian_graph_transport(
        source_graph, target_graph,
        source_colors=None, target_colors=None):
    """Exact raw-graph transporter for the quadratic Lagrangian-fiber family.

    Returns None when the PointLine or quadratic-fiber certificate does not
    apply. A successful result includes a verified raw vertex map and the
    complete source automorphism group.
    """
    from .quadratic_lagrangian import (
        lift_quadratic_lagrangian_pointline_transport,
    )

    source = recover_pointline_coordinates(source_graph, source_colors)
    target = recover_pointline_coordinates(target_graph, target_colors)
    if source is None or target is None:
        return None
    if (source["dimension"] != target["dimension"] or
            source["root_color"] != target["root_color"]):
        return {
            "isomorphic": False,
            "reason": "PointLine dimensions or root colors differ",
        }

    dimension = source["dimension"]
    source_symplectic = recover_observed_symplectic_addresses(
        source["private_graph"], dimension)
    target_symplectic = recover_observed_symplectic_addresses(
        target["private_graph"], dimension)
    if source_symplectic is None or target_symplectic is None:
        return None
    source_addresses, source_form = source_symplectic
    target_addresses, target_form = target_symplectic

    result = lift_quadratic_lagrangian_pointline_transport(
        source_addresses, source_form,
        target_addresses, target_form, dimension,
        source["unary"], target["unary"],
        source["binary"], target["binary"])
    if result is None:
        return None

    vertex_map = lift_pointline_vertex_map(
        result["vector_map"],
        source["point_vertices"], target["point_vertices"],
        source["private_vertices"], target["private_vertices"],
        source["line_at_index"], target["line_at_index"],
        source["root_vertex"], target["root_vertex"])
    if vertex_map is None:
        raise RuntimeError("quadratic Lagrangian transporter failed graph-role lift")
    mapping = tuple(vertex_map[i] for i in range(len(source_graph)))
    if not _verify_raw_vertex_map(source, target, mapping):
        raise RuntimeError("quadratic Lagrangian transporter failed raw graph verification")

    graph_generators = []
    for vector_generator in result["source_generators"]:
        graph_generator = lift_pointline_vertex_map(
            vector_generator,
            source["point_vertices"], source["point_vertices"],
            source["private_vertices"], source["private_vertices"],
            source["line_at_index"], source["line_at_index"],
            source["root_vertex"], source["root_vertex"])
        if graph_generator is None:
            raise RuntimeError("quadratic Lagrangian source generator failed graph-role lift")
        graph_generator = tuple(
            graph_generator[i] for i in range(len(source_graph)))
        if not _verify_raw_vertex_map(source, source, graph_generator):
            raise RuntimeError("quadratic Lagrangian source generator failed raw verification")
        graph_generators.append(graph_generator)

    return {
        "isomorphic": True,
        "vertex_map": mapping,
        "automorphism_generators": tuple(graph_generators),
        "automorphism_order": result["automorphism_order"],
        "vector_map": result["vector_map"],
        "quotient_normal_form": result["source_normal_form"],
    }
