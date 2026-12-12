# Radical route: orbit-Fourier compression and its exact gap

## Proposal

Represent a graph by its symmetric adjacency matrix `A` and let `S_n` act by simultaneous permutation conjugation. Instead of individualizing vertices, consider the orbit sum in the invariant ring

\[
\mathcal O_A(X)=\sum_{\pi\in S_n} X^{\operatorname{vec}(P_\pi A P_\pi^{-1})}.
\]

Two graphs are isomorphic exactly when their orbit sums are equal. This is an exact invariant, and it treats large automorphism groups without enumerating one representative per orbit. The proposed new direction is to compute a polynomial-size **orbit-Fourier sketch** of `O_A`, using a stabilizer chain and only those irreducible `S_n` representations whose matrix coefficients survive the current graph relations.

The hoped-for theorem would be that, for every graph, a polynomial number of irreducible blocks and polynomially many coefficients suffice to separate its `S_n` orbit. A representative and the full automorphism group would then be recovered by the same sketch after pinning one vertex at a time.

## Exact algebraic formulation

For each degree `d`, the degree-`d` part of the invariant ring decomposes into `S_n` isotypic blocks. Evaluating all blocks is equivalent to evaluating orbit sums of degree-`d` monomials. A stabilizer chain can multiply blocks and retain a coset instead of listing group elements. This gives a valid exact procedure when the retained block set is explicitly supplied.

The missing issue is not correctness of the orbit-sum invariant. It is the size and construction of a complete block set. The finite-group invariant theorem only says that some invariant separates two distinct finite orbits. It does not give a polynomial-size separating family for the representation of `S_n` on graph adjacency matrices.

## Why low-degree compression fails

A sketch restricted to monomials involving at most `k` vertices is a bounded-width local invariant. Its evaluations can be expressed through bounded-size homomorphism counts or fixed-dimensional WL data. CFI families give nonisomorphic graph pairs agreeing on every fixed-dimensional WL invariant. Therefore any proof that chooses a fixed `k`, or `k=O(1)`, cannot be complete.

Allowing `k=O(log n)` still gives a state space of size `n^{O(log n)}` in the worst case. A larger `k` can contain a complete invariant, but the number of orbit blocks and the cost of evaluating them become superpolynomial unless a new compression theorem is proved.

The Shrikhande graph and the `4 x 4` rook graph provide a small concrete obstruction to replacing the sketch by the adjacency algebra or a rank-three spectral block. They have the same strongly regular parameters and the same natural coherent-algebra intersection data, while they are not isomorphic.

## Large-group stress test

For `K_n` and the empty graph the orbit has one element, despite an automorphism group of order `n!`. Any valid sketch must compress the group action rather than enumerate the group, which is plausible. The harder test is a graph with a large alternating or symmetric composition factor and nontrivial residual constraints. In a Johnson action, the orbit coordinates are `k`-subsets and can have `2^{Theta(k)}` candidates. A block-selection rule that scans all candidates destroys polynomial time.

CFI graphs give the complementary stress test. They have structured local orbit data but a global parity obstruction. A sketch built only from bounded local blocks sees the same local data on the two parity choices. To be complete it must retain a global cycle-space or equivalent kernel constraint without enumerating a linear number of coordinates.

## Conditional lemma that would solve GI

Suppose there were a deterministic procedure `Sketch(A)` that, for every `n`-vertex graph, outputs at most `n^c` integer matrices, each of dimension at most `n^c` and bit length at most `n^c`, such that:

1. every output is invariant under `A -> P A P^T`,
2. two adjacency matrices have equal sketches if and only if they are in the same `S_n` orbit, and
3. a pinned version of the sketch is equivariant enough to recover a compatible vertex image in polynomially many matching steps.

Then testing equality of sketches would decide GI in polynomial time, and the pinned recovery would output an isomorphism. This lemma is a precise target for the orbit-Fourier route.

No proof of this lemma is known. Proving it would itself be a breakthrough equivalent in strength to the requested result.

## Failed shortcuts

- Replacing orbit sums by traces, characteristic polynomials, or powers of `A` is incomplete on cospectral and strongly regular graphs.
- Replacing the full group by a coherent algebra is incomplete because algebra equivalence can be strictly weaker than permutation equivalence.
- Using random evaluations gives a useful heuristic fingerprint, but a worst-case deterministic proof requires a hitting set for all graph orbit differences. Constructing such a polynomial-size hitting set is another separating-invariant problem.
- Computing a Reynolds average symbolically does not avoid the factorial cost. The coefficients can encode all labeled subgraph counts.

## Research conclusion

Orbit-Fourier compression is a genuinely different formulation of the general GI bottleneck. It supplies an exact invariant and a possible way to compress large automorphism groups, but the required polynomial-size complete block-selection theorem is unproved. It must not be merged as a polynomial algorithm. A future successful proof must explain how the selected blocks simultaneously defeat CFI parity, strongly regular collisions, and large Johnson/alternating actions while preserving an equivariant vertex-recovery procedure.
