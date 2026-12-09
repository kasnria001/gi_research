# Tight worst-case bound for the legacy deterministic PointLine-GL algorithm

## Main theorem

**Scope warning.** This theorem applies only to the legacy control flow that omits the Gold-cube / quadratic Lagrangian fiber terminal. It is not a matching lower bound for the newer Gold-cube-augmented control flow documented in `docs/point-line.md`; see `docs/instancewise-optimization.md` for the audit and hybrid bound.

The legacy algorithm removes the unbudgeted Bliss call from the active PointLine control flow and uses exhaustive linear-map transport as the exact fallback. For this precisely specified deterministic algorithm, in the standard bit-operation model,
\[
\boxed{W(n)=2^{\Theta((\log n)^2)}=n^{\Theta(\log n)}.}
\]
The upper and lower bounds refer to the same algorithm version and the same input-size parameter \(n\), the number of vertices in each input graph.

This is an algorithmic tight bound, not a lower bound for the Graph Isomorphism problem itself.

## 1. The algorithm version being analysed

The active PointLine control flow is:

1. Recover PointLine coordinates and the complete unary/binary tables.
2. Try the certified partial symplectic-component transporter.
3. Try the full true-transvection transporter.
4. Try the subspace-coset signature search, with its explicit node budget.
5. Try the adaptive sparse-constraint basis transporter.
6. Try the bounded-degree/small-index relation transporter.
7. If none applies, call the exhaustive linear-map transporter.

The active driver does **not** call the unbudgeted Bliss backend. Bliss remains available as an optional experiment, but is not part of the algorithm whose bound is stated here.

The exact fallback enumerates all ordered bases of the target vector space. A PointLine isomorphism must preserve the third-point relation \(q+r\), so its action on nonzero vectors extends uniquely to an element of \(GL(k,2)\). The fallback checks every such map against the full unary and binary tables. It returns one transporter and the complete source automorphism group; returning all accepted automorphisms as a redundant generating set is sufficient.

## 2. Upper bound

Let \(N=2^k-1\) be the number of nonzero PointLine vectors. The physical PointLine graph has
\[
n=\Theta(N^2),
\qquad
k=\Theta(\log n).
\]
The number of ordered bases of \(\mathbb F_2^k\) is
\[
|GL(k,2)|
=\prod_{j=0}^{k-1}(2^k-2^j)
=2^{k^2+O(1)}.
\]
For each basis image, the fallback constructs the induced linear map, checks all unary values and all ordered distinct binary pairs, and lifts a successful map to the physical PointLine graph. Each candidate costs \(\operatorname{poly}(n)\) bit operations. The number of accepted maps is at most \(|GL(k,2)|\), so even returning every accepted source automorphism as a generator costs at most the same order.

Thus
\[
T_{\rm GL}(n)
\le |GL(k,2)|\operatorname{poly}(n)
=2^{O(k^2)}
=2^{O((\log n)^2)}
=n^{O(\log n)}.
\]

All earlier PointLine procedures are bounded by this same envelope: the two symplectic-address procedures are polynomial; the signature search aborts after \(B=N^{a_0+2}\) nodes, with \(a_0=\lceil\log_2(4k+1)\rceil\), so its cost is \(N^{O(\log k)}=n^{O(\log\log n)}\); the adaptive sparse-constraint procedure is polynomial when it applies; and the bounded-degree/small-index relation procedure either returns a certified transporter or falls back, with its certified group/string subcalls bounded by the repository's \(n^{O(\log n)}\) estimate.

The outer Graph/Compare decomposition has the same general \(n^{O(\log n)}\) upper bound from the inherited string-isomorphism procedure documented in complexity.md. Therefore
\[
\boxed{W(n)\le 2^{O((\log n)^2)}.}
\]

This upper bound depends on keeping Bliss out of the active unbounded fallback. An unbudgeted Bliss invocation has only the generic individualization-refinement upper bound \(2^{O(n\log n)}\), which is not the upper bound used in this theorem.

## 3. An explicit lower-bound family

We construct a sequence of PointLine graph pairs on which the active algorithm reaches the exhaustive \(GL(k,2)\) fallback and enumerates every ordered basis.

