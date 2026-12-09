# Tight worst-case bound after adding the x^5 Gold-power terminal

## Scope and frozen dispatcher

The raw-graph terminal now recognizes both Gold powers
\[
G_i(x)=x^{2^i+1},\qquad i\in\{1,2\},
\]
corresponding to \(x^3\) and \(x^5\). The frozen PointLine hybrid runs:

1. the verified raw-graph Gold-power terminal for \(i=1\), then \(i=2\);
2. the optional partial-symplectic-component terminal;
3. the quadratic Lagrangian-fiber terminal;
4. the exact adaptive PointLine search with joint 1-WL, rarest-signature pivots, and certified stabilizer-orbit pruning.

A declined specialization is never interpreted as non-isomorphism. The adaptive search returns a verified transporter, a generating set for the complete source automorphism group, and its exact order.

This note replaces the former \(x^5\) hard family, which is now handled by the \(i=2\) Gold terminal. The new hard family is \(x^9=G_3\). The theorem concerns this frozen PointLine algorithm, not Graph Isomorphism in general.

## 1. The replacement \(x^9\) PointLine family

Let \(t\ge7\) be prime, \(K=\mathbb F_{2^t}\), \(q=2^t\), and \(V=U\oplus U^*\cong K\oplus K\). Use the standard symplectic form
\[
\omega((u,\xi),(v,\eta))=\operatorname{Tr}(\xi v+\eta u).
\]
Since \(t\) is odd and not divisible by \(3\), \(9\nmid 2^t-1\), so \(x\mapsto x^9\) permutes \(K\). Define
\[
\pi_9(u,\xi)=(u,\xi^9),\qquad
q\sim r\iff\omega(\pi_9(q),\pi_9(r))=1.
\]
Construct the usual binary PointLine graph on \(V\), with constant unary and line colors and this private relation on the private mates. Let \(P_t^{(9)}\) be this graph and \(Q_t^{(9)}\) its copy whose private relation is pulled back by the symplectic shear
\[
\rho(u,\xi)=(u+\xi,\xi).
\]
The chosen dual bases make the cross-block pairing symmetric, so \(\rho\) is symplectic. Thus \(\rho\) is a PointLine isomorphism. The two inputs are distinct: otherwise conjugating \(\rho\) by \(\pi_9\) would make the nonlinear map \((u,\eta)\mapsto(u+(\cdot)^{1/9}(\eta),\eta)\) a linear symplectic map, forcing \(x^9\) to be linear.

The number of nonzero vectors is \(N=q^2-1\), and the raw graph order is
\[
n_t=1+\frac{N(N-1)}6+2N=\Theta(N^2)=\Theta(q^4).
\]
Hence
\[
\log_2 n_t=4t+O(1).
\]
For arbitrary sufficiently large graph orders \(n\), Bertrand's postulate supplies a prime \(t=\Theta(\log n)\) with \(n_t\le n\); padding both inputs by isolated vertices preserves the unique large PointLine component. Thus the lower bound below extends to all sufficiently large orders, up to constant factors in the exponent.

## 2. Both Gold-power terminals decline

For Gold functions \(G_i(x)=x^{2^i+1}\) with \(\gcd(i,t)=1\), the linear-equivalence classification gives
\[
G_i\sim_{\rm lin}G_j
\quad\Longleftrightarrow\quad
i\equiv j\ \text{or}\ i\equiv-j\pmod t.
\]
This is the Gold EL-equivalence classification of Kaspers (Theorem 5.1 and Corollary 5.14; see the Kaspers thesis).

Here the quotient is \(G_3(x)=x^9\). For prime \(t\ge7\),
\[
3\not\equiv \pm1,\pm2\pmod t.
\]
Therefore \(x^9\) is not linearly equivalent to either \(x^3\) or \(x^5\), so both Gold-power source-group certificates safely decline.

## 3. The quadratic Lagrangian-fiber terminal declines

The quadratic-fiber recognizer requires a hyperplane of inputs \(x\) on which the polar operator
\[
J_\sigma(x)y=\sigma(x+y)+\sigma(x)+\sigma(y)+\sigma(0)
\]
has rank at most one.

For \(\sigma_9(x)=x^9\),
\[
J_{\sigma_9}(x)y=x^8y+xy^8.
\]
For \(x\ne0\), write \(y=xz\). The kernel is
\[
\{xz:z^8+z=0\}.
\]
Since \(t\) is prime and greater than \(3\), the fixed field of Frobenius-cubing is \(\mathbb F_2\). Thus \(z^8=z\) has exactly the two roots \(0,1\), the kernel has dimension one, and
\[
\operatorname{rank}J_{\sigma_9}(x)=t-1>1
\quad (x\ne0).
\]
The rank-at-most-one set is therefore \(\{0\}\), not a hyperplane. The quadratic Lagrangian-fiber recognizer returns NOT_APPLICABLE.

## 4. The symplectic transvection paths decline

If a nonzero translation were conjugated to a translation by \(\sigma_9\), there would be nonzero \(b,c\) with
\[
\sigma_9(x+c)+\sigma_9(x)=b
\quad\text{for every }x.
\]
But
\[
(x+c)^9+x^9=cx^8+c^8x+c^9,
\]
a nonconstant polynomial of degree eight, less than \(2^t\). It cannot be constant on \(K\). Thus no nonzero translation is conjugated to a translation.

The transvection calculation then forces every direction passing the PointLine additivity test to lie in \(U\). Since \(U\) is totally isotropic, the true-direction graph has no nondegenerate component. Both the partial symplectic-component and full true-transvection terminals decline.

