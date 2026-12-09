# PointLine linear fiber-offset lift

The module \`gi_research/pointline_fiber_lift.py\` implements the lift after
paired quotient recovery. It solves the linear fiber-offset equations,
constructs a physical vector transporter, and can construct the complete
two-generator source automorphism group for a certified Gold-cube quotient.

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

The resulting symplectic normalizing coordinate map is
\[
C_{M,H}(a,z)=\bigl(a+Mz+HF(z),F(z)\bigr),
\]
where \(H\) is symmetric. The \(HF(z)\) term is essential: omitting it
produces incorrect physical transporters whenever the recovered symmetric
shear is nonzero.

## Cross-instance vector map

Suppose quotient recovery returned invertible \(A,B\) with
\[
F_Q(z)=A(F_P(Bz)).
\]
The standard symplectic map between normalized quotient models is
\[
(u,v)\longmapsto(A^{-\mathsf T}u,B^{-1}z).
\]
Conjugating by the two full fiber normalizations gives
\[
T=C_{M_Q,H_Q}^{-1}
  \begin{pmatrix}A^{-\mathsf T}&0\\0&B^{-1}\end{pmatrix}
  C_{M_P,H_P}.
\]
In coordinates, for source \((a,z)\), set
\[
u=a+M_Pz+H_PF_P(z),\qquad z'=B^{-1}z,
\]
then
\[
a'=A^{-\mathsf T}u+M_Qz'+H_QF_Q(z').
\]
The implementation constructs this map in the recovered physical bases,
checks bijectivity and linearity, then verifies every unary value and every
unordered distinct-pair entry of the supplied binary table. It returns
nothing if any check fails.

## Complete Gold-cube source group

For a quotient certified linearly equivalent to \(x\mapsto x^3\), the
function \`gold_cube_source_automorphism_generators\` canonicalizes the
quotient against the trace-coordinate Gold table, constructs the standard
two generators
\[
(u,\xi)\mapsto(\alpha^{-3}u,\alpha\xi),
\qquad
(u,\xi)\mapsto(u^2,\xi^2),
\]
and conjugates them through the recovered quotient and fiber coordinate
changes. Here \(\alpha\) is a primitive element of the supplied
\(\mathbb F_{2^t}\) representation. If no field polynomial is supplied, the terminal deterministically finds
an irreducible degree-\(t\) polynomial using Rabin's criterion; it then
finds and verifies a primitive element. The field polynomial and primitive
element are checked before use.

The Gold EL-equivalence classification proves that these two generators
generate the complete quotient stabilizer, of order
\[
t(2^t-1).
\]
The PointLine lift theorem in
\`docs/gold-cube-group-intersection.md\` proves there is no additional
symmetric-shear kernel. The implementation independently verifies each
lifted generator against the complete unary and binary tables before
returning it. An optional \`diagnostics=True\` argument returns a decline
reason for regression/debugging; production callers should treat any decline
as NOT_APPLICABLE and continue to the exact fallback.

## Raw graph vertex lift

\`gi_research/pointline_graph_lift.py\` maps each verified vector permutation
to the root, point, line, and private-mate vertex IDs. It uses the pair-to-line
lookup and verifies the complete role partition and bijection. The regression
also lifts both Gold generators to raw graph vertex maps.

## What is and is not covered

The modules now implement a connected Gold-cube quotient-to-vector-to-graph
lift on the supplied PointLine coordinate tables. They still do not implement
the complete raw-graph entry routine that discovers the PointLine layers and
recovers the symplectic address table from arbitrary adjacency input. The
caller must perform that recognition and must verify that the recovered
coordinate tables faithfully reconstruct the original graph. Unsupported
inputs must decline without affecting the exact general fallback.

## Complexity

Let \(M_0=2^{2t}\) be the number of physical vectors and \(q=2^t\) the quotient
size. Fiber equation solving uses \(O(qt^2)\) equations and \(O(t^2)\)
unknowns, with polynomial-time binary elimination. The vector map
construction and complete binary-table verification cost
\(O(M_0^2\operatorname{poly}(t))\). For the standard PointLine encoding,
\(n=\Theta(M_0^2)\), so these stages cost \(O(n\operatorname{polylog}n)\).
The Gold source group construction adds two exact vector maps and their
complete-table checks, within the same bound.

## Regression

Run:

\`\`\`bash
python3 experiments/test_pointline_fiber_lift.py
\`\`\`

The regression uses nontrivial physical coordinates and a hidden symplectic
block swap. It checks the full private binary table, raw graph role lifting,
both Gold source generators, and their generated group order for \(t=3,5\).
