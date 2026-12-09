"""Recover the quadratic quotient induced by a PointLine symplectic address.

The input address table is indexed by the recovered physical vector space
F_2^k. It maps every physical vector x to a vector alpha[x] in a k-dimensional
symplectic space. The module finds the largest additive-root subspace R,
checks that alpha(R) is Lagrangian, and forms the quotient map
F_2^k/R -> alpha(R)^* from symplectic pairings.

This module deliberately stops at quotient extraction. It does not perform
the physical PointLine graph recognition or the full transporter lift.
"""

from .quadratic_jacobian import _rank, _is_quadratic_table


def _apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def _extend_basis(basis, dimension):
    result = list(basis)
    for value in range(1, 1 << dimension):
        if _rank(result + [value], dimension) > len(result):
            result.append(value)
        if len(result) == dimension:
            return tuple(result)
    return None


def _span_table(columns):
    table = [0] * (1 << len(columns))
    for mask in range(1, len(table)):
        bit = (mask & -mask).bit_length() - 1
        table[mask] = table[mask ^ (1 << bit)] ^ columns[bit]
    return table


def _nullspace_basis(equations, dimension):
    """Return a basis for the homogeneous GF(2) nullspace."""
    rows = list(equations)
    pivots = []
    pivot_row = 0
    for col in range(dimension):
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
    if any(row == 0 for row in rows):
        pass
    free = [col for col in range(dimension) if col not in pivots]
    basis = []
    for free_col in free:
        vector = 1 << free_col
        for row_index, pivot_col in enumerate(pivots):
            if (rows[row_index] >> free_col) & 1:
                vector |= 1 << pivot_col
        basis.append(vector)
    return tuple(basis)


def _quadratic_polar_radical(table, dimension):
    """Find all h with D_h table constant, using the polar bilinear form."""
    if not _is_quadratic_table(table, dimension) or table[0] != 0:
        return None
    basis = [1 << i for i in range(dimension)]
    polar_columns = []
    for h in basis:
        row_values = []
        for x in basis:
            row_values.append(
                table[h ^ x] ^ table[h] ^ table[x] ^ table[0])
        polar_columns.append(tuple(row_values))

    equations = []
    for input_basis_index in range(dimension):
        for output_bit in range(dimension):
            row = 0
            for h_index in range(dimension):
                if (polar_columns[h_index][input_basis_index] >> output_bit) & 1:
                    row |= 1 << h_index
            equations.append(row)
    radical_basis = _nullspace_basis(equations, dimension)

    # Independently check the radical property on every input point.
    size = 1 << dimension
    for h in radical_basis:
        ah = table[h]
        if any(table[x ^ h] != (table[x] ^ ah) for x in range(size)):
            return None
    return radical_basis


def _symplectic_pair(form_rows, left, right):
    value = 0
    for i, row in enumerate(form_rows):
        if (left >> i) & 1:
            value ^= (row & right).bit_count() & 1
    return value


