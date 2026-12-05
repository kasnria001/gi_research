# Graph Isomorphism Research

**Research conjecture.** We conjecture that this algorithm solves graph isomorphism in polynomial worst-case time.

This repository documents a deterministic algorithm for graph isomorphism. It runs bounded solver calls one at a time with geometrically increasing budgets. The solver list includes a general solver, color refinement, permutation-group routines, structural reductions, and a controlled search over strategies. On a positive input it returns an explicit vertex bijection. On a negative input it returns an exact nonisomorphism decision.

| Document | Contents |
| --- | --- |
| [Research paper](paper/gi-research.pdf) | Preprint with a flowchart and serial driver in Section 3, plus correctness, complexity, and recent certified reductions |
| [Complete pseudocode](docs/algorithm.md) | Inputs and outputs, bounded trials, recursive calls, and the trusted subroutine interface |
| [Complexity analysis](docs/complexity.md) | General, parameterized, and restricted-input bounds, with explicit lower-bound examples |
| [Subroutine references](docs/library.md) | Fixed versions, entry conditions, and source references for imported subroutines |
| [LaTeX source](paper/main.tex) | Source for the paper, the main algorithm, and the supporting pseudocode in Appendix A |

## What is proved

For two $n$-vertex graphs given as explicit adjacency bits, let $W(n)$ be the worst-case bit time of the full algorithm, including input preparation and the first verified answer. The current results are

~~~math
\Omega(n^2)\ \le\ W(n)\ \le\ \exp\!\bigl(O((\log(n+2))^2)\bigr).
~~~

The upper bound uses the general solver stated in the Hajiaghayi–JafariRaviz v2 preprint cited in the original project. The quadratic lower bound is realized by explicit inputs. The full algorithm takes polynomial time on several concrete families, including some that make a particular branch enumerate $\exp(\Theta((\log n)^2))$ candidates.

**Open conjectures.** The target is the uniform bound $W(n)\le \exp(o((\log n)^2))$. The stronger conjecture is $W(n)=n^{O(1)}$. Both remain unproved, and no superpolynomial lower bound for the full algorithm is known. The full algorithm matches the strongest general worst-case upper bound used in this project. Its proven improvements over that solver concern particular inputs and internal calls. The [complexity analysis](docs/complexity.md#comparison-with-prior-work) records sources, publication status, and the scope of the comparison.

The latest incorporated research proves polynomial time when the source adjacency spectrum on the stable zero-sum space is strictly above $-2$, or has only a fixed total multiplicity at or below $-2$. It also proves a size reduction for negative sources with linear-size alternating composition factors. The [complexity analysis](docs/complexity.md#recent-certified-bounds-and-reductions) states the hypotheses and the cost of the remaining comparisons.

## Build the paper

From the repository root, run the following with a standard TeX Live installation and `latexmk`.

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The checked-in PDF is [gi-research.pdf](paper/gi-research.pdf). The manuscript is formatted for preprint distribution. Author attribution is **kasnria001**.
