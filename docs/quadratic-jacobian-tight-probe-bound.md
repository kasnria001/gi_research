# Quadratic Jacobian recovery: optimized verifier and tight probe bound

The module \`gi_research/quadratic_jacobian.py\` recovers invertible binary
matrices \(A,B\) satisfying
\[
G(x)=A(F(Bx))
\]
for quadratic maps \(F,G:\mathbb F_2^t\to\mathbb F_2^t\).

## Exact quadratic verification in \(O(t^2)\) evaluations

The previous implementation scanned all \(2^t\) table entries for every
candidate pair. This is unnecessary once both input tables have been
certified to have algebraic degree at most two.

A Boolean polynomial \(P:\mathbb F_2^t\to\mathbb F_2^t\) of degree at most
two is uniquely determined by its values at
\[
0,\quad e_i,\quad e_i+e_j\quad(1\le i<j\le t).
\]
Indeed, for each output coordinate its algebraic normal form is
\[
P(x)=c+\sum_i a_i x_i+\sum_{i<j}b_{ij}x_ix_j.
\]
The value at zero determines \(c\); the values at \(e_i\) determine \(a_i\);
and the values at \(e_i+e_j\) determine \(b_{ij}\). Since \(A\circ F\circ B\)
is also quadratic, equality on this interpolation set proves equality on
the entire domain.

The verifier therefore uses \(1+t+\binom t2=O(t^2)\) function evaluations,
instead of \(2^t\). This is an exact identity test, not randomized sampling.

## Completeness

Suppose the source \(F\) has an ordered independent triple
\(w=(w_1,w_2,w_3)\) for which
\[
XJ_F(w_i)=J_F(w_i)Y,\qquad Yw_i=w_i
\]
has the unique solution \((X,Y)=(I,I)\). The algorithm deterministically
finds such a triple by enumerating independent triples.

If \(G=A_0\circ F\circ B_0\), then the target triple
\(v_i=B_0^{-1}w_i\) occurs in the target enumeration. The pair
\((A_0^{-1},B_0)\) solves its system. The change of variables
\[
(X,Y)\mapsto(XA_0,YB_0^{-1})
\]
maps that solution space bijectively to the rigid identity solution space,
so the target system has exactly one solution and it is the true pair.
Invertibility is checked, then the quadratic interpolation verifier proves
the full function identity. Conversely, any returned pair is invertible
and satisfies the identity on a determining set, hence everywhere.

## Upper bound

The number of ordered independent triples is
\[
(q-1)(q-2)(q-4)<q^3,\qquad q=2^t.
\]
Each probe system has \(2t^2\) unknowns and \(O(t^2)\) equations.
Construction and exact elimination cost \(\operatorname{poly}(t)\);
candidate verification costs \(O(t^2)\) evaluations. Both source rigid-triple
search and target-triple search therefore take
\[
O(q^3\operatorname{poly}(t)).
\]

This replaces the former conservative \(O(q^4\operatorname{poly}(t))\)
bound. For a Gold-cube PointLine instance with raw graph order
\(n=\Theta(q^4)\), the quotient recovery stage is now
\[
O(n^{3/4}\operatorname{polylog}n).
\]

## Matching probe-count lower bound for Gold-cube inputs

For odd \(t\ge5\), the Gold-cube linear-equivalence stabilizer has exact
order
\[
g=t(q-1).
\]
Fix a rigid source triple \(w\). Every genuine equivalence from a fixed
source Gold map to a target map corresponds to an element of one coset of
this stabilizer. Rigidity implies the stabilizer acts freely on ordered
independent triples: an element fixing all three points would solve the
rigid identity system and hence be the identity. Thus the orbit of the
true target triple has exactly \(g\) members.

Choose an invertible input change \(B_0\) that sends the lexicographically
last ordered independent triple to \(w\), and set
\(G=A_0\circ F\circ B_0\). The successful target triples are precisely the
\(g\)-element orbit of that last triple. Since all of them lie among the last
\(g\) positions of the enumeration, the deterministic target loop must
process at least
\[
(q-1)(q-2)(q-4)-g+1
=q^3-O(tq)
=\Omega(q^3)
\]
candidate triples before it can return. Therefore the target-probe count is
\(\Theta(q^3)\) on this explicit family. Together with the upper bound, the
probe-enumeration complexity is tight; the bit-operation bound is
\(O(q^3\operatorname{poly}(t))\), i.e. tight up to polynomial factors in
\(\log q\).

The lower bound concerns the specified deterministic triple-enumeration
algorithm and its probe-count model. It is not a lower bound for all possible
algorithms for quadratic equivalence.

## Regression

The existing tests still verify every returned equivalence on the complete
truth table, independently of the optimized interpolation check. Run
\`python3 experiments/test_quadratic_jacobian.py\`.
