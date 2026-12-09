# A new hard family for the Gold-augmented PointLine algorithm

## Purpose and frozen algorithm

The old tight-bound family used the Gold cube \(\sigma_3(x)=x^3\). That
family is now solved by the executable terminal in
\`gi_research/pointline_graph.py\), so it is no longer a valid worst-case
lower-bound family for the augmented algorithm.

This note gives a replacement family:
\[
\sigma_5(x)=x^9=x^{2^2+1}
\quad\text{on }\mathbb F_{2^t},\qquad t\ge5\text{ odd}.
\]
The frozen PointLine hybrid considered here runs, in order:

1. the raw-graph Gold-power terminals for indices \\(i=1,2\\), which return only after full graph and source-group verification;
2. the optional partial symplectic-component terminal;
3. the built-in quadratic Lagrangian-fiber recognizer described in
   \`docs/lagrangian-stabilizer-chain.md\`;
4. the adaptive exact PointLine basis search in
   \`gi_research/adaptive_pointline_search.py\`.

The last stage is exact and returns the complete cross-transporter and source
automorphism group. It replaces the old no-pruning exhaustive-\(GL(k,2)\)
fallback; its per-input bound is expressed by the surviving branching
profile \(\rho_j(P,Q)\).

The theorem is conditional on these being the active ordered stages and on
the signature search using the explicit node budget in
\`docs/tight-worst-case-bound.md\`. It is not a lower bound for graph
isomorphism itself.

## 1. The replacement PointLine family

Let \(K=\mathbb F_{2^t}\), \(t\ge5\) odd, and \(k=2t\). Set
\(V=U\oplus U^*\) with the standard symplectic form
\[
\omega((u,\xi),(v,\eta))
=\operatorname{Tr}(\xi v+\eta u).
\]
The map \(x\mapsto x^9\) is a permutation of \(K\), because
\[
\gcd(5,2^t-1)=1
\]
for odd \(t\). Define
\[
\pi_5(u,\xi)=(u,\xi^5),\qquad
q\sim r\iff\omega(\pi_5(q),\pi_5(r))=1.
\]
Construct the PointLine graph from the standard binary point-line geometry
on \(V\), with constant unary and line colors and this private graph on the
private mates. Let \(P_t^{(5)}\) be the resulting graph, and let
\(Q_t^{(5)}\) be the copy whose private relation is pulled back by the
symplectic shear
\[
\rho(u,\xi)=(u+\xi,\xi).
\]
Then \(\rho\) is a PointLine isomorphism. The two graphs are distinct:
if \(\rho\) were a source automorphism, conjugating by \(\pi_5\) would make
the nonlinear map
\[
(u,\eta)\longmapsto(u+\xi,\eta),
\qquad \xi=(\cdot)^{1/5}(\eta),
\]
a linear symplectic map. This would force \(x\mapsto x^9\) to be linear,
which it is not.

The graph order is
\[
n_t=1+\frac{N(N-1)}6+2N=\Theta(N^2),
\qquad N=2^{2t}-1.
\]
Thus \(\log_2 n_t=4t+O(1)\). Admissible odd values of \(t\) differ by two,
so consecutive hard-instance orders have bounded ratio. For a worst-case
function measured on all graph orders up to \(n\), choose the largest \(n_t\le n\)
and pad both graphs with \(n-n_t\) isolated vertices; the outer component
matcher must still compare the unique large hard component. Hence \(n_t=\Theta(n)\)
and the lower bound extends to all sufficiently large orders.

## 2. The Gold-power terminal declines

The terminal's final source-group certificate canonicalizes the quotient
against \(x^3\). The quotient in this family is linearly equivalent to
\(x^9\), not \(x^3\).

For Gold functions \(G_i(x)=x^{2^i+1}\) on \(\mathbb F_{2^t}\), with
\(\gcd(i,t)=1\), the linear-equivalence classification says
\[
G_i\sim_{\rm lin}G_j
\quad\Longleftrightarrow\quad
i\equiv j\text{ or }i\equiv-j\pmod t.
\]
See the Gold-function equivalence result in
[Constructing APN functions through isotopic shifts, Section 6](https://eprint.iacr.org/2018/769.pdf)
and the related classification in
[Kaspers, Section 5.1](https://d-nb.info/1232911283/34).

Here \(i=2\) and \(j=1\). For odd \(t\ge5\), \(2\not\equiv\pm1\pmod t\).
Therefore \(x^9\) is not linearly equivalent to \(x^3\), and the Gold-power
source-group certificate declines. The earlier paired quotient recovery
may still find an equivalence between the two \(x^9\)-based inputs; the
terminal cannot return a Gold-power group certificate and consequently
declines safely.

## 3. The quadratic Lagrangian-fiber terminal declines

The quadratic-fiber recognizer requires a hyperplane \(H\) of size
\(2^{t-1}\) consisting of inputs \(x\) for which the polar operator
\[
J_{\sigma}(x):y\longmapsto
\sigma(x+y)+\sigma(x)+\sigma(y)+\sigma(0)
\]
has rank at most one.

For \(\sigma_5(x)=x^9\),
\[
J_{\sigma_5}(x)y=x^4y+xy^4.
\]
For \(x\ne0\), write \(y=xz\). Its kernel is
\[
\{xz:z^4+z=0\}.
\]
Since \(\gcd(3,2^t-1)=1\) for odd \(t\), the equation
\(z^4=z\) has exactly the two roots \(0,1\). The kernel therefore has
dimension one, and
\[
\operatorname{rank}J_{\sigma_5}(x)=t-1
\quad\text{for every }x\ne0.
\]
For \(t\ge5\), this rank is greater than one. Hence the rank-at-most-one
set is exactly \(\{0\}\), not a hyperplane of size \(2^{t-1}\). The
quadratic Lagrangian-fiber recognizer returns NOT_APPLICABLE.

The executable precheck is
\`gi_research/quadratic_fiber_profile.py\`; its regression verifies the full
rank profile on the \(t=5\) instance.

The production terminal is stronger than this precheck: `recognize_quadratic_lagrangian_fiber` also reconstructs the cyclic basis, recovers the primitive minimal polynomial, and verifies the complete normal-form identity. `lift_quadratic_lagrangian_pointline_transport` classifies every quotient equivalence pair, solves the physical fiber offsets, and returns a compact generating set for the full source group. `quadratic_lagrangian_graph_transport` lifts and verifies the raw graph map. The end-to-end regression is `experiments/test_quadratic_lagrangian_graph.py`; the (x^9) regression explicitly checks that the exact normal-form recognizer declines.

## 4. The symplectic transvection paths decline

We use the same translation-conjugacy obstruction as in the cube family.
If
\[
\sigma_5^{-1}T_b\sigma_5=T_c,
\]
then \(\sigma_5(x+c)+\sigma_5(x)=b\) for all \(x\). But
\[
(x+c)^5+x^9=cx^4+c^4x+c^5.
\]
For \(c\ne0\) this is a nonconstant polynomial of degree four, strictly
less than \(2^t\), so it cannot be constant on \(K\). If \(c=0\), then
\(b=0\). Thus no nonzero translation is conjugated to a translation.

The transvection calculation in the tight-bound proof is unchanged: a
direction with nonzero \(U^*\)-component would force such a translation
conjugacy. Every transvection direction passing the PointLine additivity
test lies in \(U\), and \(U\) is totally isotropic. Consequently the partial
nondegenerate-component and full true-transvection terminals both decline.

## 5. Adaptive exact fallback and the per-input bound

The frozen dispatcher runs the built-in quadratic-fiber terminal before the
adaptive fallback. The dispatcher is `gi_research/pointline_hybrid.py`; the
adaptive fallback is implemented in `gi_research/adaptive_pointline_search.py`. It does not blindly enumerate
all of \(GL(k,2)\). It extends a source basis one vector at a time. At each node it computes
exact extension signatures relative to the current source/target spans and
chooses the source vector with the fewest matching target extensions (ties
by numeric vector order). If \(W,W'\) are the current spans and \(d\notin W\)
is the selected source vector, a target vector \(y\notin W'\) is retained
only if:

1. its unary value agrees with that of \(d\);
2. its binary values against every vector in \(W\) agree with those of \(d\);
3. the complete unary and binary tables on \(W+\langle d\rangle\) and
   \(W'+\langle y\rangle\) agree under the induced linear map.

The full subspace check is important: the algorithm does not assume that
matching basis-vector pairs is sufficient for an arbitrary binary relation.
Every true linear transporter survives each extension, and every leaf has
passed a final complete-table verification. The set of accepted cross maps
is therefore exactly the transporter coset. Fixing one representative and
composing its inverse with all remaining maps yields the complete source
automorphism group.

For a particular input pair, define \(\rho_j(P,Q)\) to be the maximum number
of target extensions surviving the exact checks at depth \(j\), over all
reached search nodes at that depth. The source pivot is selected by an exact
signature histogram; this changes the search order but not the surviving
transporter set. Then the number of search nodes is at
most
\[
1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q).
\]
Since \(\rho_j(P,Q)\le 2^k-2^j\), the number of nodes is at most
\[
\prod_{j=0}^{k-1}(2^k-2^j)=|GL(k,2)|=2^{k^2+O(1)}.
\]
A node scans at most \(2^k-1\) target vectors. Cheap unary/pair filters cost
\(O(N^2\operatorname{poly}(k))\) per node, and each surviving candidate is
checked on a subspace of at most \(2^k\) vectors, costing
\(O(N^2\operatorname{poly}(k))\). A conservative total bound is therefore
\[
T_{\rm adapt}(P,Q)
=O\!\left(
N^3\operatorname{poly}(k)
\left[1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q)\right]
\right).
\]
This is a genuine per-input bound. For example, if unique unary colors force
one extension at each level, then every \(\rho_j=1\), the search has only
\(O(k)\) nodes, and the running time is polynomial. The regression
\`experiments/test_adaptive_pointline_search.py\` checks this case and
compares the complete \(GL(3,2)\) group on a fully symmetric table.

## 6.1 Exact linear automorphism group and orbit-pruning limit for x^9

The adaptive search now prunes a target candidate only when a previously
certified **linear** target automorphism fixes the current target span
pointwise and sends that candidate into an already explored branch. This is
safe, but it changes the hard-family node count: we must divide the old
\(|GL(t,2)|\) count by the largest possible linear automorphism orbit.

For \(\sigma_5(x)=x^9\), the complete linear PointLine automorphism group is
\[
G_5=\left\{
(u,\xi)\longmapsto
(a^{-5}u^{2^i},a\xi^{2^i})
:\ a\in K^\times,\ i\in\mathbb Z/t\mathbb Z
\right\},
\qquad |G_5|=t(2^t-1).
\]
The additive-root space is \(U\), so after conjugating to hidden symplectic
coordinates any linear automorphism has a Lagrangian-parabolic form with a
symmetric shear \(S\). The polar map is
\[
\beta_5(x,y)=x^4y+xy^4.
\]
For \(x\ne0\), writing \(y=xz\) gives
\[
\beta_5(x,xz)=x^9(z+z^4).
\]
Since \(t\) is odd, the fixed field of Frobenius-squared is
\(\mathbb F_2\); hence \(z\mapsto z+z^4\) has a trace-zero hyperplane as
its image. Since \(x^9\) permutes \(K^\times\), these images include
distinct hyperplanes and span \(K\). The condition that the conjugated
shear remain linear therefore forces \(S\beta_5=0\), hence \(S=0\).
The remaining diagonal blocks are exactly the linear-equivalence
stabilizer of the Gold function \(x^{2^2+1}\). Gold EL-equivalence
classification (Kaspers, Theorem 5.1 and Corollary 5.14) gives
\[
B(x)=a x^{2^i},\qquad C(y)=a^5 y^{2^i},
\]
which yields \(G_5\) and its exact order.

The group \(G_5\) acts transitively on \(U\setminus\{0\}\), because
\(a\mapsto a^{-5}\) permutes \(K^\times\). It explains why all nonzero
\(U\)-vectors receive the same joint 1-WL color. The larger nonlinear
symplectic-conjugacy action may also witness WL indistinguishability, but it
is **not** available to the search's orbit pruning: that pruning uses only
verified linear automorphisms.

Every target-automorphism orbit used by the implementation has size at most
\(|G_5|=t(2^t-1)\). The action on cross-transporters is free: if
\(g\circ f=f\) for a bijective transporter \(f\), then \(g\) is the identity.
Thus orbit pruning can identify at most \(t(2^t-1)\) of the
\(|GL(t,2)|\) locally consistent \(U\)-basis maps at a time. The
pointwise-stabilizer restriction in the implementation can only make
these orbits smaller. Consequently at least
\[
\frac{|GL(t,2)|}{t(2^t-1)}
=2^{t^2-O(t)}
\]
representative branches remain.

## 6.2 The x^9 family forces the adaptive fallback to be quasi-polynomial

Use the physical point ordering from
\`docs/tight-worst-case-bound.md\`, so the deterministic PointLine coordinate
recovery labels \(U=\langle e_1,\ldots,e_t\rangle\) as the low-bit coordinate
subspace. We prove inductively that the adaptive search contains a subtree
whose source and target spans \(W,W'\) both lie in \(U\). This is true at the
root, where \(W=W'=\{0\}\). Assume it holds at depth \(j<t\), with
\(\dim W=\dim W'=j\).

On \(U\), the map \(\pi_5(u,0)=(u,0)\), and \(U\) is totally isotropic.
Consequently every unary value is the same and every binary private
relation between distinct vectors in \(U\) is the same nonedge value; the
line colors are also constant. We next show that the rarest-signature
source-pivot rule chooses its next vector inside \(U\), and that every
\(y\in U\setminus W'\) passes the complete extension check. This closes the
induction and supplies the claimed large subtree.

For any source vector \(d=(u,\xi)\), its binary signature against
\(W\subseteq U\) is the linear functional
\[
w\longmapsto \operatorname{Tr}(\xi^5w).
\]
Because \(x\mapsto x^9\) permutes \(K\), every functional on \(W\) has
exactly \(2^{t-j}\) preimages \(\xi\). With the free \(u\)-coordinate, every
signature has \(2^{2t-j}\) target vectors before excluding \(W'\). For the
zero signature, the current target span \(W'\subseteq U\) contributes
\(2^j\) excluded vectors, so its histogram count is
\(2^{2t-j}-2^j\), strictly smaller than the count
\(2^{2t-j}\) of every nonzero signature. The minimum raw-signature source vectors are therefore exactly those with
zero functional on \(W\); among them the numeric tie-break selects the
smallest vector outside \(W\), which lies in \(U\), since \(U\) is the low-bit
coordinate subspace. The joint 1-WL filter is applied only after this pivot
is selected, so it cannot change this choice. Moreover, the nonzero vectors
of \(U\) form one orbit under the relation-table automorphisms
\[
(u,\xi)\longmapsto
\left(Cu,\ \bigl(C^{-\mathsf T}(\xi^5)\bigr)^{1/5}\right),
\qquad C\in GL(t,2),
\]
which preserve the private relation. Hence every round of 1-WL assigns the
same shared color to all nonzero vectors of \(U\), on both source and target.
The WL filter therefore retains every \(y\in U\setminus W'\).

For this selected \(d\in U\), every \(y\in U\setminus W'\) has zero signature.
Moreover, all unary values and all binary values on both enlarged subspaces
are identical: \(U\) is totally isotropic and all colors are constant.
Hence all \(2^t-2^j\) such target extensions pass the complete check.
Recursing only through these \(U\)-valued branches gives
\(|GL(t,2)|\) locally consistent basis maps. The new orbit pruning can
identify only maps in the same orbit of the certified linear target
automorphism group \(G_5\). By Section 6.1, every such orbit has size at most
\(t(2^t-1)\). Therefore at least
\[
\frac{|GL(t,2)|}{t(2^t-1)}
=2^{t^2-O(t)}
\]
representative branches remain. Thus the orbit-pruned adaptive fallback
still has a worst-case lower bound \(2^{\Omega(t^2)}\) on this family. Since
\[
\log_2 n_t=4t+O(1),
\]
this is \(2^{\Omega((\log n_t)^2)}\).

Combining this lower bound with the adaptive fallback upper bound gives,
for the frozen hybrid,
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}
=n^{\Theta(\log n)}.}
\]
The lower bound is for this specified PointLine algorithm, not for GI itself.
The Gold terminal still gives \(O(n\operatorname{polylog}n)\) on certified
Gold-power inputs, while the adaptive fallback gives a much smaller
input-dependent bound whenever the \(\rho_j\) profile is small.
The raw-graph Gold terminal and adaptive PointLine fallback are executable;
the optional partial-symplectic/quadratic-fiber callbacks and the outer
\`Graph/Compare\` driver remain integration hooks rather than one packaged
general-purpose GI executable.
