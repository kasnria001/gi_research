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

For graphs of order $n$, maximum degree $d$, and largest stable color class size $b$, the bit-time bound has the factor $n^{O(\log(\min(d,b)+2))}$ after polynomial input costs. The general bound is $n^{O(\log(n+2))}$.

The PointLine pipeline now includes an observed-address symplectic terminal, single-component normalization, and anonymous transport of multiple complete nondegenerate true-transvection components. For multiple components, it records the zero/nonzero orbit of each component projection and the six symplectic orbit types of each ordered pair, then builds one colored auxiliary incidence graph. A single auxiliary GI call recovers the component permutation and residual symplectic map; the kernel is the product of the component groups `Sp(S_i)`. This avoids explicit factorial enumeration of same-type component matchings. The reference regression uses three two-dimensional components: it compresses the table to 125 pair records, 137 auxiliary nodes, and 532 colored edges. A bounded exact individualization-refinement solver finds the unique cross-auxiliary isomorphism and confirms the auxiliary automorphism group is trivial for the asymmetric record. After symmetrizing the three line-color slots, it enumerates the quotient automorphism group `S3`; together with the kernel `Sp(2,2)^3`, the full group order is `216 * 6 = 1296`. A heterogeneous regression with component dimensions 2 and 4 recovers the component structure (30 pair records, 37 auxiliary nodes, 102 edges). A second regression with two two-dimensional components and a two-dimensional residual symplectic space recovers both the component swap and a nontrivial residual isometry (400 pair records, 422 auxiliary nodes, 1,551 edges). The standard aligned Lagrangian example is handled by the full terminal; a surviving Lagrangian-conjugate family still forces fallback, so the remaining pipeline retains an algorithm-specific worst-case lower bound `n^{Omega(log n)}`. This is not a lower bound for GI itself. See [the anonymous component transport](docs/pointline-anonymous-transvection-components.md), [the component reduction](docs/pointline-transvection-components.md), [the Lagrangian-conjugate obstruction](docs/pointline-lagrangian-conjugate-obstruction.md), and [the full complexity audit](docs/complexity.md).

## PointLine reference check

Run `python3 experiments/pointline_sparse_basis.py` to compare the adaptive sparse-constraint basis search against exhaustive `GL(4,2)` enumeration on small nonrigid, rigid, fixed-span, complement-relation, nonuniform line-color, 6-regular cycle-cube, strongly-regular symplectic obstruction, observed-address transvections, partial and anonymous multi-component reduction, and Lagrangian-conjugate partial-extension examples. This is a reference test for the search subroutine, not a production graph-isomorphism implementation. The anonymous-component auxiliary structure, known-witness checker, and a bounded exact individualization-refinement solver are implemented in the reference script. The latter can enumerate all isomorphisms on small instances, but is not a scalable general GI backend; the production `ColoredGraphTransport` interface with general automorphism generators is not yet wired into an executable GI solver.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
