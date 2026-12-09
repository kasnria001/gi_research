"""Deterministic Jacobian recovery for quadratic Gold-equivalent maps.

The public entry point is recover_quadratic_linear_equivalence. It accepts
two truth tables over F_2, represented as integer vectors, and either returns
a verified pair of invertible linear maps (A, B) satisfying G = A o F o B,
or returns None.

This is a research terminal, not a general graph-isomorphism solver. It is
complete for linearly equivalent quadratic maps whenever the source has a
rigid probe triple. The caller must still perform the physical PointLine
lift and verify its complete transporter and automorphism generators.
"""

def _rank(vectors, dimension):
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


def _apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def _matrix_columns_from_variables(solution, dimension, offset):
    columns = []
    for j in range(dimension):
        value = 0
        for i in range(dimension):
            if (solution >> (offset + i * dimension + j)) & 1:
                value |= 1 << i
        columns.append(value)
    return tuple(columns)


def _inverse_columns(columns, dimension):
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
    inverse = []
    for j in range(dimension):
        value = 0
        for i in range(dimension):
            if (rows[i] >> (dimension + j)) & 1:
                value |= 1 << i
        inverse.append(value)
    return tuple(inverse)


def _rref_unique_solution(equations, variable_count):
    rows = list(equations)
    pivot_columns = []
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
        pivot_columns.append(col)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    coefficient_mask = (1 << variable_count) - 1
    if any((row & coefficient_mask) == 0 and
           ((row >> variable_count) & 1) for row in rows):
        return None
    if len(pivot_columns) != variable_count:
        return None
    solution = 0
    for r, col in enumerate(pivot_columns):
        if (rows[r] >> variable_count) & 1:
            solution |= 1 << col
    return solution


def _jacobian_columns(table, point, dimension):
    return tuple(
        table[point ^ (1 << j)] ^ table[point] ^
        table[1 << j] ^ table[0]
        for j in range(dimension)
    )


def _rows_from_columns(columns, dimension):
    return [
        [((columns[j] >> i) & 1) for j in range(dimension)]
        for i in range(dimension)
    ]


def _independent_triples(dimension):
    size = 1 << dimension
    for a in range(1, size):
        for b in range(1, size):
            if b == a or _rank((a, b), dimension) != 2:
                continue
            for c in range(1, size):
                if _rank((a, b, c), dimension) == 3:
                    yield (a, b, c)


def _jacobian_equations(source, target, dimension, source_probe,
                        target_probe):
    variable_count = 2 * dimension * dimension
    equations = []

    def xvar(i, j):
        return i * dimension + j

    def yvar(i, j):
        return dimension * dimension + i * dimension + j

    for v, w in zip(target_probe, source_probe):
        j_target = _rows_from_columns(
            _jacobian_columns(target, v, dimension), dimension)
        j_source = _rows_from_columns(
            _jacobian_columns(source, w, dimension), dimension)

        for i in range(dimension):
            for j in range(dimension):
                row = 0
                for h in range(dimension):
                    if j_target[h][j]:
                        row ^= 1 << xvar(i, h)
                for h in range(dimension):
                    if j_source[i][h]:
                        row ^= 1 << yvar(h, j)
                equations.append(row)

        for i in range(dimension):
            row = 0
            for j in range(dimension):
                if (v >> j) & 1:
                    row ^= 1 << yvar(i, j)
            equations.append(row | (((w >> i) & 1) << variable_count))
    return equations


def _verify_quadratic_equivalence(source, target, a_columns, b_columns,
                                  dimension):
    """Verify two quadratic maps using only the degree-2 interpolation set.

    A vector-valued Boolean polynomial of degree at most two is determined
    by its values at 0, e_i, and e_i+e_j. This takes O(t^2) evaluations rather
    than scanning all 2**t truth-table entries.
    """
    zero = 0
    if target[zero] != _apply(a_columns, source[_apply(b_columns, zero)]):
        return False
    basis = [1 << i for i in range(dimension)]
    for e in basis:
        if target[e] != _apply(
                a_columns, source[_apply(b_columns, e)]):
            return False
    for i in range(dimension):
        for j in range(i + 1, dimension):
            x = basis[i] ^ basis[j]
            if target[x] != _apply(
                    a_columns, source[_apply(b_columns, x)]):
                return False
    return True


def _solve_probe_system(source, target, dimension, source_probe,
                        target_probe):
    variables = 2 * dimension * dimension
    solution = _rref_unique_solution(
        _jacobian_equations(source, target, dimension,
                            source_probe, target_probe),
        variables)
    if solution is None:
        return None
    x_columns = _matrix_columns_from_variables(solution, dimension, 0)
    y_columns = _matrix_columns_from_variables(
        solution, dimension, dimension * dimension)
    a_columns = _inverse_columns(x_columns, dimension)
    if a_columns is None or _rank(y_columns, dimension) != dimension:
        return None

    if not _verify_quadratic_equivalence(
            source, target, a_columns, y_columns, dimension):
        return None
    return a_columns, y_columns


def _is_quadratic_table(table, dimension):
    """Check algebraic degree at most two using the Boolean Mobius transform."""
    size = 1 << dimension
    for output_bit in range(dimension):
        coefficients = [
            (table[x] >> output_bit) & 1 for x in range(size)
        ]
        for bit in range(dimension):
            step = 1 << bit
            for mask in range(size):
                if mask & step:
                    coefficients[mask] ^= coefficients[mask ^ step]
        if any(coefficients[mask] for mask in range(size)
               if mask.bit_count() > 2):
            return False
    return True


def recover_quadratic_linear_equivalence(source, target, dimension):
    """Return (A_columns, B_columns, source_probe, target_probe), or None.

    Tables must have length 2**dimension, values in the same dimension,
    zero constant term, and represent quadratic maps. The routine verifies
    every returned map on the full table. It is complete when a rigid
    source triple exists: the first such triple is found by deterministic
    lexicographic search, and every target triple is then considered.
    """
    size = 1 << dimension
    if dimension < 3 or len(source) != size or len(target) != size:
        return None
    if source[0] != 0 or target[0] != 0:
        return None
    if any(value < 0 or value >= size
           for value in tuple(source) + tuple(target)):
        return None
    if (not _is_quadratic_table(source, dimension) or
            not _is_quadratic_table(target, dimension)):
        return None

    source_probe = None
    for triple in _independent_triples(dimension):
        equations = _jacobian_equations(
            source, source, dimension, triple, triple)
        if _rref_unique_solution(equations, 2 * dimension * dimension) is not None:
            source_probe = triple
            break
    if source_probe is None:
        return None

    for target_probe in _independent_triples(dimension):
        result = _solve_probe_system(
            source, target, dimension, source_probe, target_probe)
        if result is not None:
            a_columns, b_columns = result
            return a_columns, b_columns, source_probe, target_probe
    return None
