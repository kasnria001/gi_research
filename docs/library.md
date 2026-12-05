# Local operations and research references

The executable solver calls the functions in [gi.py](../gi.py) and [point_line.py](../point_line.py). The following operations describe their algebraic steps.

## Permutations and generator storage

Write a permutation as its list of images. Compute the inverse by writing index $u$ at position $g[u]$. Compose $g$ with $h$ by writing $g[h[u]]$ at position $u$.

To compact a stream of generators use a table keyed by (position, image). To insert a list $p$, scan the positions in increasing order. When $p[i]=i$, continue to the next position. If $p[i]\ne i$ and the key $(i,p[i])$ is vacant, store $p$ and its inverse and finish the insertion. Otherwise left multiply $p$ by the inverse of the stored list, which fixes $i$ as well as every earlier position. Discard a list that reaches the identity. Each insertion expresses the original generator in terms of stored lists and a possible new list. The new list lies in the group obtained by adjoining that generator. Consequently the stored lists generate exactly the input group, and there are at most $n^2$ occupied keys.

For a source table the queue retains each reached table and its representative $h_s$. Compute the generator-edge stabilizer elements as listed in the [algorithm](algorithm.md#cell-transport). This procedure needs only permutations of the original vertices and queues of actual table values.

## Binary linear equations

Represent a binary row by an integer mask, with a separate right-hand-side bit. To insert a row use its highest nonzero bit as its pivot. XOR it with the stored row of the same pivot if one exists, including the right-hand sides. Otherwise store the row. A zero mask with right-hand side one is inconsistent. To solve, set all free bits to zero and compute the pivot bits from lowest pivot to highest. For a homogeneous system obtain a kernel basis by setting each free bit to one in turn, with all other free bits zero, and solving for the pivots.

A translation of a string of length $2^b$ is XOR by a $b$-bit mask on its indices. If one mask sends one table to another, the complete set of masks is that mask plus the linear space of table-preserving shifts. The solver scans all masks for an individual block. It inserts each difference from the first match as a homogeneous row. The kernel basis consists of normals to the difference space. Each normal imposes one equation whose right-hand side is its dot product with the first match. This method works on a binary table by concatenating the row and column shift bits.

## Research comparisons

The archived specification at [781f41b](https://github.com/kasnria001/gi_research/tree/781f41b2b5979ce405cefdd448522efd9dad8a9b) contains the composed solver and its original proofs. Those proofs include a worst-case square-log exponent inherited from the stated Hajiaghayi–JafariRaviz preprint, as well as bounds for registered structural and string routines. The present solver has its own self-contained bounds.

- The previous restricted-negative, partial-map, and proof-budget analyses remain available in the [archived complexity analysis](https://github.com/kasnria001/gi_research/blob/781f41b2b5979ce405cefdd448522efd9dad8a9b/docs/complexity.md).
- The source repository proves additional bounds using certified record graphs and particular inherited continuations. Examples include the [strict spectral endpoint](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/uniform-equitable-minus-two-clock.md), [linear alternating-factor reduction](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/dominant-alternating-orbit-reduction-clock.md), and [triangle-fiber symbol recovery](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/triangle-fiber-matching-clock.md).
- The [source literature audit](https://github.com/kasnria001/gi_algorithm/blob/28470cf85f2da2b067a808cf3fd5d8c31d93408c/docs/baseline.md) identifies the preprint version and theorem statements used in the archived comparison. The two local Python files are sufficient to run the present algorithm.
