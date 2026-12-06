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

The PointLine pipeline now includes an observed-address symplectic terminal and a partial true-transvection component reduction. It recovers the hidden alternating space, tests transvections against addition, unary colors, and the full pair/line-color table, and when one unique complete nondegenerate direction component is found, fixes a symplectic basis and factors out its `Sp(S)` action before solving the residual complement. The standard aligned Lagrangian example is handled by the full terminal; a surviving Lagrangian-conjugate family keeps one isotropic subspace linear but randomly permutes its complement, so the transvection component test and bounded signature path still fall back. The remaining pipeline has an algorithm-specific worst-case lower bound `n^{Omega(log n)}`; this is not a lower bound for GI itself. Multiple same-type components and anonymous component pairing remain open implementation work. See [the component reduction](docs/pointline-transvection-components.md), [the Lagrangian-conjugate obstruction](docs/pointline-lagrangian-conjugate-obstruction.md), and [the full complexity audit](docs/complexity.md).

## PointLine reference check

Run `python3 experiments/pointline_sparse_basis.py` to compare the adaptive sparse-constraint basis search against exhaustive `GL(4,2)` enumeration on small nonrigid, rigid, fixed-span, complement-relation, nonuniform line-color, 6-regular cycle-cube, strongly-regular symplectic obstruction, observed-address transvections, partial nondegenerate component reduction, and Lagrangian-conjugate partial-extension examples. This is a reference test for the search subroutine, not a production graph-isomorphism implementation.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
