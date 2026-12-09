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


def _symplectic_pair(form_rows, left, right):
    value = 0
    for i, row in enumerate(form_rows):
        if (left >> i) & 1:
            value ^= (row & right).bit_count() & 1
    return value


def recover_additive_root_quotient(addresses, form_rows, dimension):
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

    # The complete root set must be exactly the span of its basis.
    root_span = _span_table(root_basis)
    if set(roots) != set(root_span[1:]):
        return None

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

    # The pairing must be constant on every physical coset of R.
    for qmask, representative in enumerate(quotient_representatives):
        base_value = quotient_table[qmask]
        for rmask, root_vector in enumerate(root_span):
            if addresses[representative ^ root_vector] == (
                    addresses[representative] ^ addresses[root_vector]):
                candidate = 0
                address = addresses[representative ^ root_vector]
                for i, root_address in enumerate(root_address_basis):
                    candidate |= (_symplectic_pair(
                        form_rows, address, root_address) << i)
                if candidate != base_value:
                    return None
            else:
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
    if not point_vertices or point_vertices[0] not in (None, 0):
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
