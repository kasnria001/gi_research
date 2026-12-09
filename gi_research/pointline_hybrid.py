"""Per-input dispatcher for certified PointLine fast paths.

The Gold-cube terminal is implemented in this repository. The optional
partial-symplectic and quadratic-fiber callbacks are supplied by the
corresponding exact terminals.
The adaptive exact PointLine fallback is provided by default; callers may
replace it with a wider exact solver. A declined specialization is never
treated as a negative isomorphism answer.
"""


def solve_pointline_hybrid(
        source_graph, target_graph, field_modulus=None, exact_fallback=None,
        partial_symplectic_terminal=None, quadratic_fiber_terminal=None,
        source_colors=None, target_colors=None, primitive_element=None):
    """Run Gold, partial symplectic, quadratic fiber, then exact fallback.

    Specialized callbacks return a complete verified result or None.
    The exact fallback returns a complete result; None means NOT_APPLICABLE
    so an outer general-graph solver can continue. A certified negative
    PointLine decision must be returned as {"isomorphic": False}, not None.
    """
    used_adaptive_default = exact_fallback is None
    if used_adaptive_default:
        from .pointline_graph import adaptive_pointline_graph_transport
        exact_fallback = adaptive_pointline_graph_transport
    if not callable(exact_fallback):
        raise TypeError("exact_fallback must be a callable exact solver")

    from .pointline_graph import gold_cube_graph_transport

    gold = gold_cube_graph_transport(
        source_graph, target_graph, field_modulus,
        source_colors=source_colors,
        target_colors=target_colors,
        primitive_element=primitive_element,
    )
    if gold is not None:
        return {"method": "gold-cube", "result": gold}

    if partial_symplectic_terminal is not None:
        if not callable(partial_symplectic_terminal):
            raise TypeError("partial_symplectic_terminal must be callable or None")
        partial = partial_symplectic_terminal(
            source_graph, target_graph,
            source_colors=source_colors,
            target_colors=target_colors,
        )
        if partial is not None:
            return {"method": "partial-symplectic-component",
                    "result": partial}

    if quadratic_fiber_terminal is None:
        from .pointline_graph import quadratic_lagrangian_graph_transport
        quadratic_fiber_terminal = quadratic_lagrangian_graph_transport
    if not callable(quadratic_fiber_terminal):
        raise TypeError("quadratic_fiber_terminal must be callable or None")
        quadratic = quadratic_fiber_terminal(
            source_graph, target_graph,
            source_colors=source_colors,
            target_colors=target_colors,
        )
        if quadratic is not None:
            return {"method": "quadratic-lagrangian-fiber",
                    "result": quadratic}

    exact = exact_fallback(
        source_graph, target_graph,
        source_colors=source_colors,
        target_colors=target_colors,
    )
    if exact is None:
        return None
    method = "adaptive-pointline" if used_adaptive_default else "exact-fallback"
    return {"method": method, "result": exact}
