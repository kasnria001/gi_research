# Graph Isomorphism Research

A deterministic serial algorithm for finite simple graph isomorphism, specified in complete pseudocode. `Graph(X, Y, colors, pins)` returns either `[]` or an isomorphism and generators of the source graph's automorphism group. The driver integrates this project's parity clouds, synchronized table deletion, triangle-fiber compression, point–line equations, and color-cell transport. The remaining string requests use the Hajiaghayi–JafariRaviz inherited decomposition.

| Document | Contents |
| --- | --- |
| [Main flow](docs/algorithm.md) | Graph entry, color refinement, shared residual transport, and full coset lifting |
| [Physical reductions](docs/reductions.md) | Parity clouds, triangle fibers, synchronized swaps, twins, and components |
| [Point–line transport](docs/point-line.md) and [spectral support](docs/spectral-support.md) | Coordinate recovery, shear equations, joint 2-WL refinement, observed-address symplectic transvections, subspace–coset block signatures, adaptive sparse-constraint basis extension, fixed-span reduction, small-index linear-subgroup transport, and certified support transport |
| [Inherited recursion](docs/inherited-decomposition.md) and [procedure tables](docs/procedures.md) | Ball extension and exact instructions for the remaining group and string operations |
| [Correctness and complexity](docs/complexity.md) | Composition proof, bounds, and research references |
| [Research paper](paper/gi-research.pdf) | The uniform algorithm and the parameters it retains |
| [Sources and license](docs/NOTICE.md) | Provenance of the pseudocode and third-party notices |
| [Bliss backend](docs/bliss-backend.md) | Executable exact colored-graph transporter and automorphism generators |
| [Tight worst-case bound](docs/tight-worst-case-bound.md) | Matching upper and lower bounds for the legacy deterministic PointLine-GL branch |
| [Instance-wise optimization audit](docs/instancewise-optimization.md) | Gold-cube fast-path complexity, legacy lower-bound scope, hybrid bound, and next certified optimization target |
| [Quadratic Jacobian implementation](docs/quadratic-jacobian-implementation.md) | Executable truth-table recovery API and optimized exact verifier |
| [Quadratic Jacobian tight probe bound](docs/quadratic-jacobian-tight-probe-bound.md) | (O(2^{3t}\operatorname{poly}(t))) upper bound and matching Ω(2^{3t}) Gold probe-count lower bound |
| [Quadratic Lagrangian-fiber terminal](docs/lagrangian-stabilizer-chain.md) | Exact rank-one-hyperplane normal form, quotient transporter classification, fiber lift, and compact source generators |
| [PointLine quotient extraction](docs/pointline-quotient-extraction.md) | Additive-root recovery, Lagrangian verification, quotient truth-table construction, and tests |
| [PointLine quotient transport](docs/pointline-quotient-transport.md) | Paired source/target quotient extraction and exact Jacobian equivalence recovery |
| [PointLine fiber lift](docs/pointline-fiber-lift.md) | Linear fiber-offset equations, verified vector transporter, and complete Gold-cube source generators |
| [PointLine graph lift](docs/pointline-graph-lift.md) | Lift the verified vector map to root, point, line, and private-mate graph vertices |
| [PointLine hybrid dispatcher](gi_research/pointline_hybrid.py) | Gold x^3/x^5 fast paths, built-in quadratic-fiber terminal, and orbit-pruned adaptive exact fallback |
| [Raw-graph Gold-cube terminal](docs/pointline-raw-graph-terminal.md) | End-to-end PointLine recognition, quotient recovery, transporter, and source group verification |
| [Gold-augmented tight bound](docs/gold-augmented-tight-bound.md) | Replacement x^9 hard family and matching worst-case bound after x^3/x^5 Gold-power terminals |
| [PointLine hybrid dispatcher](docs/pointline-hybrid-dispatcher.md) | Per-input running-time decomposition and exact fallback contract |
| [Adaptive exact PointLine search](docs/pointline-adaptive-search.md) | Joint 1-WL, rarest-signature pivots, certified stabilizer-orbit pruning, compact generators, and measured per-input bound |

For graphs of order $n$, maximum degree $d$, and largest stable color class size $b$, the bit-time bound has the factor $n^{O(\log(\min(d,b)+2))}$ after polynomial input costs. The general bound is $n^{O(\log(n+2))}$.

