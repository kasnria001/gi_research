"""Lift a certified quotient equivalence through PointLine root fibers.

This module solves the linear fiber-offset equations and constructs a linear
map on the physical vector coordinates. It verifies the complete private
binary relation table before returning. It does not yet map raw graph vertex
IDs or return the complete source automorphism group.
"""

from .pointline_quotient import _symplectic_pair, _span_table
from .pointline_quotient_transport import recover_pointline_quotient_equivalence


def _solve_affine(equations, variable_count):
    rows = list(equations)
    pivots = []
    pivot_row = 0
    for col in range(variable_count):
        pivot = next((r for r in range(pivot_row, len(rows))
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for r in range(len(rows)):
            if r != pivot_row and ((rows[r] >> col) & 1):
                rows[r] ^= rows[pivot_row]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    mask = (1 << variable_count) - 1
    if any((row & mask) == 0 and ((row >> variable_count) & 1)
           for row in rows):
        return None
    solution = 0
    for r, col in enumerate(pivots):
        if (rows[r] >> variable_count) & 1:
            solution |= 1 << col
    return solution


def _solve_dual_vectors(form_rows, lagrangian_basis):
    k = len(form_rows)
    t = len(lagrangian_basis)
    duals = []
    for j in range(t):
        equations = []
        for i, left in enumerate(lagrangian_basis):
            row = 0
            for bit in range(k):
                if _symplectic_pair(form_rows, left, 1 << bit):
                    row |= 1 << bit
            equations.append(row | ((int(i == j)) << k))
        solution = _solve_affine(equations, k)
        if solution is None:
            return None
        duals.append(solution)

    # Replace the duals by an isotropic dual complement. In characteristic
    # two, adding l_i to d_j changes omega(d_i,d_j) by the symmetric
    # coefficient c_ij + c_ji.
    adjusted = list(duals)
    for i in range(t):
        for j in range(i + 1, t):
            if _symplectic_pair(form_rows, adjusted[i], adjusted[j]):
                adjusted[j] ^= lagrangian_basis[i]
    for i in range(t):
        for j in range(t):
            if _symplectic_pair(form_rows, adjusted[i], adjusted[j]):
                return None
            if _symplectic_pair(
                    form_rows, lagrangian_basis[i], adjusted[j]) != int(i == j):
                return None
    return tuple(adjusted)


def solve_linear_fiber_offset(addresses, form_rows, quotient):
    """Solve gamma(z)+M z = H F(z), with H symmetric.

    Returns M as a tuple of row bitmasks and H as a tuple of row bitmasks,
    or None if the fiber equations have no solution.
    """
    root_basis = quotient["root_basis"]
    complement_basis = quotient["complement_basis"]
    lagrangian_basis = quotient["root_address_basis"]
    t = quotient["quotient_dimension"]
    k = quotient["ambient_dimension"]
    dual_basis = _solve_dual_vectors(form_rows, lagrangian_basis)
    if dual_basis is None:
        return None

    representatives = _span_table(complement_basis)
    f_table = quotient["quotient_table"]
    if len(representatives) != len(f_table):
        return None

    symmetric_pairs = [(i, j) for i in range(t) for j in range(i, t)]
    h_index = {pair: t * t + index
               for index, pair in enumerate(symmetric_pairs)}
    variable_count = t * t + len(symmetric_pairs)
    equations = []

    for z, representative in enumerate(representatives):
        address = addresses[representative]
        gamma = 0
        f_value = 0
        for i in range(t):
            gamma |= (_symplectic_pair(
                form_rows, address, dual_basis[i]) << i)
            f_value |= (_symplectic_pair(
                form_rows, address, lagrangian_basis[i]) << i)
        if f_value != f_table[z]:
            return None

        for i in range(t):
            row = 0
            for j in range(t):
                if (z >> j) & 1:
                    row ^= 1 << (i * t + j)
            for j in range(t):
                if (f_value >> j) & 1:
                    pair = (i, j) if i <= j else (j, i)
                    row ^= 1 << h_index[pair]
            equations.append(row | (((gamma >> i) & 1) << variable_count))

    solution = _solve_affine(equations, variable_count)
    if solution is None:
        return None

    m_rows = []
    for i in range(t):
        row = 0
        for j in range(t):
            if (solution >> (i * t + j)) & 1:
                row |= 1 << j
        m_rows.append(row)

    h_rows = [0] * t
    for (i, j), index in h_index.items():
        if (solution >> index) & 1:
            h_rows[i] |= 1 << j
            h_rows[j] |= 1 << i

    # Independently verify every fiber equation.
    for z, representative in enumerate(representatives):
        address = addresses[representative]
        gamma = sum((_symplectic_pair(
            form_rows, address, dual_basis[i]) << i)
            for i in range(t))
        f_value = f_table[z]
        lhs = gamma
        for i in range(t):
            if (m_rows[i] & z).bit_count() & 1:
                lhs ^= 1 << i
        rhs = 0
        for i in range(t):
            if (h_rows[i] & f_value).bit_count() & 1:
                rhs |= 1 << i
        if lhs != rhs:
            return None

    return {
        "M_rows": tuple(m_rows),
        "H_rows": tuple(h_rows),
        "dual_address_basis": dual_basis,
    }


def _apply_matrix_rows(rows, value):
    result = 0
    for i, row in enumerate(rows):
        result |= ((row & value).bit_count() & 1) << i
    return result


def _inverse_matrix_columns(columns, dimension):
    rows = []
    for i in range(dimension):
        left = sum(((columns[j] >> i) & 1) << j
                   for j in range(dimension))
        rows.append(left | (1 << (dimension + i)))
    for col in range(dimension):
        pivot = next((r for r in range(col, dimension)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            return None
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(dimension):
            if r != col and ((rows[r] >> col) & 1):
                rows[r] ^= rows[col]
    inverse_columns = []
    for j in range(dimension):
        value = 0
        for i in range(dimension):
            if (rows[i] >> (dimension + j)) & 1:
                value |= 1 << i
        inverse_columns.append(value)
    return tuple(inverse_columns)


def _transpose_columns(columns, dimension):
    return tuple(
        sum(((columns[i] >> j) & 1) << i for i in range(dimension))
        for j in range(dimension)
    )


def _matrix_columns_from_rows(rows, dimension):
    return tuple(
        sum(((rows[i] >> j) & 1) << i for i in range(dimension))
        for j in range(dimension)
    )


def _apply_columns(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def _paired_coordinate_map(source_quotient, target_quotient,
                           output_map_columns, input_map_columns):
    t = source_quotient["quotient_dimension"]
    source_m = source_quotient["fiber_offset"]["M_rows"]
    target_m = target_quotient["fiber_offset"]["M_rows"]

    # Standard quotient transport is (a,z) -> (A^{-T} a, B^{-1} z).
    inverse_a = _inverse_matrix_columns(output_map_columns, t)
    inverse_b = _inverse_matrix_columns(input_map_columns, t)
    if inverse_a is None or inverse_b is None:
        return None
    inverse_a_transpose = _transpose_columns(inverse_a, t)
    root_map = inverse_a_transpose
    quotient_map = inverse_b

    source_basis = source_quotient["root_basis"] + source_quotient["complement_basis"]
    target_basis = target_quotient["root_basis"] + target_quotient["complement_basis"]
    source_basis_table = _span_table(source_basis)
    target_basis_table = _span_table(target_basis)

    # T = N_target^{-1} T_standard N_source, with N_M(a,z)=(a+Mz,z).
    mapping = [0] * (1 << (2 * t))
    for x in range(len(mapping)):
        source_coordinates = next(
            (mask for mask, vector in enumerate(source_basis_table)
             if vector == x), None)
        if source_coordinates is None:
            return None
        a = source_coordinates & ((1 << t) - 1)
        z = source_coordinates >> t
        a ^= _apply_matrix_rows(source_m, z)
        a_target = _apply_columns(root_map, a)
        z_target = _apply_columns(quotient_map, z)
        a_target ^= _apply_matrix_rows(target_m, z_target)
        target_coordinates = a_target | (z_target << t)
        if target_coordinates >= len(target_basis_table):
            return None
        mapping[x] = target_basis_table[target_coordinates]
    if sorted(mapping) != list(range(len(mapping))):
        return None
    return tuple(mapping)


def lift_pointline_quotient_transport(
        source_addresses, source_form_rows,
        target_addresses, target_form_rows, ambient_dimension,
        source_unary, target_unary, source_binary, target_binary):
    """Return a verified physical vector map, or None.

    Unary tables have one entry per vector, including zero. Binary tables are
    square symmetric tables indexed by vector masks. This routine verifies
    every unary entry and every unordered distinct pair before returning.
    """
    result = recover_pointline_quotient_equivalence(
        source_addresses, source_form_rows,
        target_addresses, target_form_rows, ambient_dimension)
    if result is None:
        return None

    source_q = result["source_quotient"]
    target_q = result["target_quotient"]
    source_fiber = solve_linear_fiber_offset(
        source_addresses, source_form_rows, source_q)
    target_fiber = solve_linear_fiber_offset(
        target_addresses, target_form_rows, target_q)
    if source_fiber is None or target_fiber is None:
        return None
    source_q["fiber_offset"] = source_fiber
    target_q["fiber_offset"] = target_fiber

    mapping = _paired_coordinate_map(
        source_q, target_q,
        result["output_map_columns"], result["input_map_columns"])
    if mapping is None:
        return None

    size = len(mapping)
    if (len(source_unary) != size or len(target_unary) != size or
            len(source_binary) != size or len(target_binary) != size):
        return None
    if any(source_unary[x] != target_unary[mapping[x]]
           for x in range(size)):
        return None
    for x in range(size):
        if len(source_binary[x]) != size or len(target_binary[x]) != size:
            return None
        for y in range(x + 1, size):
            if source_binary[x][y] != target_binary[mapping[x]][mapping[y]]:
                return None

    return {
        "vector_map": mapping,
        "quotient_equivalence": result,
        "source_fiber_offset": source_fiber,
        "target_fiber_offset": target_fiber,
    }
