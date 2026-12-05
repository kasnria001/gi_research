# Graph Isomorphism Research

This repository contains a self-contained deterministic solver for finite simple graph isomorphism. It takes simple adjacency matrices, optional vertex colors, and prescribed pairs. It returns a checked bijection or an exact rejection. The code runs with Python 3.10 or later and the standard library.

~~~sh
python3 gi.py <<'JSON'
{"x": [[0, 1], [1, 0]], "y": [[0, 1], [1, 0]]}
JSON
~~~

The response is a JSON object with an `isomorphic` boolean and a `map` array. Array entry `i` gives the target vertex for source vertex `i`. A negative result has `"map": null`. To specify colors, add `colors_x` and `colors_y` arrays of integers or strings. To require vertex 0 to map to vertex 1, add `"pins": [[0, 1]]`. Indices start at zero.

| Document | Contents |
| --- | --- |
| [Research paper](paper/gi-research.pdf) | Serial control flow, correctness, and proved complexity bounds |
| [Complete algorithm](docs/algorithm.md) | Each reduction, exact comparison, and witness lift |
| [Complexity analysis](docs/complexity.md) | Worst-case bound, parameterized bounds, and parity-cloud example |
| [Local operations and research references](docs/library.md) | Permutation generators, linear equations, and links to earlier proofs |
| [Complete v2 pseudocode](docs/v2/README.md) | Serial graph and string entries with indexed instructions for every reachable subprocedure |
| [V2 complexity analysis](docs/v2/complexity.md) | Graph, general string, and bounded-degree bounds for the pseudocode |

## What is proved

The workflow shares colors and adjacency data between phases, shrinks verified twin and component structures, then selects one exact comparison. A class-pair search retains the full stabilizer of every completed table. The alternate search individualizes only vertices that force a further color split. On recognized parity-cloud inputs, unequal total parity gives a polynomial-time rejection. Binary point–line graphs have a separate coordinate reduction that handles the shear by solving equations.

For ordinary graphs the self-contained worst-case bound is $\Omega(n^2)\le W(n)\le (n+2)^{O(1)}n^{\lfloor(n-1)/2\rfloor}$ for $n\ge1$. Bounded stable class sizes give polynomial time. The former quasipolynomial bound used an external general solver and is recorded in the [archived analysis](https://github.com/kasnria001/gi_research/blob/781f41b2b5979ce405cefdd448522efd9dad8a9b/docs/complexity.md).

## Verify and build

Run the solver tests from the repository root.

~~~sh
python3 -m unittest -v
~~~

Build the paper with TeX Live and `latexmk`.

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The checked-in version is [gi-research.pdf](paper/gi-research.pdf).