Let \(t\ge3\) be odd, \(k=2t\), and identify \(U\) and \(U^*\) with the additive group of \(\mathbb F_{2^t}\), using dual bases for the natural pairing. Put
\[
V=U\oplus U^*,
\qquad
\omega((u,\xi),(v,\eta))
=\langle\xi,v\rangle+\langle\eta,u\rangle.
\]
Then \(U\) is a Lagrangian subspace.

Define \(\sigma(\xi)=\xi^3\). Since \(t\) is odd, \(3\) is coprime to \(2^t-1\), so cubing permutes \(\mathbb F_{2^t}\setminus\{0\}\), and fixes zero. Define
\[
\pi(u,\xi)=(u,\sigma(\xi)).
\]
On the nonzero vectors, define a private graph
\[
q\sim r
\quad\Longleftrightarrow\quad
\omega(\pi(q),\pi(r))=1.
\]
All unary values and PointLine line colors are constant.

Let \(P_t\) be the PointLine graph obtained from the standard binary point-line geometry on \(V\), with this private graph on the private mates. Let \(Q_t\) be a second copy with the private relation pulled back by the linear shear
\[
\rho(u,\xi)=(u+I\xi,\xi),
\]
where I:U^*\to U sends the chosen dual basis to the corresponding basis of U. The map \(\rho\) is symplectic, linear, and fixes U pointwise. Define the target private relation by
\[
b_{Q_t}(\rho(q),\rho(r))=b_{P_t}(q,r).
\]
Thus \(\rho\) is a PointLine isomorphism \(P_t\to Q_t\).

The two inputs are distinct. If \(\rho\) were an automorphism of the private graph of \(P_t\), then
\[
\pi\rho\pi^{-1}(u,\eta)
=(u+I\sigma^{-1}(\eta),\eta)
\]
would be an automorphism of the standard symplectic graph. Every automorphism of that graph is a linear symplectic map, whereas \(\sigma^{-1}\) is nonlinear: \(\sigma(x+y)+\sigma(x)+\sigma(y)=xy(x+y)\) is nonzero for suitable distinct nonzero x,y, and the inverse of a linear bijection would be linear. Hence \(P_t\ne Q_t\).


The shear \(\rho\) is symplectic: in the chosen coordinates the bilinear form \((\xi,\eta)\mapsto\langle\xi,I\eta\rangle\) is the symmetric dot product, and
\[
\omega(\rho(u,\xi),\rho(v,\eta))
=\langle\xi,v\rangle+\langle\xi,I\eta\rangle+\langle\eta,u\rangle+\langle\eta,I\xi\rangle
=\omega((u,\xi),(v,\eta)),
\]
because the two cross terms cancel in characteristic two.

For completeness, the automorphism group of the standard symplectic graph is exactly \(\operatorname{Sp}(V,\omega)\). A graph automorphism preserves \(\omega(x,y)\) for all distinct nonzero \(x,y\). Extend it by fixing zero. For \(x\ne y\), pairing \(f(x+y)\) and \(f(x)+f(y)\) against every \(f(z)\) gives the same value; nondegeneracy and surjectivity imply \(f(x+y)=f(x)+f(y)\). Thus \(f\) is linear and symplectic. This justifies the non-identity claim above.

The physical graph order is
\[
n_t
=1+\frac{N(N-1)}6+2N
=\Theta(N^2)
=\Theta(4^k),
\qquad N=2^k-1.
\]

## 4. The symplectic fast paths do not return

First observe that no nonzero translation is conjugated to a translation by \(\sigma\). Write \(T_b(x)=x+b\). If
\[
\sigma^{-1}T_b\sigma=T_c,
\]
then
\[
(x+c)^3+x^3=b
\quad\text{for all }x.
\]
In characteristic two the left side is
\[
cx^2+c^2x+c^3.
\]
For \(c\ne0\) this is a nonconstant quadratic polynomial, so it cannot be constant on \(\mathbb F_{2^t}\). If \(c=0\), then \(b=0\). Thus
\[
\sigma^{-1}T_b\sigma\ne T_c
\quad\text{for every }b,c\ne0. \tag{1}
\]

