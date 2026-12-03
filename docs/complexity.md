# Complexity analysis

## Model and worst case

The input is two explicit upper-triangular adjacency bit strings for simple undirected graphs. Each graph has at most $n$ vertices. Compact optional color names and pins cost an additional polynomial in $n$. Arbitrary-length names incur their actual read and renaming costs. Use deterministic multitape bit time and charge cache construction, task initialization, verification, and all child calls. All logarithms may be taken to base two.

For input $I$, write $P(I)$ for shared preparation and $t_j(I)$ for the actual time of root branch $j$ through its first acceptable answer. Assign $+\infty$ to a branch that never produces one. On the fixed elementary-step scheduler,

~~~math
 T(I)=\Theta\!\bigl(P(I)+\min_j t_j(I)\bigr).
~~~

Any nested scheduling cost is already included in $t_j$. Worst-case time is the maximum of this expression over a single common input. A large search tree for one branch supplies a bound for that branch.

The baseline receives a fixed fraction of steps. Its unrestricted string call uses $n+\binom n2$ positions and has polynomial-size group data. Thus, with the pinned v2 preprint's solver, $W(n)\le\exp(O((\log(n+2))^2))$, including positive witnesses and their checks. The input scan yields $\Omega(n^2)$ bit time on two ordinary edgeless graphs, and the edgeless fast path finishes on these inputs in $\Theta(n^2)$ with a compact cache. The exact worst distinct adjacency-query count is $n(n-1)$. On two empty graphs an unqueried bit could be changed to one, reversing the correct answer and preserving the transcript. Caching every input bit attains the query upper bound. Subsequent computation is charged in the bit-time model.

## Bounds by case

In the table, $L=\log(n+2)$. For encoded inputs, $N$ is the physical order. The factor $(n+2)^{O(1)}$ denotes polynomial overhead in the input order. All displayed bounds include detection and lifting under the stated entry conditions.

| Case | Bound or certified conclusion |
| --- | --- |
| Different degree multisets on ordinary inputs | $\Theta(n^2)$ with the specified compact bit implementation. A degree mismatch rejects in the baseline after the required input scan. |
| Graph or complement has low maximum degree | $(n+2)^{O(1)}\exp(O(L\log(d+2)))$, where $d=\min(\Delta(X),\Delta(\overline X))$ after matching degree multisets. |
| Refined vertex colors have maximum source class size $h$ | $(n+2)^{O(1)}\exp(O(L\log(h+2)))$. The group is a product of symmetric groups of degree at most $h$. Distinct stable-color multiplicities reject before string transport. |
| Connected-component and complement-component decomposition | $(n+2)^{O(1)}\exp(O(\log^2(b+2)))$, where $b$ is the largest leaf order on either side. There are $O(n^2)$ leaf comparisons. |
| A chosen source pin sequence | For a prefix of length $j$, $(n+2)^{O(1)}\exp(O(\sum_{i\le j}\log h_i+\log^2(2+s_j)))$. Here $h_i$ is the stable class size of the next pin and $s_j$ bounds the size of a nonconstant position orbit at the leaf. Compute a source sequence or charge its description and discovery. |
| Recognized point–line graph | $(n+2)^{O(1)}2^{t^2}$, where $t$ is the residual quotient dimension after forced pairs. The spanning-cycle branch and the ordinary single-edge decoration have polynomial paths. |
| A certified same-group string recursion | $`(n+2)^{O(1)}\exp(O(\max_\ell\min\{\log^2(2+s_\ell),\log(2+m_\ell)\}))`$. Leaf $\ell$ has $s_\ell$ positions and $m_\ell$ source string images. The estimate requires polynomial tree height, representation and construction costs, and reuse of the same source group with the stated caching conditions. Independent restarts incur new costs. |
| Encoded negatives at physical distance $0\lt\delta\lt 16$ | Distance is exactly $8$. The bottom graphs differ by inserting one edge after relabeling. Three counting variables suffice for exact rejection, and two do not distinguish the same-order regular encodings. This yields a polynomial bit-time bound. |
| Encoded negatives at distance $16$ | The bottom graphs have distance $2$. With no consecutive degrees on one side, the three-variable rejection applies. For equal degree histograms one can use $N^{O(1)}\exp(O(\log^2(2+h)))$, with $h$ the rational codimension of the span of all adjacency-matrix powers applied to the degree-class indicators. |
| Single exceptional bottom vertex, walk rank three | Let $d$ be the usual degree and let $\lambda,\mu$ be the common neighbor counts into the exceptional vertex's neighborhood from neighbors and nonneighbors, respectively. If $2\mu\gt d+\lambda+1$, a fixed-width counting test rejects every negative in the promised class. |
| Equality case $\lambda=0,\ 2\mu=d+1$ | $N^{O(1+\log(2+e))}$, where $e$ is the optimized maximum row/column error in fitting the three half-regular bipartite tables by XOR of a row bit and a column bit. Bounded $e$ gives polynomial time, and $e=N^{o(1)}$ gives a uniform sub-log-square exponent on such inputs. |

