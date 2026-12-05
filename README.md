# Graph Isomorphism Research

A deterministic serial algorithm for finite simple graph isomorphism, specified in complete pseudocode. Given two adjacency matrices, `Graph(X, Y)` returns either `[]` or an isomorphism and generators of the source graph's automorphism group. The specification also covers vertex colors and prescribed pairs.

| Document | Contents |
| --- | --- |
| [Complete pseudocode](docs/algorithm.md) | Graph entry, rooted ball expansion, string recursion, and lifting |
| [Subprocedure tables](docs/procedures.md) | Execution rules and indexed instructions for all reachable calls |
| [Correctness and complexity](docs/complexity.md) | Proof of the bounds and related results on structured inputs |
| [Research paper](paper/gi-research.pdf) | Overview of the same graph and string recursion |
| [Sources and license](docs/NOTICE.md) | Provenance of the pseudocode and third-party notices |

For graphs of order $n$ and maximum degree $d$, the bit-time bound is $n^{O(\log(d+2))}$. The general bound is $n^{O(\log(n+2))}$.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