def recover_additive_root_quotient(addresses, form_rows, dimension,
                                   root_method="polar"):
    """Return a verified quotient descriptor, or None if unsupported.

    addresses[x] is alpha(x), for every physical vector x in F_2^dimension.
    form_rows encodes the nondegenerate alternating form in address
    coordinates: form_rows[i] is the bit mask of row i.

    The returned dictionary contains:
      root_basis: basis of the additive-root subspace in physical coordinates;
      complement_basis: a complementary basis of the physical quotient;
      root_address_basis: alpha(root_basis[i]);
      quotient_table: t-bit output values indexed by quotient coordinates;
      quotient_dimension: t = dimension/2.

    Complexity is O(2^(2k) poly(k)) with the direct root test, where k is
    dimension. Every algebraic property used to build the quotient is checked.
    """
    size = 1 << dimension
    if dimension < 2 or dimension % 2 or len(addresses) != size:
        return None
    if len(form_rows) != dimension or addresses[0] != 0:
        return None
    if any(value < 0 or value >= size for value in addresses):
        return None
    if sorted(addresses) != list(range(size)):
        return None

    # Verify the advertised form is alternating and nondegenerate.
    for i in range(dimension):
        if (form_rows[i] >> i) & 1:
            return None
        for j in range(dimension):
            if ((form_rows[i] >> j) & 1) != ((form_rows[j] >> i) & 1):
                return None
    if _rank(tuple(form_rows), dimension) != dimension:
        return None

    if root_method == "exhaustive":
        roots = []
        for h in range(1, size):
            ah = addresses[h]
            if all(addresses[x ^ h] == (addresses[x] ^ ah)
                   for x in range(size)):
                roots.append(h)
        root_basis = []
        for h in roots:
            if _rank(root_basis + [h], dimension) > len(root_basis):
                root_basis.append(h)
        root_dimension = len(root_basis)
        if root_dimension * 2 != dimension:
            return None
        root_span = _span_table(root_basis)
        if set(roots) != set(root_span[1:]):
            return None
    elif root_method == "polar":
        # For a quadratic address map, additive roots are the radical of
        # its bilinear polar map. Recover that radical without testing every
        # shift against every input.
        radical_basis = _quadratic_polar_radical(addresses, dimension)
        if radical_basis is None:
            return None
        radical_span = _span_table(radical_basis)
        # Preserve the legacy canonical basis order for downstream normal forms.
        root_basis = []
        for h in sorted(radical_span[1:]):
            if _rank(root_basis + [h], dimension) > len(root_basis):
                root_basis.append(h)
        root_dimension = len(root_basis)
        if root_dimension * 2 != dimension:
            return None
        root_span = _span_table(root_basis)
    else:
        raise ValueError("root_method must be 'polar' or 'exhaustive'")

    root_address_basis = tuple(addresses[h] for h in root_basis)
    if _rank(root_address_basis, dimension) != root_dimension:
        return None
    for i in range(root_dimension):
        for j in range(root_dimension):
            if _symplectic_pair(
                    form_rows, root_address_basis[i],
                    root_address_basis[j]):
                return None

    full_basis = _extend_basis(root_basis, dimension)
    if full_basis is None or len(full_basis) != dimension:
        return None
    complement_basis = full_basis[root_dimension:]
    quotient_representatives = _span_table(complement_basis)

    quotient_table = []
    for representative in quotient_representatives:
        address = addresses[representative]
        output = 0
        for i, root_address in enumerate(root_address_basis):
            output |= (_symplectic_pair(
                form_rows, address, root_address) << i)
        quotient_table.append(output)

    quotient_size = 1 << root_dimension
    if len(set(quotient_table)) != quotient_size:
        return None
    if quotient_table[0] != 0:
        return None

    # Verify the affine-root identity on every coset. There are exactly
    # 2^k physical vectors in total, so this is linear in the table size.
    for representative in quotient_representatives:
        base_address = addresses[representative]
        for root_vector in root_span:
            if addresses[representative ^ root_vector] != (
                    base_address ^ addresses[root_vector]):
                return None

    if not _is_quadratic_table(quotient_table, root_dimension):
        return None

    return {
        "root_basis": tuple(root_basis),
        "complement_basis": tuple(complement_basis),
        "root_address_basis": root_address_basis,
        "quotient_table": tuple(quotient_table),
        "quotient_dimension": root_dimension,
        "ambient_dimension": dimension,
    }


def compose_pointline_address_table(point_vertices, address_by_vertex):
    """Compose PointLine vector labels with observed addresses on point IDs.

    point_vertices[x] is the physical point-vertex identifier for nonzero
    vector x; entry zero is ignored. address_by_vertex maps those physical
    point-vertex identifiers to their recovered symplectic address masks.
    """
    if not point_vertices:
        return None
    size = len(point_vertices)
    if size < 4 or size & (size - 1):
        return None
    addresses = [0] * size
    seen_vertices = set()
    for vector in range(1, size):
        vertex = point_vertices[vector]
        if vertex is None or vertex in seen_vertices:
            return None
        seen_vertices.add(vertex)
        if vertex not in address_by_vertex:
            return None
        addresses[vector] = address_by_vertex[vertex]
    if sorted(addresses) != list(range(size)):
        return None
    return tuple(addresses)
