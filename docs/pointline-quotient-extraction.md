# PointLine additive-root and quotient extraction

The module \`gi_research/pointline_quotient.py\` implements the middle stage
between a recovered symplectic address table and the quadratic quotient
truth table used by Jacobian recovery.

## Input contract

The caller supplies:

- \`addresses[x] = alpha(x)\` for every physical vector
  \(x\in\mathbb F_2^k\), including \`addresses[0] = 0\`;
- a nondegenerate alternating form on the address space, encoded by row
  bitmasks \`form_rows[i]\`;
- an even ambient dimension \(k=2t\).

When the address recovery returns values indexed by physical graph vertex IDs,
use \`compose_pointline_address_table(point_vertices, address_by_vertex)\` to
align them with the vector-mask order returned by PointLine coordinate
recovery. The zero-vector slot is ignored; all nonzero point IDs must be
distinct and map to a complete address permutation.

The address table must be a bijection of the full vector space. This is
consistent with the output of a successful symplectic-address recovery, but
this module does not itself recover addresses from a raw graph.

## Additive roots

Define
\[
R=\{h: \alpha(x+h)=\alpha(x)+\alpha(h)\text{ for every }x\}.
\]
The implementation checks every candidate \(h\ne0\) against every \(x\).
It then extracts a basis of the resulting set and verifies that the entire
root set equals the span of that basis. It requires \(\dim R=t\), and checks
that \(\alpha(R)\) is a totally isotropic \(t\)-space. Since the ambient form
is nondegenerate of dimension \(2t\), this is a Lagrangian subspace.

## Quotient truth table

Let \(r_1,\ldots,r_t\) be the extracted physical root basis. Extend it
deterministically to a basis
\[
r_1,\ldots,r_t,s_1,\ldots,s_t
\]
of the physical vector space. For a quotient coordinate
\(z=(z_1,\ldots,z_t)\), choose the representative
\(s(z)=\sum_i z_i s_i\), and define
\[
F(z)_i=\omega(\alpha(s(z)),\alpha(r_i)).
\]
The implementation verifies the root identity on every coset, checks that
the quotient table is a permutation, and checks algebraic degree at most two
using the Boolean Mobius transform.

For the Gold-cube model
\[
\alpha(u,\xi)=(u,\xi^3),\qquad
\omega((u,z),(v,w))=z\cdot v+w\cdot u,
\]
the root space is \(R=\{(u,0)\}\), and the quotient table is exactly
\(F(\xi)=\xi^3\).

## Complexity and limitation

With \(M=2^k\) physical vectors, the direct root scan costs
\(O(M^2\operatorname{poly}(k))\); the quotient table and coset checks cost
\(O(M\operatorname{poly}(k))\). This is polynomial in the explicit
PointLine address-table size.

This is not yet an end-to-end raw-graph terminal. The caller must still
recover the address table and form from the PointLine incidence structure,
then pass the quotient table to
\`recover_quadratic_linear_equivalence\`, solve the physical fiber-offset
equations, and verify the complete lifted transporter and source
automorphism group. If any check fails, the caller must decline and preserve
the exact general fallback.

## Regression

Run:

\`\`\`bash
python3 experiments/test_pointline_quotient.py
\`\`\`

The regression constructs the Gold-cube address map after a nontrivial
physical shear, then checks root dimension, coset invariance, quotient
permutation, and exact recovery of the \(x^3\) truth table in dimensions
\(t=3,5\). It also checks the bridge from physical point IDs to address order.