The PointLine pipeline retains the observed-address symplectic terminal and the specialized block-signature / sparse-basis fast paths. In this tight-bound branch, its active exact fallback is exhaustive linear-map transport: enumerate every ordered basis image in GL(k,2), check the full unary/binary table, and return a transporter plus the complete source automorphism group. Since k=Theta(log n), this gives an n^{O(log n)} PointLine upper bound. The explicit Lagrangian-fiber family in [the tight worst-case proof](docs/tight-worst-case-bound.md) forces the same fallback to visit all 2^{k^2+O(1)} basis images, giving the matching lower bound. Thus this deterministic branch has W(n)=2^{Theta((log n)^2)}=n^{Theta(log n)}. The unbudgeted Bliss transporter remains available for optional experiments but is not called by the tight-bound algorithm; enabling it changes the algorithm and invalidates this theorem.

A newer, separately frozen PointLine hybrid is documented in [gold-augmented-tight-bound.md](docs/gold-augmented-tight-bound.md). It runs the raw-graph Gold terminal, the built-in quadratic Lagrangian-fiber terminal, then the adaptive exact search. Its per-input running time is bounded by the measured adaptive search tree; the (x^5) family bypasses both algebraic terminals and gives the matching (2^{\Theta((\log n)^2)}) worst-case lower bound. This is a PointLine-algorithm theorem, not a lower bound for general Graph Isomorphism.

## Exact Bliss backend check

Install the optional backend and run its transporter tests:

~~~bash
python -m pip install -r requirements-gi.txt
python3 experiments/test_bliss_backend.py
~~~

The minimal relation graph's $k=4$ Lagrangian test has 121 vertices and 420 colored edges (541 Bliss vertices, 840 edges; group order 1). The $k=6$ test has 2,017 vertices and 7,812 colored edges (9,829 Bliss vertices, 15,624 edges); the $k=8$ test has 32,641 vertices and 129,540 colored edges (162,181 Bliss vertices, 259,080 edges). The latter two return four source generators and verify group order 36. A separate $k=4$ Lagrangian-conjugate test with no true transvections still builds the faithful graph and correctly returns the trivial linear automorphism group.

## PointLine reference check

Run `python3 experiments/pointline_sparse_basis.py` to compare the adaptive sparse-constraint basis search against exhaustive `GL(4,2)` enumeration on small nonrigid, rigid, fixed-span, complement-relation, nonuniform line-color, 6-regular cycle-cube, strongly-regular symplectic obstruction, observed-address transvections, partial and anonymous multi-component reduction, the pair-orbit/triple-dependence counterexample, faithful component-incidence transport, and Lagrangian-conjugate partial-extension examples. This is a reference test for the search subroutine, not a production graph-isomorphism implementation. The anonymous-component auxiliary structure, known-witness checker, and a bounded exact individualization-refinement solver are implemented in the reference script. The latter can enumerate all isomorphisms on small instances, but is not a scalable general GI backend. The separate `gi_research.bliss_backend` module now supplies an executable exact colored-graph transporter with source automorphism generators; its Bliss worst-case complexity is exponential.

## Tight-bound finite verifier

Run the finite checks for the explicit Lagrangian-fiber family, including the nontrivial isomorphic graph pair, recovered PointLine coordinate order, transvection directions, all 168 elements of GL(3,2), and the signature-budget threshold:

~~~bash
python3 experiments/verify_lagrangian_signature_family.py
~~~

These checks guard the finite constructions and implementation details; the asymptotic matching theorem is proved in docs/tight-worst-case-bound.md.

## Gold-cube group-intersection research

The exact linear-equivalence group of \(x\mapsto x^3\) over odd-degree binary fields is classified as \(\Gamma L(1,2^t)\), of order \(t(2^t-1)\). The corresponding PointLine automorphism group and a Jacobian/EA-recovery route are documented in [Gold-cube group intersection](docs/gold-cube-group-intersection.md).

Run the finite checks:

~~~bash
python3 experiments/gold_cube_group_intersection.py
~~~

The three-probe rigidity condition is now proved in docs/gold-cube-group-intersection.md by coefficient elimination in the linearized Jacobian system. The finite verifier remains a regression check, not the proof itself. The quotient canonicalizer is polynomial-time; connecting its output to the full PointLine physical lift remains separate work.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
