# Adaptive exact PointLine search

The module \`gi_research/adaptive_pointline_search.py\` replaces the legacy
"enumerate every \(GL(k,2)\) element, then check the table" fallback with an
exact branch-and-bound search over partial linear maps.

## Search invariant

Fix an ordered source basis \(e_1,\ldots,e_k\). At depth \(j\), the search has
chosen linearly independent target images \(v_1,\ldots,v_j\), defining a
linear bijection
\[
f_j:\langle e_1,\ldots,e_j\rangle
\longrightarrow
\langle v_1,\ldots,v_j\rangle.
\]
A node is retained only if the complete unary and binary tables agree on
these two subspaces under \(f_j\).

To extend the node, the next source basis vector \(e_{j+1}\) is sent to each
target vector \(v\) outside the current target span. Cheap necessary filters
first compare its unary value and all pair values against the existing
source/target span. The algorithm then checks the complete tables on the
enlarged \(2^{j+1}\)-vector subspaces. Only fully consistent extensions are
recursed into.

## Correctness theorem

Every global linear transporter \(F\) restricts at depth \(j\) to a partial
map satisfying the complete subspace tables. Its next basis image \(F(e_{j+1})\)
therefore passes both the cheap filters and the complete extension check.
By induction, no true transporter is pruned.

Conversely, every leaf has chosen the images of a complete source basis, so
it defines a unique invertible linear map. The leaf check verifies every
unary entry and every unordered distinct nonzero binary entry. Thus every
returned leaf is a genuine PointLine transporter. The search enumerates the
complete cross-transporter set exactly.

If \(f_0\) is the first returned cross-map and \(f\) ranges over all returned
maps, then \(f_0^{-1}f\) ranges over the complete source automorphism group.
The implementation returns these maps as a (possibly redundant) generating
set and reports the exact group order.

## Per-input complexity bound

Let \(\rho_j(P,Q)\) be the maximum number of target extensions surviving the
complete subspace check at depth \(j\), over nodes actually reached. The
search tree has at most
\[
1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q)
\]
nodes, where
\[
0\le\rho_j(P,Q)\le 2^k-2^j.
\]
At each node, the implementation scans at most \(2^k-1\) target vectors,
uses the unary/pair filters, and performs complete subspace checks only on
surviving candidates. A conservative bound is
\(O(N^3\operatorname{poly}(k))\) work per node, where \(N=2^k-1\). Hence
\[
T_{\rm adaptive}(P,Q)=
O\!\left(
N^3\operatorname{poly}(k)
\left[1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q)\right]
\right).
\]
The implementation reports the exact visited-node count
\[
S(P,Q)=1+\sum_{j=1}^{k}\texttt{nodes\_by\_depth}[j].
\]
Therefore a directly measurable per-input bound is
\[
T(P,Q)=O\!\left(N^3\operatorname{poly}(k)\,S(P,Q)\right).
\]
The branching-profile expression is a closed-form upper bound on this
measured tree. For inputs with unique unary labels, every \(\rho_j=1\); the
search has \(O(k)\) nodes and \(O(kN^2\operatorname{poly}(k))\) work. This is
substantially smaller than \(2^{k^2}\) on such instances.

In the worst case \(\rho_j=2^k-2^j\), giving
\[
T_{\rm adaptive}(P,Q)
\le 2^{k^2+O(1)}\operatorname{poly}(N)
=2^{O((\log n)^2)}.
\]
The \(x^5\) hard family in
\`docs/gold-augmented-tight-bound.md\` contains a subtree of
\(|GL(t,2)|=2^{\Omega((\log n)^2)}\) locally consistent partial maps, so this
worst-case exponent is tight for the specified hybrid.

## Regression

Run:

\`\`\`bash
python3 experiments/test_adaptive_pointline_search.py
\`\`\`

The regression verifies:
- a uniquely colored instance has branching one at every level;
- the fully symmetric \(k=3\) table returns all \(168\) elements of
  \(GL(3,2)\) and a complete source-group generating set;
- a non-isomorphic unary table is rejected exactly.

The raw-graph wrapper
\`adaptive_pointline_graph_transport\` in \`gi_research/pointline_graph.py\`
recovers PointLine coordinates, runs this search, lifts the vector map to all
root/point/line/private-mate vertices, and verifies the complete raw adjacency
and color data.
