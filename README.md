# Graph Isomorphism Research

A deterministic serial algorithm for finite simple graph isomorphism, specified in complete pseudocode. `Graph(X, Y, colors, pins)` returns either `[]` or an isomorphism and generators of the source graph's automorphism group. The driver integrates this project's parity clouds, synchronized table deletion, triangle-fiber compression, point–line equations, and color-cell transport. The remaining string requests use the Hajiaghayi–JafariRaviz inherited decomposition.

| Document | Contents |
| --- | --- |
| [Main flow](docs/algorithm.md) | Graph entry, color refinement, shared residual transport, and full coset lifting |
| [Physical reductions](docs/reductions.md) | Parity clouds, triangle fibers, synchronized swaps, twins, and components |
| [Point–line transport](docs/point-line.md) and [spectral support](docs/spectral-support.md) | Coordinate recovery, shear equations, joint 2-WL refinement, subspace–coset block signatures, adaptive sparse-constraint basis extension, fixed-span reduction, small-index linear-subgroup transport, and certified support transport |
| [Inherited recursion](docs/inherited-decomposition.md) and [procedure tables](docs/procedures.md) | Ball extension and exact instructions for the remaining group and string operations |
| [Correctness and complexity](docs/complexity.md) | Composition proof, bounds, and research references |
| [Research paper](paper/gi-research.pdf) | The uniform algorithm and the parameters it retains |
| [Sources and license](docs/NOTICE.md) | Provenance of the pseudocode and third-party notices |

For graphs of order $n$, maximum degree $d$, and largest stable color class size $b$, the bit-time bound has the factor $n^{O(\log(\min(d,b)+2))}$ after polynomial input costs. The general bound is $n^{O(\log(n+2))}$.

The subspace–coset signature path handles a random relabeling of the symplectic graph when a small source subspace spans the hidden symplectic space. It is not a uniform improvement: on the standard symplectic graph, a Lagrangian subspace `U` admits every `GL(dim U,2)` partial basis map as a symplectically extendable map. The signature search therefore exceeds its budget and falls back; the remaining PointLine paths still enumerate all `GL(k,2)` bases. The documented family gives a current-algorithm worst-case lower bound `n^{Omega(log n)}`. This is an algorithm-specific lower bound, not a lower bound for GI itself. See [the isotropic-subspace obstruction](docs/pointline-isotropic-subspace-obstruction.md) and [the full complexity audit](docs/complexity.md).

## PointLine reference check

Run `python3 experiments/pointline_sparse_basis.py` to compare the adaptive sparse-constraint basis search against exhaustive `GL(4,2)` enumeration on small nonrigid, rigid, fixed-span, complement-relation, nonuniform line-color, 6-regular cycle-cube, and strongly-regular symplectic obstruction plus full PointLine-lift examples. This is a reference test for the search subroutine, not a production graph-isomorphism implementation.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
