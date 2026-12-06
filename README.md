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

For graphs of order $n$, maximum degree $d$, and largest stable color class size $b$, the bit-time bound has the factor $n^{O(\log(\min(d,b)+2))}$ after polynomial input costs. The general bound is $n^{O(\log(n+2))}$.

The PointLine pipeline now includes an observed-address symplectic terminal, single-component normalization, and two levels of multi-component auxiliary encoding. The compact orbit-profile graph records zero/nonzero and pairwise symplectic orbit types, but it is only a necessary prefilter: pairwise orbit data does not guarantee one globally consistent component isometry. The exact transporter is the faithful component-incidence graph, which keeps actual component-vector nodes, per-address projection slots, full unary/binary records, and explicit addition records `q,r,q+r`. This gives an exact equivalence with PointLine isomorphism and automorphism groups, with `O(n)` auxiliary vertices and edges, and avoids explicit factorial enumeration of same-type component matchings. A bounded exact individualization-refinement reference solver verifies small cases: two equal two-dimensional components have 571 faithful auxiliary nodes and 1,406 edges, with 36 cross transports and 36 source automorphisms; symmetrizing the component slots yields 72 automorphisms. Other tests cover heterogeneous component dimensions and a nontrivial residual symplectic space. An executable exact backend is now available in `gi_research/bliss_backend.py`: it converts edge colors to subdivision-vertex colors, calls igraph/Bliss for a cross-map and full source automorphism generators, then verifies the restricted maps on the original colored graph. The bounded Python IR remains an independent small-instance oracle. Bliss is exact but still has exponential worst-case complexity; no polynomial GI bound is claimed. See [the Bliss backend](docs/bliss-backend.md). The Lagrangian-conjugate family still forces fallback in the legacy specialized basis-search pipeline, whose explicit `GL(k,2)` branch has an algorithm-specific `n^{Omega(log n)}` lower bound. The faithful auxiliary graph now has an executable exact Bliss fallback of size `O(n)`, but Bliss has exponential worst-case complexity; the abstract `T_GI(O(n),O(n))` interface would need a theoretical quasi-polynomial GI backend to recover the general `n^{O(log n)}` bound. No polynomial bound or matching lower bound is claimed for the augmented path. None of these are lower bounds for GI itself. See [the faithful component transport](docs/pointline-faithful-component-transport.md), [the coarse profile limitation](docs/pointline-anonymous-transvection-components.md), [the component reduction](docs/pointline-transvection-components.md), [the Lagrangian-conjugate obstruction](docs/pointline-lagrangian-conjugate-obstruction.md), and [the full complexity audit](docs/complexity.md).

## Exact Bliss backend check

Install the optional backend and run its transporter tests:

~~~bash
python -m pip install -r requirements-gi.txt
python3 experiments/test_bliss_backend.py
~~~

The $k=6$ residual-space regression uses an auxiliary graph with 8,398 vertices and 20,945 colored edges; Bliss' subdivision encoding has 29,343 vertices and 41,890 edges. The $k=8$ test scales to 131,866 auxiliary vertices and 329,546 colored edges (461,412 Bliss vertices and 659,092 edges). Both return four source automorphism generators and verify group order 36. A separate $k=4$ Lagrangian-conjugate test with no true transvections still builds the faithful graph and correctly returns the trivial linear automorphism group.

## PointLine reference check

Run `python3 experiments/pointline_sparse_basis.py` to compare the adaptive sparse-constraint basis search against exhaustive `GL(4,2)` enumeration on small nonrigid, rigid, fixed-span, complement-relation, nonuniform line-color, 6-regular cycle-cube, strongly-regular symplectic obstruction, observed-address transvections, partial and anonymous multi-component reduction, the pair-orbit/triple-dependence counterexample, faithful component-incidence transport, and Lagrangian-conjugate partial-extension examples. This is a reference test for the search subroutine, not a production graph-isomorphism implementation. The anonymous-component auxiliary structure, known-witness checker, and a bounded exact individualization-refinement solver are implemented in the reference script. The latter can enumerate all isomorphisms on small instances, but is not a scalable general GI backend. The separate `gi_research.bliss_backend` module now supplies an executable exact colored-graph transporter with source automorphism generators; its Bliss worst-case complexity is exponential.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
