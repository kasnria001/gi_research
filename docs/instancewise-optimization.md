# Instance-sensitive PointLine optimization: theorem audit and next bound

## Scope and version

This note audits the control flow at commit \`a79b960c5b9c521c7fb53294576f42f64e3f6611\` on \`pointline-gold-cube\`.

The active pseudocode in \`docs/point-line.md\` calls
\`QuadraticLagrangianFiberTransport\` before constructing the pending basis cases
and before \`EnumerateAllLinearPointLineTransports\`. The Gold-cube terminal is
specified in \`docs/gold-cube-group-intersection.md\`, including quotient
canonicalization, the three-probe rigidity lemma, the physical lift, and the
complete source-group generators.

By contrast, \`docs/tight-worst-case-bound.md\` analyzes a control flow whose
first specialized call is \`PartialSymplecticComponentTransport\`, and whose
next stages go through the signature and sparse paths directly to exhaustive
GL enumeration. Its lower-bound construction is itself a Gold-cube fiber
construction. Consequently that construction is not a lower bound for the
newer control flow if the Gold-cube terminal is implemented and reached as
specified.

The old theorem remains valid for the explicitly stated legacy
PointLine-GL algorithm. It must not be quoted as a matching lower bound for
the Gold-cube-augmented algorithm.

## Instance-sensitive bound

Let \(q=2^t\), let \(N=q^2-1\) be the number of nonzero vectors in the
\(2t\)-dimensional PointLine address space, and let \(n=\Theta(N^2)=\Theta(q^4)\)
be the physical graph order in the Gold-cube family.

The Gold-cube recognition route has the following deterministic work budget,
provided all of its algebraic preconditions are verified:

1. Recover the observed symplectic addresses and the additive-root subspace.
   The direct all-shifts test costs \(O(N^2)\) field/bit operations up to
   polynomial factors in \(t\).
2. Construct the quotient truth table of size \(q\).
3. Search for a rigid source probe triple and enumerate target triples.
   There are at most \(q^3\) ordered triples. Each Jacobian system has
   \(2t^2\) binary unknowns and polynomially many equations; exact
   elimination and a full truth-table check cost \(\operatorname{poly}(t)q\)
   per candidate.
4. Solve the linear fiber-offset equations and construct the physical lift.
   These are polynomial in \(q,t\), followed by exact verification of the
   transporter and the two source generators.

Thus the conservative bound for this certified terminal is
\[
T_{\rm Gold}(n)=O(q^4\operatorname{poly}(t))
              =O(n\operatorname{polylog}n).
\]
This is an input-family guarantee: it applies when the recovered quotient is
linearly equivalent to \(x^3\), the rigid-probe search succeeds, the fiber
equations are consistent, and the final physical verification passes.

For an arbitrary PointLine input, the safe control flow is:

- run the certified Gold-cube terminal;
- return its answer only after verifying the complete physical transporter
  and the full source automorphism generators;
- on every unsupported or failed precondition, continue to the exact
  general transporter.

If the exact fallback enumerates \(GL(k,2)\), where \(k=\Theta(\log n)\),
then the resulting certified per-input envelope is
\[
T(P,Q)\le T_{\rm GoldCheck}(P,Q)
 + {\bf1}_{\{\text{Gold terminal declines}\}}
   \,2^{O((\log n)^2)}\operatorname{poly}(n).
\]
In particular, recognized Gold-cube instances receive a polynomial bound,
while all other instances retain the legacy quasi-polynomial bound. This
does not by itself improve the worst-case upper bound of the hybrid.

## What is and is not proved

The Gold-cube group-intersection classification and the three-probe rigidity
argument are mathematical statements in
\`docs/gold-cube-group-intersection.md\`. They do not establish a polynomial
algorithm for arbitrary quadratic APN permutations, arbitrary PointLine
tables, or Graph Isomorphism in general.

The family used in the legacy lower-bound proof is a Gold-cube family. It
therefore cannot establish a lower bound for a hybrid that correctly
recognizes and solves that family before exhaustive GL enumeration.

The branch now includes executable quotient-level stages:
\`gi_research/pointline_quotient.py\` finds and verifies the additive-root
Lagrangian and constructs the quotient truth table;
\`gi_research/quadratic_jacobian.py\` validates quadraticity, searches for a
rigid probe triple, performs GF(2) elimination, and verifies the full truth
table; and \`gi_research/pointline_quotient_transport.py\` composes the two
sides into a verified quotient linear equivalence. The regression scripts
\`experiments/test_pointline_quotient.py\`,
\`experiments/test_quadratic_jacobian.py\`, and
\`experiments/test_pointline_quotient_transport.py\` cover these stages.
The branch now also contains \`gi_research/pointline_fiber_lift.py\`,
\`gi_research/pointline_graph_lift.py\`, and the raw-graph entry module
\`gi_research/pointline_graph.py\`. The latter recognizes the rooted PointLine
layers directly from an adjacency-list graph, recovers the private
symplectic-address table, invokes the quotient/fiber stages, lifts the
transporter to all graph roles, and returns two verified source automorphism
generators with group order \(t(2^t-1)\). The end-to-end regression
\`experiments/test_pointline_graph.py\` constructs a non-identical isomorphic
Gold-cube graph pair and checks the raw adjacency map and group order. The
general \`Graph/Compare\` driver is still not wired to this specialized
terminal; callers must invoke it for the certified Gold-cube family and
continue to the exact general fallback whenever it declines.

Accordingly, the following claims are justified:

- Legacy algorithm: \(W_{\rm legacy}(n)=2^{\Theta((\log n)^2)}\), under the
  exact control flow and bit-cost assumptions in
  \`docs/tight-worst-case-bound.md\`.
- Gold-cube subfamily: a deterministic polynomial-time raw-graph recognition,
  transporter, and source-group route is now executable as a standalone
  specialized terminal. The end-to-end finite regression covers (t=3);
  the asymptotic correctness and complexity rely on the stated algebraic
  classification and rigidity proofs.
- Gold-cube-augmented hybrid: upper bound
  \(2^{O((\log n)^2)}\), with a polynomial bound on certified Gold-cube
  instances.

## Updated hybrid bound

The branch has an explicit per-input dispatcher in
\`gi_research/pointline_hybrid.py\`:

1. verified raw-graph Gold-cube terminal;
2. optional partial symplectic-component terminal;
3. built-in quadratic Lagrangian-fiber terminal;
4. adaptive exact PointLine search.

A decline is never treated as a non-isomorphism answer. The per-input running
time is
\[
T(P,Q)=T_{\rm Gold}(P,Q)
+\mathbf1_{\{\neg G\}}\left(
T_{\rm partial}(P,Q)
+\mathbf1_{\{\neg P\}}\left(
T_{\rm quadratic}(P,Q)
+\mathbf1_{\{\neg Q\}}T_{\rm adaptive}(P,Q)
\right)\right).
\]

The adaptive exact search checks complete unary/binary tables on each growing
subspace, so every true transporter survives and every accepted leaf is
verified. If \(\rho_j(P,Q)\) is the maximum surviving branching factor at
depth \(j\), its node count is at most
\[
1+\sum_{j=0}^{k-1}\prod_{i=0}^{j}\rho_i(P,Q),
\qquad \rho_j\le2^k-2^j.
\]
For uniquely colored inputs, \(\rho_j=1\), giving only \(O(k)\) search nodes.
The worst-case upper bound remains \(2^{O((\log n)^2)}\).

The old \(x^3\) lower-bound family is handled by the Gold terminal. The
replacement \(x^5\) family declines the Gold and quadratic-fiber certificates
and forces an adaptive-search subtree of size \(|GL(t,2)|\). Thus the frozen
hybrid has the matching bound
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}}.
\]
The proof is in [gold-augmented-tight-bound.md](gold-augmented-tight-bound.md).

The executable regressions include:
- \`experiments/test_pointline_graph.py\`: raw-graph Gold transport and
  uniquely colored adaptive raw-graph fallback;
- \`experiments/test_x5_hybrid_hard_family.py\`: \(x^5\) fast-path rejection;
- \`experiments/test_adaptive_pointline_search.py\`: exactness, full small
  automorphism groups, and instance-sensitive pruning;
- \`experiments/test_pointline_hybrid_dispatch.py\`: dispatcher order and
  safe decline behavior.

**Implementation boundary:** the Gold raw-graph terminal and adaptive exact
PointLine fallback are implemented. Partial-symplectic and quadratic-fiber
terminals are callback hooks. The outer \`Graph/Compare\` driver remains
specified by the repository pseudocode rather than packaged as a general
end-to-end GI executable. The tight-bound theorem is for the frozen
PointLine hybrid, not for GI itself.

## Next algorithmic target

The next useful generalization is not another exhaustive enumeration of
\(GL(k,2)\). It is a certified quadratic-quotient terminal:

1. Detect quadraticity and APN/permutation conditions directly from the
   recovered quotient table.
2. Recover the complete linear-equivalence class using Jacobian systems and
   probe tuples, with a deterministic budget and a proof of completeness.
3. Identify algebraic families whose stabilizers have compact generators
   (Gold is the first case), and return the complete transporter coset rather
   than one witness.
4. Reject unsupported families without pruning any valid transporter, then
   continue to the exact general fallback.

For every new family, prove both directions: every genuine input isomorphism
survives the canonicalization, and every accepted canonical map lifts to a
valid physical isomorphism. The returned source generators must generate the
whole source automorphism group, including the kernel of the quotient action.

A future tight-bound theorem must specify one frozen algorithm version,
include every fast path in its order, charge all recognition and verification
costs, and give a lower-bound family that actually reaches the final fallback.
