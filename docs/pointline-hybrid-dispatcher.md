# Per-input PointLine hybrid dispatcher

\`gi_research/pointline_hybrid.py\` defines the ordered per-input control flow:
\[
\text{Gold raw-graph terminal}
\;\to\;
\text{optional partial symplectic terminal}
\;\to\;
\text{quadratic Lagrangian-fiber terminal}
\;\to\;
\text{adaptive exact PointLine fallback}.
\]

## API

\`\`\`python
result = solve_pointline_hybrid(
    source_graph,
    target_graph,
    field_modulus=None,
    partial_symplectic_terminal=partial_terminal,
    # quadratic_fiber_terminal=custom_terminal,  # optional override
    # exact_fallback=legacy_exact_solver,         # optional override
)
\`\`\`

The Gold terminal performs PointLine coordinate/address recovery and full
raw-graph verification. If \`field_modulus\` is omitted, it deterministically
discovers an irreducible degree-\(t\) binary polynomial and a primitive
element.

The quadratic Lagrangian-fiber terminal is implemented by default in
\`quadratic_lagrangian_graph_transport\`; a caller may override it. The
partial-symplectic terminal is an optional callback. If no exact fallback is
supplied, the dispatcher uses the executable
\`adaptive_pointline_graph_transport\`. A caller may override it with a wider
exact solver. If the fallback returns \`None\`, it means NOT_APPLICABLE and
control returns to the outer graph solver; a certified negative PointLine
decision is returned explicitly as \`{"isomorphic": false}\`. A declined
specialization is never interpreted as a non-isomorphism answer.

## Adaptive exact fallback

The adaptive search extends a fixed source basis and filters each target
basis image by its unary value, all pair values against the existing span,
and a complete unary/binary table check on the enlarged subspace. Every true
linear transporter survives, and every accepted leaf is fully verified.
All accepted cross maps are collected; composing the inverse of one
representative with the others gives generators for the complete source
automorphism group.

Let \(\rho_j(P,Q)\) be the maximum number of candidate extensions surviving
at depth \(j\), over the search nodes actually reached. The search has at most
\[
1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q)
\]
nodes, with \(\rho_j\le 2^k-2^j\). A conservative per-node work bound is
\(O(N^3\operatorname{poly}(k))\), where \(N=2^k-1\). Therefore
\[
T_{\rm adaptive}(P,Q)=
O\!\left(
N^3\operatorname{poly}(k)
\left[1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q)\right]
\right),
\]
and in the worst case
\(T_{\rm adaptive}=2^{O(k^2)}\operatorname{poly}(n)
=2^{O((\log n)^2)}\).

The implementation also reports the exact number of visited nodes:
\[
S(P,Q)=1+\sum_{j=1}^{k}\texttt{nodes\_by\_depth}[j].
\]
Consequently a direct measured per-input bound is
\[
T(P,Q)=O\!\left(N^3\operatorname{poly}(k)\,S(P,Q)\right).
\]
The branching-profile expression above is a closed-form upper bound on this
measured tree. For inputs with unique unary labels, every level has one
candidate, \(\rho_j=1\), and the search tree has only \(O(k)\) nodes. The
regression \`experiments/test_adaptive_pointline_search.py\` verifies this
pruning and also verifies complete \(GL(3,2)\) recovery on a fully symmetric
table.

## Matching worst-case bound

The replacement \(x^5\) family in
\`docs/gold-augmented-tight-bound.md\` declines the Gold and quadratic-fiber
certificates. On that family, the adaptive search has a subtree containing
\(|GL(t,2)|=2^{\Omega((\log n)^2)}\) nodes. Together with the upper bound,
the specified hybrid has
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}}.
\]

The Gold terminal gives \(O(n\operatorname{polylog}n)\) on certified
Gold-cube instances; the quadratic terminal gives a polynomial bound on its
recognized family; and the adaptive exact fallback improves inputs whose
branching profile is small. The full outer \`Graph/Compare\` driver is not yet
packaged as one executable Python entry point.
