# Paired PointLine quotient transport

The module `gi_research/pointline_quotient_transport.py` composes the two
implemented stages:

1. `recover_additive_root_quotient` on the source and target symplectic
   address tables;
2. `recover_quadratic_linear_equivalence` on the resulting quotient truth
   tables.

A successful result contains the two quotient descriptors and invertible
binary matrices (A,B) satisfying
[
F_Q(z)=A(F_P(Bz))
quad	ext{for all }z\in\mathbb F_2^t.
]

## Correctness contract

Each quotient descriptor is returned only after the address bijection,
alternating nondegenerate form, additive-root subspace, Lagrangian property,
coset invariance, quotient permutation, and quadratic degree checks pass.
The Jacobian stage returns matrices only after exact invertibility and
full truth-table verification.

Therefore every successful result is a genuine quotient linear equivalence.
If either extraction or recovery declines, the wrapper returns `None` and
the caller must preserve its exact fallback.

Completeness is conditional: the two extracted quotient functions must be
linearly equivalent, and the source quotient must contain a rigid probe
triple. Under those conditions, the Jacobian completeness theorem applies.

## Complexity

Let (M=2^{2t}) be the number of physical PointLine vectors and
(q=2^t) the quotient size. Direct additive-root recovery takes
(O(M^2\operatorname{poly}(t))), while quotient Jacobian recovery takes
(O(q^4\operatorname{poly}(t))). For the Gold-cube PointLine family,
(n=\Theta(M^2)=\Theta(q^4)), so the combined quotient stage costs
(O(n\operatorname{polylog}n)).

## Integration boundary

This wrapper deliberately does not return a physical graph isomorphism.
It has not yet recovered the map between the two root fibers, solved the
linear fiber-offset equations, lifted the quotient equivalence to the
point/line/private-mate vertices, or generated and verified the complete
source automorphism group. Those steps are required before the Gold-cube
terminal can replace the exhaustive PointLine fallback.

## Regression

`experiments/test_pointline_quotient_transport.py` constructs two Gold-cube
address systems related by a nontrivial block-upper-triangular physical
linear map. It verifies the recovered quotient equivalence on every quotient
input in dimensions (t=3,5).
