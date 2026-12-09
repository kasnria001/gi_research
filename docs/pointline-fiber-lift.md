# PointLine linear fiber-offset lift

The module \`gi_research/pointline_fiber_lift.py\` implements the next stage
after paired quotient recovery. It solves the linear fiber-offset equations
and constructs a linear map between the two physical vector coordinate
spaces.

## Fiber normalization

For a recovered additive-root basis \(r_1,\ldots,r_t\), let
\(l_i=\alpha(r_i)\). The module constructs an isotropic dual basis
\(m_1,\ldots,m_t\) satisfying
\[
\omega(l_i,m_j)=\delta_{ij},\qquad
\omega(m_i,m_j)=0.
\]
For each quotient representative \(s(z)\), write
\[
\alpha(s(z))=(\gamma(z),F(z))
\]
in the symplectic coordinates defined by \((l_i,m_i)\). The fiber
normalization seeks a matrix \(M\) and a symmetric matrix \(H\) such that
\[
\gamma(z)+Mz=HF(z)
\quad\text{for every }z\in\mathbb F_2^t.
\]
All entries of \(M\) and the upper triangle of \(H\) are unknowns in one
linear system over \(\mathbb F_2\). The implementation solves the system,
checks symmetry, and independently verifies every quotient input.

The resulting normal form is
\[
\alpha(a,z)=\theta_H\bigl(a+Mz,F(z)\bigr),
\qquad
\theta_H(u,v)=(u+Hv,v).
\]
Since \(H\) is symmetric, \(\theta_H\) is symplectic.

## Cross-instance vector map

Suppose quotient recovery returned invertible \(A,B\) with
\[
F_Q(z)=A(F_P(Bz)).
\]
The standard symplectic map between normalized quotient models is
\[
(a,z)\longmapsto(A^{-\mathsf T}a,B^{-1}z).
\]
Conjugating it by the two fiber coordinate changes gives
\[
T=N_{M_Q}^{-1}
  \begin{pmatrix}A^{-\mathsf T}&0\\0&B^{-1}\end{pmatrix}
  N_{M_P},
\qquad
N_M(a,z)=(a+Mz,z).
\]
The code constructs this map in the recovered physical bases, checks
bijectivity and linearity, then verifies every unary value and every
unordered distinct-pair entry of the supplied binary table. It returns
nothing if any check fails.

## What this stage proves

A successful result is an exact linear transporter of the supplied
PointLine vector tables. In particular, for the private relation defined by
the recovered symplectic forms, it preserves every pair. This is stronger
than merely matching the quotient functions.

The current module does **not** yet construct the corresponding raw graph
vertex permutation for the root, point, line, and private-mate vertices, nor
does it return the complete source automorphism group. Those remain required
before replacing the general PointLine fallback.

## Complexity

Let \(M_0=2^{2t}\) be the number of physical vectors and \(q=2^t\) the quotient
size. Fiber equation solving uses \(O(qt^2)\) equations and
\(O(t^2)\) unknowns, with polynomial-time binary elimination. The vector map
construction and complete binary-table verification cost
\(O(M_0^2\operatorname{poly}(t))\). For the standard PointLine encoding,
\(n=\Theta(M_0^2)\), so this stage is \(O(n\operatorname{polylog}n)\).

## Regression

Run:

\`\`\`bash
python3 experiments/test_pointline_fiber_lift.py
\`\`\`

The regression uses a nontrivial block-triangular physical coordinate change
and a hidden symplectic block swap, then verifies the resulting vector map
against every private binary relation entry for \(t=3,5\).
