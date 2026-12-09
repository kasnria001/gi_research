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

## Correctness theorem and stabilizer-orbit compression

Every global linear transporter \(F\) restricts at depth \(j\) to a partial
map satisfying the complete subspace tables. Its next basis image therefore
passes the signature and joint-WL filters and the complete extension check.
By induction, no true transporter is lost by the algebraic filters.

The search additionally maintains target automorphisms obtained from
previously verified cross-transporters. At a node with target basis
\(b_1,\ldots,b_j\), it uses only generators \(g\) satisfying
\(g(b_i)=b_i\) for every \(i\). Since each such \(g\) is a verified linear
automorphism, it fixes the entire current target span pointwise. Its orbit
therefore maps any valid extension branch bijectively to another valid
extension branch.

For each candidate \(y\), if its orbit under this certified pointwise
stabilizer intersects an already explored candidate \(y_0\), the algorithm
does not recurse again. Instead it adds the exact leaf count returned for
the \(y_0\)-branch. This count is valid because composition with the
certified automorphism is a bijection between the two full transporter
subtrees. The recursive count therefore remains the exact number of
cross-transporters, even though equivalent branches are not materialized.

Every explored leaf maps a complete source basis to a complete target basis
and passes the full unary/binary table check. The first leaf is a
representative transporter \(f_0\). Every later explored leaf \(f\) yields
the source automorphism \(f_0^{-1}f\), and the corresponding target
automorphism \(ff_0^{-1}\) is added to the certified generator pool.
Inductively, every skipped branch is a composition of an explored branch
with generators already in this pool. Thus the returned source generators
generate the complete source automorphism group, and the weighted recursive
leaf count is its exact order. The algorithm returns a transporter,
generators, and exact group order without enumerating every group element.



## Per-input complexity bound

Let \(\rho_j(P,Q)\) be the maximum number of target extensions surviving the
complete subspace check at depth \(j\), over nodes actually reached before
orbit pruning. Let \(\mathcal T(P,Q)\) be the actually explored search tree.
The raw candidate tree is bounded by
\[
1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q),
\qquad
0\le \rho_j(P,Q)\le 2^k-2^j.
\]

The joint 1-WL preprocessing costs \(O(N^2)\) per round. At a node \(v\) of
depth \(d(v)\), target-signature construction and source-pivot selection
cost \(O(N2^{d(v)}\operatorname{poly}(k))\). Let \(c(v)\) be the number of
raw signature-bucket candidates. For candidate \(y\), let \(g(v)\) be the
number of previously discovered target generators inspected,
\(h(v,y)\) the number of those fixing the current target span, and
\(o(v,y)\) the orbit size under that pointwise stabilizer. Let \(e(v)\le c(v)\)
be the number of candidates that survive orbit filtering and therefore
receive a complete extension-table check, costing
\(O(4^{d(v)}\operatorname{poly}(k))\) each.

A sharper per-input bound is
\[
\begin{aligned}
T(P,Q)=O\Bigg(&N^2+
\operatorname{poly}(k)\sum_{v\in\mathcal T(P,Q)}
N2^{d(v)}\\
&+\sum_{v\in\mathcal T(P,Q)}
\sum_{y\in C(v)}
\bigl(k\,g(v)+h(v,y)o(v,y)\bigr)\\
&+\operatorname{poly}(k)\sum_{v\in\mathcal T(P,Q)}
e(v)4^{d(v)}
\Bigg).
\end{aligned}
\]
The implementation exposes the corresponding measurements:
\`nodes_by_depth\`, \`candidate_tests\`, \`orbit_pruned_candidates\`,
\`orbit_work\`, \`stabilizer_filter_work\`,
\`discovered_target_automorphism_generators\`, and the bounded
\`source_group_closure_size\` certificate. When the generated group has order
at most
\[
\min(10^4,\lfloor 10^7/2^k\rfloor),
\]
the implementation materializes its exact closure and uses the full
pointwise stabilizer at each node, not merely those generators that
individually fix the span. This is a small-group Schreier-style stabilizer
step by explicit closure. Above the cap, it safely falls back to the subgroup
generated by individually fixing verified generators. The cap keeps the
explicit closure representation within a bounded number of vector-permutation
entries.

A direct measured per-input bound is therefore
\[
T(P,Q)=O\!\left(
N^2+
\operatorname{poly}(k)\sum_{v\in\mathcal T}N2^{d(v)}
+\operatorname{poly}(k)\sum_{v\in\mathcal T}e(v)4^{d(v)}
+F(P,Q)+O(P,Q)+C_{\rm closure}
\right),
\]
where \(e(v)\) is the number of candidates receiving full extension checks,
\(F\) is the measured stabilizer-filter work,
\(O\) is the measured orbit traversal work, and \(C_{\rm closure}\) is the
bounded exact small-group generator-reduction cost. For groups under the
cap, the full pointwise stabilizer can merge branches that the
generator-by-generator filter would miss.

In the worst case the certified automorphism pool may be trivial, so orbit
pruning need not reduce the raw branching profile. The \(x^5\) family below
shows that the frozen hybrid still has
\[
T_{\max}(n)=2^{\Theta((\log n)^2)}.
\]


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
