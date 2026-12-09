"""Compose additive-root quotient extraction with quadratic Jacobian recovery."""

from .pointline_quotient import recover_additive_root_quotient
from .quadratic_jacobian import recover_quadratic_linear_equivalence


def recover_pointline_quotient_equivalence(
        source_addresses, source_form_rows,
        target_addresses, target_form_rows, ambient_dimension):
    """Recover a quotient-level linear equivalence between two PointLines.

    Returns a dictionary containing both verified quotient descriptors and
    invertible matrices A,B such that F_target(x)=A(F_source(B(x))).
    Returns None if either side fails the certified quotient preconditions
    or if the quotient Jacobian terminal declines.

    This is not yet a physical PointLine transporter: the root-fiber map and
    its offset still need to be recovered and the full unary/binary PointLine
    tables must be verified by the caller.
    """
    source = recover_additive_root_quotient(
        source_addresses, source_form_rows, ambient_dimension)
    if source is None:
        return None
    target = recover_additive_root_quotient(
        target_addresses, target_form_rows, ambient_dimension)
    if target is None:
        return None
    if source["quotient_dimension"] != target["quotient_dimension"]:
        return None

    dimension = source["quotient_dimension"]
    equivalence = recover_quadratic_linear_equivalence(
        source["quotient_table"], target["quotient_table"], dimension)
    if equivalence is None:
        return None
    a_columns, b_columns, source_probe, target_probe = equivalence
    return {
        "source_quotient": source,
        "target_quotient": target,
        "output_map_columns": a_columns,
        "input_map_columns": b_columns,
        "source_probe": source_probe,
        "target_probe": target_probe,
    }
