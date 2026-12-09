# A new hard family for the Gold-augmented PointLine algorithm

## Purpose and frozen algorithm

The old tight-bound family used the Gold cube \(\sigma_3(x)=x^3\). That
family is now solved by the executable terminal in
\`gi_research/pointline_graph.py\), so it is no longer a valid worst-case
lower-bound family for the augmented algorithm.

This note gives a replacement family:
\[
\sigma_5(x)=x^5=x^{2^2+1}
\quad\text{on }\mathbb F_{2^t},\qquad t\ge5\text{ odd}.
\]
The frozen PointLine hybrid considered here runs, in order:

1. the raw-graph Gold-cube terminal, which returns only after full graph and
   source-group verification;
2. the partial symplectic-component terminal;
3. the quadratic Lagrangian-fiber recognizer described in
   \`docs/lagrangian-stabilizer-chain.md\`;
4. the full transvection, signature, sparse, and small-index procedures;
5. the exact exhaustive \(GL(k,2)\) transporter.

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
The map \(x\mapsto x^5\) is a permutation of \(K\), because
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
a linear symplectic map. This would force \(x\mapsto x^5\) to be linear,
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

## 2. The Gold-cube terminal declines

The terminal's final source-group certificate canonicalizes the quotient
against \(x^3\). The quotient in this family is linearly equivalent to
\(x^5\), not \(x^3\).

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
Therefore \(x^5\) is not linearly equivalent to \(x^3\), and the Gold-cube
source-group certificate declines. The earlier paired quotient recovery
may still find an equivalence between the two \(x^5\)-based inputs; the
terminal cannot return a Gold-cube group certificate and consequently
declines safely.

## 3. The quadratic Lagrangian-fiber terminal declines

The quadratic-fiber recognizer requires a hyperplane \(H\) of size
\(2^{t-1}\) consisting of inputs \(x\) for which the polar operator
\[
J_{\sigma}(x):y\longmapsto
\sigma(x+y)+\sigma(x)+\sigma(y)+\sigma(0)
\]
has rank at most one.

For \(\sigma_5(x)=x^5\),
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

## 4. The symplectic transvection paths decline

We use the same translation-conjugacy obstruction as in the cube family.
If
\[
\sigma_5^{-1}T_b\sigma_5=T_c,
\]
then \(\sigma_5(x+c)+\sigma_5(x)=b\) for all \(x\). But
\[
(x+c)^5+x^5=cx^4+c^4x+c^5.
\]
For \(c\ne0\) this is a nonconstant polynomial of degree four, strictly
less than \(2^t\), so it cannot be constant on \(K\). If \(c=0\), then
\(b=0\). Thus no nonzero translation is conjugated to a translation.

The transvection calculation in the tight-bound proof is unchanged: a
direction with nonzero \(U^*\)-component would force such a translation
conjugacy. Every transvection direction passing the PointLine additivity
test lies in \(U\), and \(U\) is totally isotropic. Consequently the partial
nondegenerate-component and full true-transvection terminals both decline.

## 5. The signature search still exceeds its budget

The private graph is a relabeling of the standard symplectic graph on
\(V\setminus\{0\}\), because \(\pi_5\) is a permutation. Therefore it has
the same strongly regular parameters
\[
N=2^k-1,\qquad d=2^{k-1},\qquad
\lambda=\mu=2^{k-2}.
\]
Joint 2-WL retains only diagonal, edge, and nonedge pair colors. All unary
values and line colors are constant.

For every \(A\in GL(U)\), the hidden symplectic map
\(g_A(u,\xi)=(Au,A^{-\mathsf T}\xi)\) preserves the private graph after
conjugation by \(\pi_5\). Composing with the cross shear \(\rho\) gives a
bijection that maps each affine block \(d+W\), for \(W\le U\), onto another
affine block and restricts on that block to an affine map with linear part
\(A|_W\):
\[
\psi_A(d+q)=\psi_A(d)+Aq,\qquad q\in W.
\]
It therefore preserves every complete block signature used by the
signature recursion. Every extension of a partial basis map inside \(U\)
is realized by some \(A\in GL(U)\), so the search tree contains at least
\[
|GL(t,2)|=\prod_{j=0}^{t-1}(2^t-2^j)
=2^{t^2+O(1)}
\]
nodes.

The explicit signature budget from the legacy algorithm is
\(B_k=N^{a_0+2}\), with
\(a_0=\lceil\log_2(4k+1)\rceil\). Its logarithm is \(O(k\log k)\),
whereas \(\log_2|GL(t,2)|=t^2+O(1)\). Thus the budget is exceeded for all
sufficiently large odd \(t\), and the signature terminal declines.

The sparse-constraint and small-index arguments are also unchanged: the
private graph remains strongly regular with degree \(2^{k-1}>5\), and the
same uniform pair-bucket counts prevent a small constraint from being
selected. The exact fallback is reached.

## 6. Matching lower bound for the augmented hybrid

The exact fallback visits every ordered basis of \(\mathbb F_2^k\), because
all unary colors are constant and no earlier terminal returns. It therefore
performs at least
\[
|GL(k,2)|=2^{k^2+O(1)}
=2^{\Omega((\log n_t)^2)}
\]
candidate work on this family.

The fallback upper bound remains
\[
T(n)\le 2^{O((\log n)^2)}.
\]
Combining the bounds gives, for the frozen Gold-augmented PointLine hybrid,
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}
=n^{\Theta(\log n)}.}
\]
The Gold terminal also gives an instance-sensitive bound:
\[
T(P,Q)\le
\begin{cases}
O(n\operatorname{polylog}n),&
\text{if the Gold-cube certificate succeeds},\\[2mm]
O(n\operatorname{polylog}n)+T_{\rm legacy}(P,Q),&
\text{otherwise}.
\end{cases}
\]
The \(x^5\) family shows that this hybrid's worst-case bound is still
quasi-polynomial, even though its Gold-cube instances are polynomial-time.

The lower bound is for this specified algorithm, not for the GI problem.
The end-to-end Gold-cube raw-graph terminal is executable. The full outer
\`Graph/Compare\` driver and the legacy exact fallback remain specified by
the repository pseudocode; this note does not claim that the whole repository
has become a general-purpose GI executable.
