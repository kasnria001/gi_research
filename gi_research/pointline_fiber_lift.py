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


def _gf_mul(a, b, dimension, modulus):
    out = 0
    top = 1 << dimension
    mask = top - 1
    while b:
        if b & 1:
            out ^= a
        b >>= 1
        a <<= 1
        if a & top:
            a ^= modulus
        a &= mask
    return out


def _gf_pow(a, exponent, dimension, modulus):
    out = 1
    while exponent:
        if exponent & 1:
            out = _gf_mul(out, a, dimension, modulus)
        a = _gf_mul(a, a, dimension, modulus)
        exponent >>= 1
    return out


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


def _primitive_field_element(dimension, modulus, requested=None):
    order = (1 << dimension) - 1
    candidates = [requested] if requested is not None else range(2, 1 << dimension)
    for candidate in candidates:
        if candidate is None or candidate <= 0 or candidate >= (1 << dimension):
            continue
        if _gf_pow(candidate, order, dimension, modulus) != 1:
            continue
        if all(_gf_pow(candidate, order // p, dimension, modulus) != 1
               for p in _prime_divisors(order)):
            return candidate
    return None


def _field_linear_columns(multiplier, dimension, modulus):
    return tuple(
        _gf_mul(multiplier, 1 << i, dimension, modulus)
        for i in range(dimension)
    )


def _field_frobenius_columns(dimension, modulus):
    return tuple(
        _gf_mul(1 << i, 1 << i, dimension, modulus)
        for i in range(dimension)
    )


def gold_cube_source_automorphism_generators(
        addresses, form_rows, quotient, field_modulus=None,
        primitive_element=None, unary_values=None, binary_values=None,
        diagnostics=False, gold_exponent_index=1):
    """Construct the complete two-generator Gold-power source vector group.

    The quotient is canonicalized to x^(2^i+1), where i=gold_exponent_index
    and gcd(i,t)=1. The field modulus defines F_(2^t), the fiber equations
    must be solvable, and the final exact table checks must pass. The Gold
    EL-equivalence classification gives group order t*(2^t-1).
    """
    from .quadratic_jacobian import recover_quadratic_linear_equivalence

    def decline(reason):
        return {"error": reason} if diagnostics else None

    t = quotient["quotient_dimension"]
    k = quotient["ambient_dimension"]
    if k != 2 * t or t < 3 or t % 2 == 0:
        return decline('dimension precondition')
    q = 1 << t
    size = 1 << k
    from math import gcd
    if (gold_exponent_index < 1 or gold_exponent_index >= t or
            gcd(gold_exponent_index, t) != 1):
        return decline('Gold exponent index must be coprime to field degree')
    if field_modulus is None:
        field_modulus = find_irreducible_binary_polynomial(t)
    if (len(addresses) != size or field_modulus is None or
            field_modulus <= 0 or field_modulus.bit_length() != t + 1):
        return decline('field/address size precondition')

    def field_trace(value):
        total = 0
        current = value
        for _ in range(t):
            total ^= current
            current = _gf_mul(current, current, t, field_modulus)
        if total not in (0, 1):
            return None
        return total

    trace_rows = [
        sum(field_trace(_gf_mul(1 << i, 1 << j, t, field_modulus)) << j
            for j in range(t))
        for i in range(t)
    ]
    trace_columns = tuple(
        sum(((trace_rows[i] >> j) & 1) << i for i in range(t))
        for j in range(t)
    )
    gold_exponent = (1 << gold_exponent_index) + 1
    standard = tuple(
        _apply_columns(
            trace_columns, _gf_pow(x, gold_exponent, t, field_modulus))
        for x in range(q)
    )
    if len(set(standard)) != q:
        return decline('trace-coordinate Gold power is not a permutation')
    canonical = recover_quadratic_linear_equivalence(
        quotient["quotient_table"], standard, t)
    if canonical is None:
        return decline('quotient is not rigidly linearly equivalent to requested Gold power')
    output_columns, input_columns, _, _ = canonical

    fiber = solve_linear_fiber_offset(addresses, form_rows, quotient)
    if fiber is None:
        return decline('fiber offset system inconsistent')
    m_rows = fiber["M_rows"]

    alpha = _primitive_field_element(
        t, field_modulus, primitive_element)
    if alpha is None:
        return decline('no primitive field element')
    alpha_inverse_exponent = _gf_pow(
        alpha, ((1 << t) - 1) - gold_exponent, t, field_modulus)

    # Standard Gold-power generators on (u,xi):
    # (u,xi)->(alpha^-(2^i+1) u, alpha xi), and (u,xi)->(u^2,xi^2).
    root_mul = _field_linear_columns(alpha_inverse_exponent, t, field_modulus)
    quotient_mul = _field_linear_columns(alpha, t, field_modulus)
    frobenius = _field_frobenius_columns(t, field_modulus)
    standard_generators = []
    for root_columns, quotient_columns in (
            (root_mul, quotient_mul), (frobenius, frobenius)):
        columns = list(root_columns)
        columns.extend(value << t for value in quotient_columns)
        standard_generators.append(tuple(columns))

    inverse_output = _inverse_matrix_columns(output_columns, t)
    inverse_input = _inverse_matrix_columns(input_columns, t)
    if inverse_output is None or inverse_input is None:
        return decline('canonicalizer matrix singular')
    canonical_root = _transpose_columns(inverse_output, t)  # A^{-T}
    canonical_quotient = inverse_input  # B^{-1}
    inverse_canonical_root = _transpose_columns(output_columns, t)  # A^T
    inverse_canonical_quotient = input_columns  # B

    physical_basis = quotient["root_basis"] + quotient["complement_basis"]
    basis_table = _span_table(physical_basis)
    coordinate_of = {value: mask for mask, value in enumerate(basis_table)}
    if len(coordinate_of) != size:
        return decline('physical basis is not a basis')

    generators = []
    for generator_index, standard_columns in enumerate(standard_generators):
        image = [0] * size
        for physical in range(size):
            coordinates = coordinate_of[physical]
            a = coordinates & (q - 1)
            z = coordinates >> t
            a ^= _apply_matrix_rows(m_rows, z)

            a0 = _apply_columns(canonical_root, a)
            z0 = _apply_columns(canonical_quotient, z)
            # Apply the block-diagonal standard generator without mixing blocks.
            root_out = _apply_columns(standard_columns[:t], a0)
            quotient_out = _apply_columns(
                tuple(value >> t for value in standard_columns[t:]), z0)

            a1 = _apply_columns(inverse_canonical_root, root_out)
            z1 = _apply_columns(inverse_canonical_quotient, quotient_out)
            a1 ^= _apply_matrix_rows(m_rows, z1)
            target_coordinates = a1 | (z1 << t)
            if target_coordinates >= size:
                return decline('conjugated coordinate out of range')
            image[physical] = basis_table[target_coordinates]

        if sorted(image) != list(range(size)) or image[0] != 0:
            return decline('generator is not a permutation')
        if any(image[x ^ y] != (image[x] ^ image[y])
               for x in range(size) for y in range(x, size)):
            return decline('generator is not additive')
        if unary_values is not None:
            if len(unary_values) != size or any(
                    unary_values[x] != unary_values[image[x]]
                    for x in range(size)):
                return None
        if binary_values is not None:
            if len(binary_values) != size:
                return None
            for x in range(size):
                if len(binary_values[x]) != size:
                    return None
                for y in range(x + 1, size):
                    if binary_values[x][y] != binary_values[image[x]][image[y]]:
                        return decline(f'generator {generator_index} fails supplied binary table')
        else:
            for x in range(size):
                for y in range(x + 1, size):
                    if _symplectic_pair(
                            form_rows, addresses[x], addresses[y]) != _symplectic_pair(
                                form_rows, addresses[image[x]], addresses[image[y]]):
                        return decline('generator fails symplectic private relation')
        generators.append(tuple(image))

    return {
        "generators": tuple(generators),
        "group_order": t * ((1 << t) - 1),
        "gold_exponent_index": gold_exponent_index,
        "gold_exponent": gold_exponent,
        "canonicalizer_output": output_columns,
        "canonicalizer_input": input_columns,
        "fiber_offset": fiber,
    }


def _poly_mod(value, modulus):
    degree = modulus.bit_length() - 1
    while value.bit_length() - 1 >= degree:
        value ^= modulus << (value.bit_length() - 1 - degree)
    return value


def _poly_mul_mod(left, right, modulus, degree):
    out = 0
    top = 1 << degree
    while right:
        if right & 1:
            out ^= left
        right >>= 1
        left <<= 1
        if left & top:
            left ^= modulus
    return out & (top - 1)


def _poly_pow_mod(base, exponent, modulus, degree):
    out = 1
    while exponent:
        if exponent & 1:
            out = _poly_mul_mod(out, base, modulus, degree)
        base = _poly_mul_mod(base, base, modulus, degree)
        exponent >>= 1
    return out


def _poly_gcd(left, right):
    while right:
        degree = right.bit_length() - 1
        while left and left.bit_length() - 1 >= degree:
            left ^= right << (left.bit_length() - 1 - degree)
        left, right = right, left
    return left


def _prime_divisors_of_integer(value):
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


def find_irreducible_binary_polynomial(degree):
    """Find the lexicographically first monic irreducible polynomial of degree t.

    Uses Rabin's deterministic irreducibility criterion. The returned integer
    encodes polynomial coefficients as bits, including the leading term.
    """
    if degree < 1:
        return None
    x = 0b10
    for modulus in range((1 << degree) | 1, 1 << (degree + 1), 2):
        if modulus.bit_length() != degree + 1:
            continue
        if _poly_pow_mod(x, 1 << degree, modulus, degree) != _poly_mod(
                x, modulus):
            continue
        irreducible = True
        for prime in _prime_divisors_of_integer(degree):
            power = _poly_pow_mod(
                x, 1 << (degree // prime), modulus, degree)
            if _poly_gcd(power ^ x, modulus) != 1:
                irreducible = False
                break
        if irreducible:
            return modulus
    return None