## 5. Exact linear automorphism group and orbit-pruning limit

The complete linear PointLine automorphism group of the \(x^9\) family is
\[
G_9=
\left\{
(u,\xi)\longmapsto
(a^{-9}u^{2^j},a\xi^{2^j})
:\ a\in K^\times,\ j\in\mathbb Z/t\mathbb Z
\right\},
\qquad |G_9|=t(2^t-1).
\]
To see why no extra symmetric-shear kernel occurs, note that the polar map is
\[
\beta_9(x,y)=x^8y+xy^8.
\]
For \(x\ne0\), putting \(y=xz\) gives
\[
\beta_9(x,xz)=x^9(z+z^8).
\]
The image of \(z\mapsto z+z^8\) is the trace-zero hyperplane because its kernel is \(\mathbb F_2\). Since \(x^9\) permutes \(K^\times\), these images include distinct hyperplanes and span \(K\). Therefore a symmetric shear \(S\) with \(S\beta_9=0\) must be zero. The remaining diagonal blocks are exactly the Gold EL-equivalence stabilizer for exponent index \(3\), which has the displayed semilinear form and order.

The group \(G_9\) acts transitively on \(U\setminus\{0\}\), since \(a\mapsto a^{-9}\) permutes \(K^\times\). This also proves that all nonzero \(U\)-vectors have the same joint 1-WL color. The larger nonlinear symplectic-conjugacy action
\[
(u,\xi)\longmapsto
\left(Cu,\bigl(C^{-\mathsf T}(\xi^9)\bigr)^{1/9}\right),
\qquad C\in GL(t,2),
\]
also preserves the private relation and witnesses this WL indistinguishability. It is not used for transporter orbit pruning: the search prunes only under verified linear automorphisms.

The adaptive search uses the pointwise stabilizer of the current target span. Every orbit it can use has size at most \(|G_9|=t(2^t-1)\). The action of \(G_9\) on the set of full cross-transporters is free: if \(g\circ f=f\) for a bijective transporter \(f\), then \(g\) is the identity. Hence orbit pruning can identify at most \(t(2^t-1)\) full transporter maps at a time.

## 6. The \(x^9\) family forces quasi-polynomial search

Let \(W\le U\) be a current source subspace of dimension \(j<t\), and suppose the current target span \(W'\) also lies in \(U\). On \(U\), \(\pi_9(u,0)=(u,0)\); the subspace is totally isotropic, and all unary values and all private binary values between distinct vectors in \(U\) are constant.

For a source vector \(d=(u,\xi)\), its binary signature against \(W\) is
\[
w\longmapsto \operatorname{Tr}(\xi^9w).
\]
Because \(x\mapsto x^9\) is a permutation, each functional on \(W\) has exactly \(2^{t-j}\) preimages \(\xi\). With the free \(u\)-coordinate, each signature class contains \(2^{2t-j}\) vectors before excluding the current span. The zero-signature class loses the \(2^j\) vectors in \(W\), so it is strictly smaller than every nonzero-signature class. The rarest-signature pivot is therefore zero-signature; numeric tie-breaking selects the smallest vector outside \(W\), which is the next low-bit basis vector in \(U\).

Joint 1-WL does not remove any \(U\)-candidate: the nonzero \(U\)-vectors lie in one orbit under the relation-preserving symplectic-conjugacy action above. Every \(y\in U\setminus W'\) has zero signature, and the complete extension table on the enlarged subspaces still agrees. Thus the unpruned local search contains all
\[
|GL(t,2)|=\prod_{j=0}^{t-1}(2^t-2^j)
=2^{t^2+O(1)}
\]
ordered basis maps \(U\to U\).

The new stabilizer-orbit pruning can identify only maps in the same orbit of the verified linear target automorphism group \(G_9\), of order \(t(2^t-1)\). Consequently at least
\[
\frac{|GL(t,2)|}{t(2^t-1)}
=2^{t^2-O(t)}
\]
representative branches remain. The pointwise-stabilizer restriction used by the implementation can only make these orbits smaller. Therefore the orbit-pruned adaptive fallback still has a worst-case lower bound \(2^{\Omega(t^2)}\) on this family.

## 7. Matching upper and lower bounds

The adaptive search has at most \(|GL(2t,2)|=2^{4t^2+O(1)}\) basis maps, with polynomial work per explored node and explicit orbit/group-maintenance costs bounded by the per-input expression in the adaptive-search analysis. Since \(\log n=4t+O(1)\), this gives
\[
W_{\rm hybrid}(n)\le 2^{O((\log n)^2)}.
\]
The \(x^9\) family gives the matching lower bound
\[
W_{\rm hybrid}(n)\ge 2^{\Omega((\log n)^2)}.
\]
Thus, for this frozen hybrid,
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}
=n^{\Theta(\log n)}.}
\]
This is a tight bound for the specified PointLine algorithm, not for GI itself. The \(x^3\) and \(x^5\) Gold-power families now receive their specialized terminals; \(x^9\) is the replacement worst-case family.

## Regression

Run:

\`\`\`bash
python3 experiments/test_x5_hybrid_hard_family.py
python3 experiments/test_x9_hybrid_hard_family.py
python3 experiments/test_adaptive_pointline_search.py
\`\`\`

The \(x^5\) test verifies that the generalized Gold-power terminal accepts exponent index \(2\) and recovers the group of order \(t(2^t-1)\). The \(x^9\) test verifies permutation behavior, the full \(t-1\) polar-rank profile, failure of the quadratic-fiber rank-one condition, and the translation-conjugacy obstruction.
