# Per-input PointLine hybrid dispatcher

\`gi_research/pointline_hybrid.py\` defines the ordered per-input control flow:
\[
\text{Gold raw-graph terminal}
\;\to\;
\text{optional partial symplectic terminal}
\;\to\;
\text{optional quadratic-fiber terminal}
\;\to\;
\text{mandatory exact fallback}.
\]

## API

\`\`\`python
result = solve_pointline_hybrid(
    source_graph,
    target_graph,
    exact_fallback=legacy_exact_solver,  # optional override; adaptive fallback is default
    field_modulus=None,
    partial_symplectic_terminal=partial_terminal,
    quadratic_fiber_terminal=quadratic_terminal,
)
\`\`\`

The Gold terminal performs its own PointLine coordinate/address recovery and
full raw-graph verification. If \`field_modulus\` is omitted, it discovers an
irreducible degree-\(t\) binary polynomial deterministically and finds a
primitive element.

The partial-symplectic and quadratic-fiber terminals are optional callbacks. It must return a
complete verified transporter/group result or \`None\`. The exact fallback is
mandatory and must decide every remaining general instance. No declined
specialization is interpreted as a non-isomorphism answer.

## Per-input complexity

Let \(G(P,Q)\), \(P(P,Q)\), and \(Q(P,Q)\) denote successful Gold,
partial-symplectic, and quadratic-fiber certifications respectively. The running time decomposes as
\[
T(P,Q)=T_G(P,Q)
+\mathbf1_{\{\neg G\}}\left(
T_P(P,Q)+\mathbf1_{\{\neg P\}}\left(
T_Q(P,Q)+\mathbf1_{\{\neg Q\}}T_E(P,Q)
\right)\right).
\]
For a certified Gold input, \(T_G=O(n\operatorname{polylog}n)\). The
quadratic-fiber terminal is polynomial on its recognized family. The exact
fallback retains the \(2^{O((\log n)^2)}\) bound.

The replacement \(x^5\) hard family in
\`docs/gold-augmented-tight-bound.md\` declines both algebraic fast paths and
forces the legacy exact fallback. Hence the specified hybrid has a tight
worst-case bound \(2^{\Theta((\log n)^2)}\), despite its polynomial
per-input bound on Gold-cube instances.

## Integration boundary

The repository contains the Gold raw-graph terminal and this dispatcher.
The quadratic-fiber callback and the legacy exact general solver must be
provided by the caller; the complete outer \`Graph/Compare\` driver is not
yet packaged as one executable Python entry point. The mathematical bound
applies to the frozen callback order and exact fallback specified in the
PointLine algorithm documents.