For a hidden symplectic transvection in direction \(w=(a,b)\), its induced permutation in PointLine coordinates is
\[
\phi_w(u,\xi)
=
\left(
u+\epsilon a,\;
\sigma^{-1}(\sigma(\xi)+\epsilon b)
\right),
\qquad
\epsilon=\langle\sigma(\xi),a\rangle+\langle b,u\rangle.
\]
If \(b\ne0\), choose \(u_0\) with \(\langle b,u_0\rangle=1\). If \(\phi_w\) were additive, then
\[
\phi_w(u+u_0,\xi)+\phi_w(u,\xi)=\phi_w(u_0,0)
\]
would be independent of \(\xi\). Its second coordinate is
\[
\sigma^{-1}(\sigma(\xi)+b)+\xi,
\]
which would imply that \(\sigma^{-1}T_b\sigma\) is a translation, contradicting (1). Therefore every transvection that passes the PointLine additivity test has direction in \(U\).

Since \(U\) is totally isotropic, any two passing directions have symplectic product zero. The true-direction graph has no edges, so it has no complete nondegenerate component. Consequently the partial symplectic-component transporter returns NOT_APPLICABLE, and the full true-transvection transporter also returns NOT_APPLICABLE because directions with \(b\ne0\) fail additivity.

## 5. The signature search exceeds its budget

For every \(A\in GL(U)\), define
\[
g_A(u,\xi)=(Au,A^{-\mathsf T}\xi).
\]
This is a symplectic automorphism. Hence
\[
\phi_A=\pi^{-1}g_A\pi
\]
is an automorphism of the source private graph. Compose it with the cross-isomorphism \(\rho\):
\[
\psi_A=\rho\phi_A:P_t\longrightarrow Q_t.
\]

Because \(\pi\) maps each fiber \(U\times\{\xi\}\) to another such fiber, and \(\rho\) fixes \(U\), for every subspace \(W\le U\), every \(d\in V\), and every \(q\in W\),
\[
\boxed{\psi_A(d+q)=\psi_A(d)+Aq.} \tag{2}
\]
Thus \(\psi_A\) maps each affine block \(d+W\) bijectively to \(\psi_A(d)+A(W)\), preserving every unary, cross-binary, and within-block table entry. It also preserves all jointly refined 2-WL colors. Therefore the complete block signatures and their complement histograms agree.

The unary table is constant, so no vector is pinned initially. The special single-edge and spanning-cycle cases do not apply: the private symplectic graph has degree \(2^{k-1}>2\). Thus the initial case list contains only the empty prescribed-pair set, and PairedBases starts with \(a=0\). Its increasing-mask basis order is \(e_1,\ldots,e_k\).

This tight-bound branch deliberately omits the earlier all-GL-generators-preserve-table shortcut. For each prescribed case it constructs PairedBases and ColumnLists directly, then appends the case to pending whenever no column list is empty. Here \(a=0\), and the unary table is constant, so every ColumnLists entry contains all \(N\) nonzero target vectors. Exactly one pending case is therefore appended. Choose \(U=\langle e_1,\ldots,e_t\rangle\).

