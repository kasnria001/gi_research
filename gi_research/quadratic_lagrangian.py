"""Exact normal-form recognition for quadratic Lagrangian-fiber permutations.

The recognized family has quotient normal form
    sigma(a,z) = (a, z + a*M*z),
where M is multiplication by a primitive element of F_(2^s), s=t-1.
The module recovers this form from a truth table, classifies every linear
equivalence pair, and lifts the compact stabilizer generators through the
PointLine additive-root fibers.
"""

from .pointline_quotient import (
    _rank, _span_table, _symplectic_pair, recover_additive_root_quotient,
)
from .pointline_fiber_lift import (
    _apply_columns, _apply_matrix_rows, _inverse_matrix_columns,
    _transpose_columns, solve_linear_fiber_offset,
)


def _apply(columns, value):
    result = 0
    bit = 0
    while value:
        if value & 1:
            result ^= columns[bit]
        value >>= 1
        bit += 1
    return result


def _compose(left, right):
    return tuple(_apply(left, column) for column in right)


def _inverse(columns, dimension):
    return _inverse_matrix_columns(columns, dimension)


def _poly_degree(poly):
    return poly.bit_length() - 1


def _poly_mod(value, modulus):
    degree = _poly_degree(modulus)
    while value and _poly_degree(value) >= degree:
        value ^= modulus << (_poly_degree(value) - degree)
    return value


def _poly_mul_mod(left, right, modulus):
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
        if left & (1 << _poly_degree(modulus)):
            left ^= modulus
    return _poly_mod(result, modulus)


def _poly_pow_mod(base, exponent, modulus):
    result = 1
    while exponent:
        if exponent & 1:
            result = _poly_mul_mod(result, base, modulus)
        base = _poly_mul_mod(base, base, modulus)
        exponent >>= 1
    return result