The weighted-pin, case-by-case, and group-recursion proofs are in the pinned sources. The table separates the polynomial class bounds from the exact quadratic examples below. [Weighted pinning](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/weighted-pin-clock.md) · [Inherited group budgets](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/stage-budgets31.md) · [Distance sixteen](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/distance-sixteen-bottom-degrees.md) · [Neighborhood counts](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/single-exception-root-counts.md) · [Equality-table errors](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/equality-three-rectangle-sync.md)

### Why some bounds are smaller

A stable coloring constrains every true map to a product of symmetric groups. A restriction to an induced action is imposed by taking the complete inverse image of its transporter. If the same source group is carried through successive restrictions, $[K:K_x]=[Q:Q_f][K':K_x]$, where $K'$ is the inverse image of the feature stabilizer $Q_f$. This accounts for each actual symmetry loss once along the inherited restriction. The leaf bound uses the cheaper of the general string routine and exact orbit enumeration. The proof charges discovered leaves and their representations.

For equality tables of width $m$, if the optimal error is below $m/4$, same-sign rows have distance at most $2e$, and opposite-sign rows have distance at least $m-2e$. Relative signs follow from a fixed reference row. Once they are known, strict column majority fixes the column signs. A vertex belongs to two tables, so the graph of exceptions has maximum degree $2e$. Its fixed colors carry the signs and group membership, and hence recover every original bit. Enumerate the needed constant number of anchor and reference-row images and use the recorded bounded-degree entry. When $e\ge m/4$, the baseline already gives the displayed bound. The full class contains examples with $e=\Theta(N)$.

## Reattaining the lower bounds

- **Tight quadratic full time on negative inputs.** Blow up each vertex of a five-cycle to an independent set of size $m$, joining consecutive sets completely. Add one edge within a chosen set in the target. Both sides and both complements are connected. If a source bit for a within-set pair is unqueried, adding that edge in the source produces an isomorphic copy of the target. The inputs require $\Omega(m^2)$ such queries. In the compact implementation a degree-multiset scan rejects in $O(n^2)$, so the same family has $T=\Theta(n^2)$. [Compact bit model and construction](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/negative-bit-model.md)
- **Square-logarithmic exponent for an enumerating branch.** In the binary point–line construction use the nonzero vectors of $\mathbb F_2^k$, all triples $`\{u,v,u+v\}`$, a root adjacent to the lines, and one private point per vector. Decorate the private layer with one edge. The pinned general solver's complete-coset route on this family visits $|\mathrm{GL}_k(2)|=2^{k^2+O(1)}$ candidates in the source analysis. Since $n=2^{\Theta(k)}$, this reaches $\exp(\Theta((\log n)^2))$ for that route. The combined program aligns the two edge endpoints and extends to a basis in polynomial time on positive pairs of this form. [Forced-enumeration analysis](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/ordinary-graph-enumeration.md)
- **Quadratic certificate budget on actual equality negatives.** Encode an empty payload and a one-edge payload. Toggling any candidate edge of the empty payload produces an affirmative pair. Each physical input bit depends on at most one payload edge bit, so the changes for different candidate edges have disjoint supports. Any preselected successful F script must read each support, or the same script and library calls would reject an affirmative input. This gives $\Omega(N^2)$ replay steps after compact input preparation, for all independent relabelings. A fixed-width test gives a polynomial upper bound on this family. [Replay lower bound and orbit reduction](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/equality-orbit-certificates.md)

## How the hard cases relate to the full clock

Write $A(n)$ for the worst clock on ordinary inputs of order at most $n$, and $D_{\rm eq}(N)$ for the corresponding envelope on equality negatives of physical order at most $N$. The original linear-size encoding, actual child-call replay, and positive witness search give

~~~math
D_{\rm eq}(n)\le\max(1,A(n)),\qquad
A(n)\le (n+2+D_{\rm eq}(6144n+84704))^{C}
~~~

for a fixed constant $C$. Negative requests use the component-type mismatch of a real encoded child. For positive requests a nine-vertex construction encodes each tentative partial map as an ordinary query. With a sufficient cutoff, all unextendible choices are removed. A successful map is verified on the original input even when a cutoff is too short. The procedure increases the cutoff by doubling. These inequalities transfer both polynomial bounds and sub-log-square-exponent bounds. [Clock reduction for positives and negatives](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/connected-negative-worst-time.md) · [Equality encoding and physical replay](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/single-exception-root-counts.md)

In a sufficiently large equality bottom graph, the set $S$ of vertices in no triangle has three to five elements. Removing all edges internal to $S$ yields a graph $K$ from which the original is recoverable with its exceptional vertex marked. For a negative pair at distance sixteen both bottom graphs yield a common $K$ up to isomorphism. The residual question is whether one vertex can be transported to another by an automorphism of $K$. One explicitly encoded subfamily with three such vertices and a single possible boundary transposition already represents arbitrary graph isomorphism. The small boundary leaves the cost of extending the transposition unresolved. [Recovery and comparison of certificate budgets](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/equality-orbit-certificates.md)

For $`b_*(I)`$, the smallest budget that bounds both the length and execution time of a preselected successful F rejection script, a polynomial bound on all equality negatives would put ordinary graph nonisomorphism in NP by guessing a script on the encoded input. Finding the scripts in deterministic polynomial time would also give polynomial full runtime. Existence and search carry separate costs. The polynomial boundedness of $`b_*`$ and of $W$ are both open in this analysis. [Bounded execution and SAT](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b67a808cf3fd5d8c31d93408c/docs/equality-polynomial-clock.md)

## Comparison with prior work

| Result | General deterministic worst-case bound | Status |
| --- | --- | --- |
| Babai, *Graph Isomorphism in Quasipolynomial Time* | $\exp((\log n)^{O(1)})$ | Published at STOC 2016, with subsequent corrections. [DOI](https://doi.org/10.1145/2897518.2897542) |
| Helfgott, Bajpai and Dona, *Graph isomorphisms in quasi-polynomial time* | $\exp(O((\log n)^3))$ for the corrected Babai approach | Explicit analysis. [arXiv:1710.04574](https://arxiv.org/abs/1710.04574) |
| Hajiaghayi and JafariRaviz, Deterministic $n^{O(\log n)}$ Graph Isomorphism Algorithm via Inherited Decompositions | $\exp(O((\log n)^2))$ | Preprint v2 of November 10, 2026, Theorem 1.1 and Corollary 1.2. [arXiv:2611.01399v2](https://arxiv.org/abs/2611.01399v2) |
| This composition | $\exp(O((\log n)^2))$ | Inherits the v2 bound independently of which specialized branches finish. Several input families and recursive states have faster certified paths. |

The square-logarithmic exponent is the strongest general bound located in the sources reviewed for this release. On December 3, 2026, the v2 abstract and PDF and the recent arXiv title results for graph isomorphism were checked. The comparison relies on the theorem statements of the pinned preprint. It does not independently verify the entire preprint or rule out results outside that search. Relative to the explicit cubic-logarithmic analysis, the inherited upper bound has a smaller exponent. The contribution here is a composition with per-input speedups, and a strict improvement over v2 in the general worst case remains unproved.

## Open conjectures

The proposed worst-case bound is $W(n)\le\exp(o((\log n)^2))$. The stronger conjecture is $W(n)=n^{O(1)}$. A superpolynomial time function could still satisfy the weaker conjecture, as $e^{(\log n)^{3/2}}$ illustrates. The current quadratic examples, the branch enumeration lower bound, and the equality reductions neither establish nor refute these conjectures.
