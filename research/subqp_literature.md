# Literature audit for a strict `exp(o(log^2 n))` general-GI bound

**Audit date:** 2026-12-13.  This note records theorem statements found in
primary papers or the authors' arXiv records.  The input parameter `n` below is
the number of vertices of the two graphs.

## Status

I found no deterministic algorithm for *general* graph isomorphism with a
proved worst-case bound `exp(o((log n)^2))`, and no polynomial-time algorithm.
The strongest directly relevant general-graph statement located in this audit is
the November 2026 preprint by Hajiaghayi and JafariRaviz.  It gives

\[
  n^{O(\log n)}=\exp(O((\log n)^2)),
\]

which has a quadratic logarithmic exponent and therefore does not imply the
requested little-o bound.  Earlier Babai and Helfgott--Bajpai--Dona results
give quasipolynomial bounds but do not provide a strict subquadratic-log
exponent either.

### Hajiaghayi--JafariRaviz (2026)

The authors' arXiv record is
[arXiv:2611.01399](https://arxiv.org/abs/2611.01399), version 2 (10 Nov
2026), *Deterministic `n^{O(log n)}` Graph Isomorphism Algorithm via Inherited
Decompositions*.  Its abstract states a deterministic `n^{O(log n)}`-time
algorithm for graph isomorphism on general graphs, and more generally an
`n^{O(log d)}` bound for maximum degree `d`.  The construction returns an
isomorphism and generators for the full automorphism group.  The stated
recurrence has quadratic logarithmic cost.  For unrestricted graphs `d<n`, so
the general bound is exactly `exp(O(log^2 n))`; the paper does not state
`exp(o(log^2 n))`.

This is a worst-case theorem, rather than an average-case or bounded-degree
claim.  It is useful as the current baseline, but it cannot be used as the
requested strict target without a new proof that lowers the exponent.

### Babai and Helfgott--Bajpai--Dona

Babai's source record
[arXiv:1512.03547](https://arxiv.org/abs/1512.03547) proves quasipolynomial
time for GI, string isomorphism, and coset intersection.  The abstract only
claims `exp((log n)^{O(1)})`; it does not assert a little-o quadratic exponent.
Helfgott, Bajpai, and Dona's
[arXiv:1710.04574](https://arxiv.org/abs/1710.04574) gives an explicit
quasipolynomial presentation of the same framework.  Neither source supplies
a general-GI `exp(o(log^2 n))` theorem.

## A tempting 2026 group-isomorphism route does not give a graph-input bound

Xiaorui Sun's preprint
[arXiv:2611.05920](https://arxiv.org/abs/2611.05920), *Faster Isomorphism for
Groups of Class 2* (4 Nov 2026), states the following theorem in its abstract:
for groups of nilpotency class 2 given by Cayley tables, isomorphism can be
tested in time

\[
  N^{O((\log N)^{25/26}\log\log N)},
\]

where `N` is the group order.  This is
`exp(O((log N)^{51/26} log log N))`, which is strictly subquadratic in `log N`.
The theorem is about class-2 groups, not about graph isomorphism.

The standard graph-to-group reduction is the Baer--Lovász--Tutte (BLT)
construction.  He and Qiao, *On the Baer--Lovász--Tutte construction of groups
from graphs* ([arXiv:2003.07200](https://arxiv.org/abs/2003.07200)), state that
for an odd prime `p`, an `n`-vertex graph with `m` edges is mapped to an
exponent-`p`, class-2 group `P_G` with

\[
  P_G=\mathbb F_p^n\times\mathbb F_p^m,
  \qquad |P_G|=p^{n+m}.
\]

Writing `A_G=span{A_ij:{i,j}\in E}` for the edge elementary alternating
matrices, choose a basis `A_1,...,A_m` and define
`phi(v,u)=(v^T A_1u,...,v^T A_mu)^T`.  The product is

\[
 (v_1,u_1)(v_2,u_2)=
 (v_1+v_2,\,u_1+u_2+\tfrac12\phi(v_1,v_2)).
\]

Theorem 1.1 of the He--Qiao paper says

\[
  G\cong H \quad\Longleftrightarrow\quad P_G\cong P_H.
\]

For dense graphs `m=Theta(n^2)`, hence `log |P_G|=Theta(n^2)`.  Directly
composing Sun's group algorithm with BLT gives

\[
\begin{aligned}
 |P_G|^{O((\log|P_G|)^{25/26}\log\log|P_G|)}
 &=\exp\!\left(O((\log|P_G|)^{51/26}\log\log|P_G|)\right)\\
 &=\exp\!\left(O(n^{51/13}\log n)\right),
\end{aligned}
\]

on dense `n`-vertex graphs.  This is not a bound in
`exp(o(log^2 n))`, so the class-2 theorem does not solve the graph problem.

### Information-theoretic obstruction to a polynomial-size BLT-style group

The group-order blowup cannot simply be removed while preserving an
isomorphism-reflecting encoding into fixed-prime class-2 exponent-`p` groups.
Here is a counting bound, included to make the obstruction quantitative.

Let `a=dim(P/[P,P])`, `b=dim([P,P])`, and `d=a+b`, so `|P|=p^d`.  Such a
group is specified (before quotienting by isomorphism) by an alternating map
`\wedge^2 F_p^a -> F_p^b`, and there are at most

\[
  p^{b\binom a2}\le p^{2d^3/27}
\]

such maps.  (The maximum of `(d-a)a^2/2` occurs at `a=2d/3`.)  Thus the
number of isomorphism types of these groups of order `p^d` is no larger than
`p^{2d^3/27}`.  On the other hand, the number of isomorphism classes of
`n`-vertex graphs is at least
`2^{\binom n2}/n! = exp(Theta(n^2))`.  Any fixed-prime map that satisfies
`G isomorphic to H iff P_G isomorphic to P_H` therefore needs

\[
  d=\Omega(n^{2/3}).
\]

In particular, a polynomial-order (`d=O(log n)`) class-2 group encoding of all
graphs is impossible by this elementary count.  The bound does not prove that
all possible direct graph algorithms need this much state, and it is not a
complexity lower bound.  It does show why simply applying a fast
group-isomorphism theorem to a compressed BLT output cannot yield the requested
graph-input bound.

## Consequence for the second-phase target

The audited results leave the second-phase target open.  A valid submission
would need a new general-graph argument that improves the
Hajiaghayi--JafariRaviz quadratic-logarithmic recurrence to a strict
little-o exponent (or a polynomial algorithm), with a complete deterministic
correctness and bit-time proof.  The class-2 group theorem is a genuine
subquadratic result in the *group-order logarithm*, but the BLT reduction has
`log |P_G|=Theta(n^2)` on dense graphs and therefore cannot be counted as a
graph-input subquadratic algorithm.