def _prime_divisors(value):
    result = set()
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            result.add(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        result.add(value)
    return result


def _is_primitive_polynomial(poly, degree):
    if _poly_degree(poly) != degree or not (poly & 1):
        return False
    order = (1 << degree) - 1
    x = 2
    if _poly_pow_mod(x, order, poly) != 1:
        return False
    if any(_poly_pow_mod(x, order // p, poly) == 1
           for p in _prime_divisors(order)):
        return False
    # For a degree-s polynomial, x having order 2^s-1 forces the quotient
    # ring to be a field, hence the polynomial is irreducible and primitive.
    return True


def _coordinates_in_basis(columns, value, ambient_dimension):
    """Coordinates of value in an independent (possibly rectangular) basis."""
    count = len(columns)
    rows = []
    for bit in range(ambient_dimension):
        coefficients = sum(
            ((columns[j] >> bit) & 1) << j for j in range(count))
        rows.append(coefficients | (((value >> bit) & 1) << count))
    pivot_row = 0
    pivots = []
    for col in range(count):
        pivot = next((r for r in range(pivot_row, ambient_dimension)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            return None
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for r in range(ambient_dimension):
            if r != pivot_row and ((rows[r] >> col) & 1):
                rows[r] ^= rows[pivot_row]
        pivots.append(col)
        pivot_row += 1
    if any((row & ((1 << count) - 1)) == 0 and
           ((row >> count) & 1) for row in rows):
        return None
    result = 0
    for r, col in enumerate(pivots):
        if (rows[r] >> count) & 1:
            result |= 1 << col
    return result


def _matrix_from_basis_images(images):
    return tuple(images)


def _matrix_apply_on_subspace(m_values, value, basis):
    coordinates = _coords(basis, value, len(basis) + 1)
    if coordinates is None:
        return None
    out = 0
    for i, image in enumerate(m_values):
        if (coordinates >> i) & 1:
            out ^= image
    return out


def _companion_apply(value, poly, degree):
    # Multiplication by X modulo the primitive polynomial.
    shifted = value << 1
    if shifted & (1 << degree):
        shifted ^= poly
    return shifted


def recognize_quadratic_lagrangian_fiber(table, dimension):
    """Return canonical data for sigma(a,z)=(a,z+a*M*z), or None.

    The table is a permutation of F_2^dimension fixing zero. The recognized
    polar profile has a hyperplane H on which polar rank is one (away from
    zero) and outside H polar rank is dimension-1. The induced operator on H
    must have a primitive irreducible minimal polynomial of degree dimension-1.
    """
    t = dimension
    s = t - 1
    size = 1 << t
    if t < 3 or len(table) != size or table[0] != 0:
        return None
    if any(not isinstance(v, int) or v < 0 or v >= size for v in table):
        return None
    if len(set(table)) != size:
        return None

    def beta(x, y):
        return table[x ^ y] ^ table[x] ^ table[y]

    low = []
    for x in range(size):
        columns = [beta(x, 1 << j) for j in range(t)]
        rank = _rank(columns, t)
        if rank <= 1:
            low.append(x)
        elif rank != s:
            return None
    if len(low) != (1 << s):
        return None

    h_basis = []
    for value in low:
        if _rank(h_basis + [value], t) > len(h_basis):
            h_basis.append(value)
    if len(h_basis) != s:
        return None
    h_span = _span_table(h_basis)
    if set(low) != set(h_span):
        return None
    for x in h_span:
        for y in h_span:
            if beta(x, y) != 0 or table[x ^ y] != (table[x] ^ table[y]):
                return None

    e = next(x for x in range(1, size) if x not in set(h_span))
    domain_basis = (e,) + tuple(h_basis)
    image_basis = (table[e],) + tuple(table[h] for h in h_basis)
    if _rank(domain_basis, t) != t or _rank(image_basis, t) != t:
        return None
    domain_inverse = _inverse(domain_basis, t)
    if domain_inverse is None:
        return None
    linear_part = _compose(image_basis, domain_inverse)
    linear_inverse = _inverse(linear_part, t)
    if linear_inverse is None:
        return None

    def m_apply(value):
        return _apply(linear_inverse, beta(e, value))

    m_basis_images = tuple(m_apply(h) for h in h_basis)
    if any(value not in set(h_span) for value in m_basis_images):
        return None
    if _rank(m_basis_images, t) != s:
        return None

    cyclic_basis = None
    primitive_poly = None
    for vector in h_span[1:]:
        orbit = [vector]
        for _ in range(1, s):
            orbit.append(m_apply(orbit[-1]))
        if _rank(orbit, t) != s:
            continue
        next_value = m_apply(orbit[-1])
        coefficients = _coordinates_in_basis(tuple(orbit), next_value, t)
        if coefficients is None:
            continue
        candidate_poly = (1 << s) | coefficients
        if _is_primitive_polynomial(candidate_poly, s):
            cyclic_basis = tuple(orbit)
            primitive_poly = candidate_poly
            break
    if cyclic_basis is None:
        return None

    canonical_basis = (e,) + cyclic_basis
    canonical_inverse = _inverse(canonical_basis, t)
    if canonical_inverse is None:
        return None
    for x in range(size):
        coordinates = _apply(canonical_inverse, x)
        a = coordinates & 1
        z = coordinates >> 1
        canonical_z = z ^ (_companion_apply(z, primitive_poly, s) if a else 0)
        canonical_value = a | (canonical_z << 1)
        if _apply(linear_part, _apply(canonical_basis, canonical_value)) != table[x]:
            return None

    return {
        "dimension": t,
        "fiber_dimension": s,
        "primitive_polynomial": primitive_poly,
        "basis": canonical_basis,
        "basis_inverse": canonical_inverse,
        "output_linear": linear_part,
        "output_linear_inverse": linear_inverse,
        "low_rank_hyperplane_basis": tuple(h_basis),
    }


def _multiply_m(value, poly, primitive_poly, degree):
    result = 0
    power = value
    for i in range(degree):
        if (poly >> i) & 1:
            result ^= power
        power = _companion_apply(power, primitive_poly, degree)
    return result


def _quotient_pair(w, d_polynomial, primitive_poly, s):
    t = s + 1
    d_columns = tuple(
        _multiply_m(1 << i, d_polynomial, primitive_poly, s)
        for i in range(s)
    )
    m_w = _companion_apply(w, primitive_poly, s)

    def apply_b(value):
        a, z = value & 1, value >> 1
        dz = _apply(d_columns, z)
        return a | (((w if a else 0) ^ dz) << 1)

    def apply_c(value):
        a, z = value & 1, value >> 1
        dz = _apply(d_columns, z)
        return a | ((((w ^ m_w) if a else 0) ^ dz) << 1)

    b_columns = tuple(apply_b(1 << i) for i in range(t))
    c_columns = tuple(apply_c(1 << i) for i in range(t))
    if _rank(b_columns, t) != t or _rank(c_columns, t) != t:
        return None
    return c_columns, b_columns


def _canonical_cross_pair(source_normal, target_normal, w=0, d_polynomial=1):
    s = source_normal["fiber_dimension"]
    t = s + 1
    if source_normal["primitive_polynomial"] != target_normal["primitive_polynomial"]:
        return None
    pair = _quotient_pair(
        w, d_polynomial, source_normal["primitive_polynomial"], s)
    if pair is None:
        return None
    c_columns, b0_columns = pair
    b0_inverse = _inverse(b0_columns, t)
    if b0_inverse is None:
        return None

    # F_source = Ls o sigma o Ps^{-1}, F_target = Lt o sigma o Pt^{-1}.
    # If C sigma = sigma B0, then F_target = A F_source(B x), where
    # A=Lt C Ls^{-1}, B=Ps B0^{-1} Pt^{-1}.
    output_map = _compose(
        target_normal["output_linear"],
        _compose(c_columns, source_normal["output_linear_inverse"]))
    input_map = _compose(
        source_normal["basis"],
        _compose(b0_inverse, target_normal["basis_inverse"]))
    return output_map, input_map


def _find_canonical_cross_pair(source_normal, target_normal):
    """Find the exact canonical sigma transporter between two normal forms."""
    s = source_normal["fiber_dimension"]
    t = s + 1
    primitive_poly = source_normal["primitive_polynomial"]
    if primitive_poly != target_normal["primitive_polynomial"]:
        return None

    from .quadratic_jacobian import _verify_quadratic_equivalence

    # The normal forms are F=L o sigma o P^{-1}. Construct sigma directly
    # from the recovered primitive polynomial.
    def sigma_value(x):
        a = x & 1
        z = x >> 1
        return a | ((z ^ (_companion_apply(z, primitive_poly, s)
                          if a else 0)) << 1)

    source_values = tuple(
        _apply(source_normal["output_linear"],
               _apply(source_normal["basis"],
                      sigma_value(_apply(source_normal["basis_inverse"], x))))
        for x in range(1 << t)
    )
    target_values = tuple(
        _apply(target_normal["output_linear"],
               _apply(target_normal["basis"],
                      sigma_value(_apply(target_normal["basis_inverse"], x))))
        for x in range(1 << t)
    )

    for w in range(1 << s):
        for d_polynomial in range(1, 1 << s):
            pair = _quotient_pair(w, d_polynomial, primitive_poly, s)
            if pair is None:
                continue
            c_columns, b0_columns = pair
            b0_inverse = _inverse(b0_columns, t)
            if b0_inverse is None:
                continue
            output_map = _compose(
                target_normal["output_linear"],
                _compose(
                    target_normal["basis"],
                    _compose(
                        c_columns,
                        _compose(
                            source_normal["basis_inverse"],
                            source_normal["output_linear_inverse"]))))
            input_map = _compose(
                source_normal["basis"],
                _compose(b0_inverse, target_normal["basis_inverse"]))
            if _verify_quadratic_equivalence(
                    source_values, target_values,
                    output_map, input_map, t):
                return output_map, input_map, pair
    return None


def _map_physical_coordinates(
        source_quotient, target_quotient,
        source_normal, target_normal,
        output_map, input_map, epsilon=0, canonical_pair=None):
    t = source_quotient["quotient_dimension"]
    q = 1 << t
    size = 1 << (2 * t)
    source_m = source_quotient["fiber_offset"]["M_rows"]
    target_m = target_quotient["fiber_offset"]["M_rows"]
    inverse_output = _inverse(output_map, t)
    inverse_input = _inverse(input_map, t)
    if inverse_output is None or inverse_input is None:
        return None
    root_map = _transpose_columns(inverse_output, t)
    quotient_map = inverse_input

    epsilon_vector = 0
    epsilon_functional = 0
    if epsilon:
        if canonical_pair is None:
            return None
        c_columns, _ = canonical_pair
        c_inverse = _inverse(c_columns, t)
        if c_inverse is None:
            return None
        c_inverse_transpose = _transpose_columns(c_inverse, t)
        canonical_e = 1
        epsilon_canonical = _apply_columns(c_inverse_transpose, canonical_e)
        # Transform the canonical input coordinate z_0=P_s^{-1}z and
        # canonical root dual through the observed source/target bases.
        target_l_inverse_transpose = _transpose_columns(
            target_normal["output_linear_inverse"], t)
        target_basis_inverse_transpose = _transpose_columns(
            target_normal["basis_inverse"], t)
        epsilon_vector = _apply_columns(
            target_l_inverse_transpose,
            _apply_columns(target_basis_inverse_transpose,
                           epsilon_canonical))
        # The scalar is the first bit of P_s^{-1} z.
        epsilon_functional = sum(
            ((source_normal["basis_inverse"][j] & 1) << j)
            for j in range(t))

    source_basis = (
        source_quotient["root_basis"] +
        source_quotient["complement_basis"])
    target_basis = (
        target_quotient["root_basis"] +
        target_quotient["complement_basis"])
    source_table = _span_table(source_basis)
    target_table = _span_table(target_basis)
    source_coordinate = {value: mask for mask, value in enumerate(source_table)}
    if len(source_coordinate) != size:
        return None

    mapping = [0] * size
    for physical in range(size):
        coordinates = source_coordinate[physical]
        a = coordinates & (q - 1)
        z = coordinates >> t
        a ^= _apply_matrix_rows(source_m, z)
        a_target = _apply_columns(root_map, a)
        z_target = _apply_columns(quotient_map, z)
        if epsilon:
            scalar = (epsilon_functional & z).bit_count() & 1
            if scalar:
                a_target ^= epsilon_vector
        a_target ^= _apply_matrix_rows(target_m, z_target)
        target_coordinates = a_target | (z_target << t)
        if target_coordinates >= size:
            return None
        mapping[physical] = target_table[target_coordinates]
    if sorted(mapping) != list(range(size)):
        return None
    if any(mapping[x ^ y] != (mapping[x] ^ mapping[y])
           for x in range(size) for y in range(x, size)):
        return None
    return tuple(mapping)


def lift_quadratic_lagrangian_pointline_transport(
        source_addresses, source_form_rows,
        target_addresses, target_form_rows, ambient_dimension,
        source_unary, target_unary, source_binary, target_binary,
        diagnostics=False):
    """Return exact vector transporter and compact source generators, or None."""
    def decline(reason):
        return {"error": reason} if diagnostics else None
    source_q = recover_additive_root_quotient(
        source_addresses, source_form_rows, ambient_dimension,
        root_method="exhaustive")
    target_q = recover_additive_root_quotient(
        target_addresses, target_form_rows, ambient_dimension,
        root_method="exhaustive")
    if source_q is None or target_q is None:
        return decline('quotient extraction')
    if source_q["quotient_dimension"] != target_q["quotient_dimension"]:
        return decline('quotient dimensions')

    t = source_q["quotient_dimension"]
    source_normal = recognize_quadratic_lagrangian_fiber(
        source_q["quotient_table"], t)
    target_normal = recognize_quadratic_lagrangian_fiber(
        target_q["quotient_table"], t)
    if source_normal is None or target_normal is None:
        return decline('normal-form recognition')
    if source_normal["primitive_polynomial"] != target_normal["primitive_polynomial"]:
        return decline('primitive polynomial mismatch')

    source_fiber = solve_linear_fiber_offset(
        source_addresses, source_form_rows, source_q)
    target_fiber = solve_linear_fiber_offset(
        target_addresses, target_form_rows, target_q)
    if source_fiber is None or target_fiber is None:
        return decline('fiber offset')
    source_q["fiber_offset"] = source_fiber
    target_q["fiber_offset"] = target_fiber

    canonical_transport = _find_canonical_cross_pair(
        source_normal, target_normal)
    if canonical_transport is None:
        return decline('canonical normal-form transporter')
    output_map, input_map, _ = canonical_transport
    mapping = _map_physical_coordinates(
        source_q, target_q, source_normal, target_normal,
        output_map, input_map)
    if mapping is None:
        return decline('cross-instance physical map')

    size = len(mapping)
    if (len(source_unary) != size or len(target_unary) != size or
            len(source_binary) != size or len(target_binary) != size):
        return decline('table lengths')
    if any(source_unary[x] != target_unary[mapping[x]]
           for x in range(size)):
        return decline('cross unary table')
    for x in range(size):
        if len(source_binary[x]) != size or len(target_binary[x]) != size:
            return decline('binary row lengths')
        for y in range(x + 1, size):
            if source_binary[x][y] != target_binary[mapping[x]][mapping[y]]:
                return decline(f'cross binary table at ({x},{y}) -> ({mapping[x]},{mapping[y]}): {source_binary[x][y]} != {target_binary[mapping[x]][mapping[y]]}')

    # Quotient stabilizer generators: s translations w, primitive D=M,
    # and the extra one-bit Lagrangian fiber kernel epsilon.
    s = t - 1
    primitive_poly = source_normal["primitive_polynomial"]
    generator_specs = [(1 << i, 1, 0) for i in range(s)]
    generator_specs.append((0, 2, 0))
    generator_specs.append((0, 1, 1))
    source_generators = []
    for generator_index, (w, d_poly, epsilon) in enumerate(generator_specs):
        canonical_pair = _quotient_pair(w, d_poly, primitive_poly, s)
        if canonical_pair is None:
            return decline('source generator quotient pair')
        c_gen, b_gen = canonical_pair
        b_gen_inverse = _inverse(b_gen, t)
        if b_gen_inverse is None:
            return decline('source generator input inverse')
        a_gen = _compose(
            source_normal["output_linear"],
            _compose(
                source_normal["basis"],
                _compose(
                    c_gen,
                    _compose(
                        source_normal["basis_inverse"],
                        source_normal["output_linear_inverse"]))))
        b_obs = _compose(
            source_normal["basis"],
            _compose(b_gen_inverse, source_normal["basis_inverse"]))
        gen_map = _map_physical_coordinates(
            source_q, source_q, source_normal, source_normal,
            a_gen, b_obs, epsilon=epsilon, canonical_pair=canonical_pair)
        if gen_map is None:
            return decline('source generator physical lift')
        if any(source_unary[x] != source_unary[gen_map[x]]
               for x in range(size)):
            return decline('source generator unary table')
        for x in range(size):
            for y in range(x + 1, size):
                if source_binary[x][y] != source_binary[gen_map[x]][gen_map[y]]:
                    return decline(f'source generator binary table at generator {generator_index}')
        source_generators.append(gen_map)

    return {
        "vector_map": mapping,
        "source_generators": tuple(source_generators),
        "automorphism_order": (1 << t) * ((1 << s) - 1),
        "source_quotient": source_q,
        "target_quotient": target_q,
        "source_normal_form": source_normal,
        "target_normal_form": target_normal,
    }
