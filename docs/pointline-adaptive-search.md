# Adaptive exact PointLine search

The module \`gi_research/adaptive_pointline_search.py\` replaces the legacy
"enumerate every \(GL(k,2)\) element, then check the table" fallback with an
exact branch-and-bound search over partial linear maps.

## Search invariant

At each node, let \(W\) and \(W'\) be the current source and target
subspaces, with the established linear map \(f:W\to W'\). For every vector
\(d\notin W\), define its exact extension signature
\[
s_W(d)=\bigl(u_P(d),\ (b_P(d,w))_{w\in W\setminus\{0\}}\bigr).
\]
For every \(y\notin W'\), define
\[
s_{W'}(y)=\bigl(u_Q(y),\ (b_Q(y,f(w)))_{w\in W\setminus\{0\}}\bigr).
\]
The algorithm builds a histogram of target signatures and chooses the
source vector \(d\notin W\) whose signature has the fewest target matches;
ties are broken by the integer value of \(d\). If the caller supplies
\`source_basis\`, that order is respected instead.

Only target vectors with \(s_{W'}(y)=s_W(d)\) are considered. Each is then
checked against the complete unary and binary tables on
\(W+\langle d\rangle\) and \(W'+\langle y\rangle\). Thus the heuristic
changes only the order in which basis vectors are fixed; it never drops a
candidate that could extend a true transporter.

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
The joint 1-WL preprocessing costs \(O(N^2)\) per refinement round and uses
shared color IDs across both inputs. At a node at depth \(j\), building the
target signature histogram and scanning source pivots costs \(O(N2^j\operatorname{poly}(k))\). Let
\(c(v)\) be the size of the selected target-signature bucket at node \(v\).
Each candidate in that bucket receives a complete extension check costing
\(O(4^j\operatorname{poly}(k))\). Thus the sharper per-input bound is
\[
T_{\rm adaptive}(P,Q)=
O\!\left(\operatorname{poly}(k)
\sum_{v\in\mathcal T(P,Q)}
\left(N2^{d(v)}+c(v)4^{d(v)}\right)\right),
\]
where \(d(v)\) is the node depth. Since \(2^{d(v)}\le N\) and
\(4^{d(v)}\le N^2\), this implies the directly measurable bound
\[
T_{\rm adaptive}(P,Q)=
O\!\left(N^2\operatorname{poly}(k)
\left(S(P,Q)+C(P,Q)\right)\right),
\]
where \(S\) is the visited-node count and
\(C=\sum_v c(v)\) is the existing \`candidate_tests\` statistic. This
distinguishes cheap signature filtering from expensive full extension
checks. For unique unary labels, \(S=O(k)\) and \(C=O(k)\), giving
\(O(N^2\operatorname{poly}(k))\) work.

The default implementation reports the selected source pivots, signature
candidate tests, and visited-node count
\[
S(P,Q)=1+\sum_{j=1}^{k}\texttt{nodes\_by\_depth}[j].
\]
The depth-wise branching-profile expression above remains a closed-form
upper bound on \(S(P,Q)\).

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
- joint 1-WL color compatibility on both sides;
- a uniquely colored instance has branching one at every level and the rarest-signature pivot rule selects the distinguishing vectors;
- the fully symmetric \(k=3\) table returns all \(168\) elements of
  \(GL(3,2)\) and a complete source-group generating set;
- a non-isomorphic unary table is rejected exactly.

The raw-graph wrapper
\`adaptive_pointline_graph_transport\` in \`gi_research/pointline_graph.py\`
recovers PointLine coordinates, runs this search, lifts the vector map to all
root/point/line/private-mate vertices, and verifies the complete raw adjacency
and color data.