At depth \(j<t\), suppose the current partial map is \(f:W_j\to W'_j\), where
\[
W_j=\langle e_1,\ldots,e_j\rangle\le U,
\qquad W'_j\le U.
\]
For every \(y\in U\setminus W'_j\), the map \(f\) extends to some \(A'\in GL(U)\) with \(A'e_{j+1}=y\). Equation (2) proves that this candidate has exactly the required complete block signatures. Hence every such \(y\) is retained.

The signature recursion therefore contains at least
\[
\prod_{j=0}^{t-1}(2^t-2^j)
=|GL(t,2)|
=2^{t^2+O(1)}
\]
nodes.

Its explicit budget is
\[
B_k=N^{a_0+2},
\qquad
a_0=\lceil\log_2(4k+1)\rceil.
\]
We have
\[
\log_2 B_k=O(k\log k),
\qquad
\log_2|GL(t,2)|=t^2+O(1)=\frac{k^2}{4}+O(1).
\]
Thus for all sufficiently large odd \(t\), the search reaches more than \(B_k\) nodes and atomically returns NOT_APPLICABLE.

## 6. The sparse paths also return NOT_APPLICABLE

The private graph is a relabeling of the standard symplectic graph on \(2^k-1\) nonzero vectors. For distinct \(x,y\), the two independent linear functionals
\[
z\mapsto\omega(x,z),\qquad z\mapsto\omega(y,z)
\]
have exactly \(2^{k-2}\) common solutions to the equations that both values equal one. This number is the same whether \(x,y\) are adjacent or nonadjacent. Hence the graph is strongly regular with
\[
N=2^k-1,\qquad d=2^{k-1},\qquad
\lambda=\mu=2^{k-2}.
\]
Joint 2-WL therefore retains only the diagonal, edge, and nonedge pair colors. The initial non-diagonal bucket sizes are \(2^{k-1}\) and \(2^{k-1}-2\), and the diagonal bucket has size \(N\). The adaptive routine counts candidates outside its current subspace \(W\), so we also check those counts. Let \(j=\dim W<k\) and \(q\in W\setminus\{0\}\). If \(q\notin W^\perp\), the functional \(\omega(q,\cdot)\) is nonconstant on every coset of \(W\); each edge/nonedge label occurs exactly
\[
(2^{k-j}-1)2^{j-1}=2^{k-1}-2^{j-1}\ge2^{k-2}
\]
times outside \(W\). If \(q\in W^\perp\), the functional descends to a nonzero functional on \(V/W\); among the cosets other than \(W\), the two label counts are \(2^{k-1}\) and \(2^{k-1}-2^j\). For \(j\le k-2\), both nonempty counts are at least \(2^{k-2}\); for \(j=k-1\), only the \(2^{k-1}\)-sized label occurs outside \(W\). Unary candidates outside \(W\) number \(2^k-2^j\ge2^{k-1}\). Thus every actual candidate constraint has more than five choices for \(k\ge6\). The adaptive sparse-constraint transporter finds no admissible small constraint and returns NOT_APPLICABLE.

The small-index relation transporter explicitly rejects this case because its relation graph has maximum degree \(2^{k-1}>5\). Thus the algorithm reaches the exact GL fallback.

## 7. The GL fallback enumerates every basis

Every unary bucket contains all \(N\) nonzero vectors. The exact fallback does not prune partial bases; it visits every ordered linearly independent \(k\)-tuple of target vectors, and checks the full binary table only after the basis image has been specified.

The number of visited tuples is exactly
\[
|GL(k,2)|
=\prod_{j=0}^{k-1}(2^k-2^j)
=2^{k^2+O(1)}.
\]
Therefore
\[
T(P_t,Q_t)\ge 2^{k^2+O(1)}.
\]
Since
\[
\log_2 n_t=2k+O(1),
\]
we obtain
\[
T(P_t,Q_t)\ge 2^{\Omega((\log n_t)^2)}
=n_t^{\Omega(\log n_t)}.
\]

The sequence uses odd \(t\), so consecutive admissible \(k=2t\) differ by four and consecutive \(n_t\) differ by a bounded factor. For an arbitrary sufficiently large order \(n\), choose the largest admissible \(n_t\le n\) and add \(n-n_t\) isolated vertices to both graphs. The outer component matcher must still compare the unique large PointLine component, and \(n_t=\Theta(n)\). Hence the lower bound extends from the subsequence to the worst-case function for all sufficiently large \(n\):
\[
\boxed{W(n)\ge 2^{\Omega((\log n)^2)}.}
\]

## 8. The outer Graph/Compare driver reaches this PointLine instance

The physical graph has four vertex roles:

- one root \(z\);
- one line vertex for each two-dimensional subspace of \(V\);
- one point vertex \(p_q\) for every nonzero \(q\in V\);
- one private mate \(v_q\) for every nonzero \(q\in V\).

Join the root to every line vertex, each line vertex to the three nonzero points on that line, each point \(p_q\) to its mate \(v_q\), and join private mates according to the private symplectic graph.

The degrees are
\[
\deg(z)=\frac{N(N-1)}6,\quad
\deg(\text{line})=4,\quad
\deg(p_q)=2^{k-1},\quad
\deg(v_q)=2^{k-1}+1.
\]
For \(k\ge6\), these four degrees are distinct and the root is the unique maximum-degree vertex. The graph is connected and nonregular. Thus the outer component step sees one component, the regular-cloud recognizer rejects, and PointLineCoordinates succeeds: the distance layers from the root are exactly line, point, and private-mate layers. The same is true for the target because its private graph is only relabeled.

The same physical vertex numbering is used in both graphs: give the root the first id, then line vertices, then point vertices, then private mates. Order the first line vertices by
\[
\langle e_1,e_2\rangle,\langle e_1,e_3\rangle,\ldots,\langle e_1,e_k\rangle,
\]
then the remaining lines. Order the point vertices by
\[
e_1,e_2,e_1+e_2,e_3,e_1+e_3,\ldots,e_k,e_1+e_k,
\]
then the remaining points. When the layer scan visits line vertices and their point neighbors in physical-id order, it first discovers the point list in the displayed order. The coordinate-recovery expansion therefore selects \(e_1,\ldots,e_k\) as its basis. In particular the first \(t\) basis vectors span \(U\), as required by the signature-search argument.

The outer Compare routine tries PointLineCoordinates immediately after the cloud test and returns SolvePointLine when both sides pass. Triangle-fiber, dominant-table, twin, and spectral reductions occur later and are not reached. Hence the lower-bound input is a genuine input pair for the complete Graph/Compare driver, not merely a synthetic PointLine table.

For arbitrary sufficiently large \(n\), choose the largest admissible \(n_t\le n\) and add \(n-n_t\) isolated vertices to both graphs. In MatchComponents, component types are keyed by order and parent-color multiplicities; the unique large component on the target side is compared against the source hard component's representative, so the recursive Compare call on the hard pair is unavoidable. Since consecutive admissible values of \(t\) differ by two, the ratios \(n_{t+2}/n_t\) are bounded; hence \(n_t=\Theta(n)\). The same lower bound follows for all sufficiently large orders.

## 9. Matching the bounds

Combining the upper and lower bounds gives
\[
\boxed{W(n)=2^{\Theta((\log n)^2)}=n^{\Theta(\log n)}.}
\]

The theorem applies to the deterministic PointLine-GL branch in this repository branch, with the unbudgeted Bliss call disabled. It does not apply to the separate Bliss-backed variant, whose generic upper bound is \(2^{O(n\log n)}\) and for which this matching lower bound has not been established.

### Gold-cube subfamily: group known, recovery still open

For the explicit Gold-cube choice \(\sigma(\xi)=\xi^3\), the exact intersection
\[
GL(t,2)\cap\sigma^{-1}GL(t,2)\sigma
\]
is now classified as \(\Gamma L(1,2^t)\), of order \(t(2^t-1)\), with two generators. The corresponding full PointLine automorphism group is also known explicitly; see [gold-cube-group-intersection.md](gold-cube-group-intersection.md).

This does **not** invalidate the lower bound for the exhaustive-GL algorithm: that implementation still enumerates every ordered basis before it can discover the small group. It does identify a concrete way to beat the lower-bound family. The remaining step is to prove and implement the coordinate-free Jacobian rigid-probe recovery described in the Gold-cube note. Until its three-probe rigidity lemma is proved, it is a safe research prototype, not a complete polynomial-time terminal.

## 10. Optimization consequence

The tight bound is caused by a deliberate exhaustive \(GL(k,2)\) fallback. It is not a lower bound on the PointLine isomorphism problem. A better algorithm can and should try to beat it.

The family above is a concrete regression target. To improve the bound, replace enumeration of all \(GL(k,2)\) basis images by a stabilizer-chain or orbit-based transporter that processes the \(GL(U)\) action in compressed form. Any improved version must still return the exact cross-transporter and the full source automorphism group. Its upper and lower bounds must then be re-established for that modified control flow.
