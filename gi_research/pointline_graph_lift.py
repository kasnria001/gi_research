"""Lift a verified PointLine vector permutation to raw graph vertex IDs."""


def lift_pointline_vertex_map(
        vector_map,
        source_point_vertices, target_point_vertices,
        source_private_vertices, target_private_vertices,
        source_line_at_index, target_line_at_index,
        source_root_vertex, target_root_vertex):
    """Return a complete role-preserving graph vertex map, or None.

    Point/private arrays are indexed by vector masks; slot zero is ignored.
    Each line table maps every unordered pair of distinct nonzero vector
    masks to its unique physical line-vertex ID.
    """
    size = len(vector_map)
    if (len(source_point_vertices) != size or
            len(target_point_vertices) != size or
            len(source_private_vertices) != size or
            len(target_private_vertices) != size):
        return None
    if sorted(vector_map) != list(range(size)) or vector_map[0] != 0:
        return None

    vertex_map = {source_root_vertex: target_root_vertex}
    source_points = set()
    target_points = set()
    source_private = set()
    target_private = set()

    for x in range(1, size):
        sp = source_point_vertices[x]
        tp = target_point_vertices[vector_map[x]]
        sv = source_private_vertices[x]
        tv = target_private_vertices[vector_map[x]]
        if None in (sp, tp, sv, tv):
            return None
        if sp in source_points or sv in source_private:
            return None
        if tp in target_points or tv in target_private:
            return None
        source_points.add(sp)
        target_points.add(tp)
        source_private.add(sv)
        target_private.add(tv)
        vertex_map[sp] = tp
        vertex_map[sv] = tv

    if (source_points & source_private or target_points & target_private or
            source_root_vertex in source_points | source_private or
            target_root_vertex in target_points | target_private):
        return None

    line_map = {}
    for pair, source_line in source_line_at_index.items():
        if len(pair) != 2:
            return None
        x, y = tuple(pair)
        if x <= 0 or y <= 0 or x >= size or y >= size or x == y:
            return None
        target_pair = tuple(sorted((vector_map[x], vector_map[y])))
        target_line = target_line_at_index.get(target_pair)
        if target_line is None:
            return None
        previous = line_map.get(source_line)
        if previous is not None and previous != target_line:
            return None
        line_map[source_line] = target_line

    if len(line_map) != len(set(source_line_at_index.values())):
        return None
    if len(set(line_map.values())) != len(line_map):
        return None
    vertex_map.update(line_map)

    source_vertices = (
        {source_root_vertex} | source_points | source_private |
        set(source_line_at_index.values())
    )
    target_vertices = (
        {target_root_vertex} | target_points | target_private |
        set(target_line_at_index.values())
    )
    if len(vertex_map) != len(source_vertices):
        return None
    if set(vertex_map) != source_vertices:
        return None
    if set(vertex_map.values()) != target_vertices:
        return None
    if len(target_vertices) != len(source_vertices):
        return None
    return vertex_map
