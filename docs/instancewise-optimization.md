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

## Optimized instance-sensitive bound

Let \(q=2^t\), let \(N=q^2-1\) be the number of nonzero vectors in the
\(2t\)-dimensional PointLine address space, and let
\(n=\Theta(N^2)=\Theta(q^4)\) be the explicit raw graph order in the Gold-cube
family.

Two avoidable costs have now been removed.

1. **Additive-root extraction.** The observed address map is certified
   quadratic. Its additive-root subspace is the radical of its bilinear polar
   map. Solving the \(O(t^2)\)-equation homogeneous system and verifying the
   resulting basis costs \(O(q^2\operatorname{poly}(t))=O(N\operatorname{poly}(t))\),
   instead of testing all \(N\) shifts against all \(N\) inputs.
2. **Jacobian candidate verification.** Since both quotient maps are
   quadratic, equality is determined by \(0,e_i,e_i+e_j\). Each candidate
   now needs only \(O(t^2)\) function evaluations, rather than a full
   \(q\)-entry table scan. The deterministic probe loops have fewer than
   \(q^3\) candidates, giving
   \[
   T_{\rm quotient}(q)=O(q^3\operatorname{poly}(t))
   =O(n^{3/4}\operatorname{polylog}n).
   \]

The raw graph coordinate recovery, private-address recovery, and complete
pair-relation/adjacency verification still process \(\Theta(N^2)=\Theta(n)\)
records. Hence the full certified Gold-cube raw-graph terminal runs in
\[
T_{\rm Gold}(n)=O(n\operatorname{polylog}n).
\]
For explicit adjacency-list input this is tight up to polylogarithmic factors:
the family contains \(\Theta(n)\) adjacency records, giving an
\(\Omega(n)\) input-reading lower bound. Thus its full raw-input complexity
is \(\widetilde{\Theta}(n)\).

The quotient probe loop has its own matching \(\Theta(q^3)\) candidate-count
bound on a Gold-cube family: the Gold stabilizer has order \(t(q-1)\), acts
freely on rigid ordered triples, and a linear input change can place the
successful orbit at the end of the lexicographic target-triple enumeration.
The proof is in
\`docs/quadratic-jacobian-tight-probe-bound.md\`.

For arbitrary inputs, the safe hybrid runs the certified terminals in a fixed
order and continues after every NOT_APPLICABLE result. Its per-input bound is
the nested dispatcher expression given below. The Gold-power route provides a
near-linear bound on the (x^3) and (x^5) inputs; the quadratic Lagrangian terminal and
adaptive exact search provide additional certified input classes. The
(x^9) hard family proves that the full hybrid's global worst-case exponent
remains quasi-polynomial, and gives a matching lower bound.

## What is and is not proved

The Gold-power group-intersection classification and the three-probe rigidity
argument are mathematical statements in
\`docs/gold-cube-group-intersection.md\`. They do not establish a polynomial
algorithm for arbitrary quadratic APN permutations, arbitrary PointLine
tables, or Graph Isomorphism in general.

The family used in the legacy lower-bound proof is a Gold-cube family. It
therefore cannot establish a lower bound for the newer hybrid, which now
recognizes both (x^3) and (x^5) Gold-power families before exact search.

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
- Gold (x^3/x^5) subfamilies: deterministic polynomial-time raw-graph recognition,
  transporter, and source-group route is now executable as a standalone
  specialized terminal. The end-to-end finite regression covers (t=3);
  the asymptotic correctness and complexity rely on the stated algebraic
  classification and rigidity proofs.
- Frozen (x^3/x^5)-Gold/quadratic/adaptive PointLine hybrid: the matching worst-case
  bound is \(2^{\Theta((\log n)^2)}\), proved using the replacement \(x^9\)
  hard family in \`docs/gold-augmented-tight-bound.md\`. Certified (x^3) and (x^5) Gold-power
  inputs still receive a near-linear \(\widetilde{\Theta}(n)\) algorithm.

## Updated hybrid bound

The branch has an explicit per-input dispatcher in
\`gi_research/pointline_hybrid.py\`:

1. verified raw-graph Gold-power terminals for (x^3) and (x^5);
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

The adaptive exact search now combines joint 1-WL filtering, rarest exact
unary/pair source-pivot selection, and certified target-automorphism
stabilizer-orbit pruning. A candidate is skipped only when a previously
verified linear target automorphism fixes the current target span pointwise
and maps it into an already explored extension branch. The skipped branch's
exact transporter count is recovered by the corresponding orbit
representative. This preserves the complete transporter coset and exact
source-group order.

The search reports signature candidates, visited nodes, stabilizer filtering,
orbit traversal, and full extension checks, giving a refined per-input
complexity expression in
\`docs/pointline-adaptive-search.md\`. For uniquely colored inputs, the
branching remains \(O(k)\). On highly symmetric inputs, orbit pruning can
avoid revisiting many equivalent branches; an exact bounded closure routine
also removes redundant source generators whenever the generated group order
is at most 10,000.

The old \(x^3\) lower-bound family is handled by the Gold terminal. The
replacement \(x^5\) family declines the Gold and quadratic-fiber certificates.
Its complete linear PointLine automorphism group has order \(t(2^t-1)\);
therefore the new orbit pruning can merge at most that many of the
\(|GL(t,2)|\) locally consistent basis maps at a time. At least
\[
|GL(t,2)|/[t(2^t-1)]=2^{t^2-O(t)}
\]
representative branches remain. Thus the frozen hybrid still has the
matching bound
\[
\boxed{W_{\rm hybrid}(n)=2^{\Theta((\log n)^2)}}.
The proof is in [gold-augmented-tight-bound.md](gold-augmented-tight-bound.md).

The executable regressions include:
- \`experiments/test_pointline_graph.py\`: raw-graph Gold transport and
  uniquely colored adaptive raw-graph fallback;
- \`experiments/test_x5_hybrid_hard_family.py\`: \(x^5\) fast-path rejection;
- \`experiments/test_adaptive_pointline_search.py\`: exactness, full small
  automorphism groups, and instance-sensitive pruning;
- \`experiments/test_pointline_hybrid_dispatch.py\`: dispatcher order and
  safe decline behavior.

**Implementation boundary:** the raw-graph Gold terminal, the exact
quadratic Lagrangian-fiber terminal, and the adaptive exact PointLine fallback
are implemented and wired into \`solve_pointline_hybrid\`. The optional
partial-symplectic terminal remains a callback. The outer \`Graph/Compare\`
driver is still specified by the repository pseudocode rather than packaged
as a general end-to-end GI executable. The tight-bound theorem is for the
frozen PointLine hybrid, not for GI itself.

## Next algorithmic target

The next target is to enlarge the recognized quotient classes without
weakening the exact fallback:

1. Classify further quadratic APN permutation families by polar-rank
   profiles and recover their normal forms from arbitrary input/output bases.
2. Replace family-by-family polynomial models with canonical
   stabilizer/centralizer representations and prove that all quotient
   equivalence pairs are generated.
3. Derive the full physical fiber kernel for each new family, including
   symmetric-shear and low-dimensional extension kernels, and prove compact
   generators are complete.
4. Strengthen adaptive exact search with better variable/constraint ordering
   while preserving the \(x^5\) hard-family lower bound, or replace it with a
   new hard family for the modified ordering.

For every new family, prove both directions: every genuine input isomorphism
survives canonicalization, and every accepted canonical map lifts to a valid
physical isomorphism. The returned source generators must generate the whole
source automorphism group, including the kernel of the quotient action.