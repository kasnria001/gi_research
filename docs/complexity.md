# Complexity analysis

## Input model and correctness

Let $L$ be the complete input bit length and $n$ the original graph order when the two orders agree. The bounds are for deterministic multitape bit time on explicit inputs. Polynomial factors include scanning, exact color and adjacency comparisons, group data, coordinate checks, and final witness verification. The Python interface accepts full symmetric matrices with integer bits. For ordinary graphs in the independent upper-triangle query model, the worst number of distinct adjacency queries is $n(n-1)$. On two edgeless graphs, flipping any unseen independent bit changes the correct answer. Reading both triangles once attains this bound. The compact row scan and direct edgeless answer take $\Theta(n^2)$ bit time for ordinary matrix inputs.

The preprocessing and all reductions preserve candidate isomorphisms. Each reduction either returns a mathematically exact result or translates a smaller comparison whose witnesses lift. Cell transport keeps precisely all permutations compatible with the tables already imposed. Pin search covers the entire current class of its pivot. Hence either exact procedure decides its prepared request. The [local operations](library.md) supply all algebraic steps.

## Cost of the selected exact procedure

Let $s$ be the order of a prepared request. It has $c$ stable classes with sizes at most $h$, and second largest size $h_2$ or zero.

| Procedure | Bound apart from a polynomial in the input bit length |
| --- | --- |
| Cell transport | $B=(h!\cdot h_2!)^2$ |
| Pivot search | $H=h^{\lfloor(s-c)/2\rfloor}$ for a nonempty request |
| Binary point–line transport | $2^{t^2}$ for the largest residual quotient dimension $t$ still to compare. A spanning private cycle or an ordinary single-edge decoration has a polynomial route. |
| Parity clouds of different total parity | Polynomial, including discovery. |

The driver uses absolute bounds for an explicit choice. It runs cell transport or pin search according to $\min(B,H)$. For a recognized point–line pair it also compares the residual bound with $\min(B,H)$ before any residual search. The upper bound for that pair is the smaller after polynomial preparation.

### Why the table bounds hold

For a pair of distinct classes of sizes $a,b$, a table orbit has at most $a!\cdot b!$ elements. For a diagonal block the same permutation acts on both axes, so its orbit has at most $a!$ elements. The number of tables is quadratic in the number of colors. Each reached orbit element has a permutation of length $s$, and the generator table contains at most $s^2$ permutations at all times. The implementation stores the reached tables in a binary trie. On sequential work tapes, even a scan of the records per lookup costs at most a polynomial in $L$ times the size of the orbit. This accounts for the square in $B$. A sharper measured tape bound uses the sum of the squares of the actual numbers of reached tables. The last table is charged only through the target if it is found. This traversal keeps all stabilizer generators needed by the next real table. It avoids building an orbit of the joint adjacency string up front.

For pin search, refinement only splits classes. Each pivot adds a singleton and forces another split in the old class containing the two vertices it distinguishes. A surviving node at depth $j$ thus has at least $c+2j$ colors and every generated path has length at most $\lfloor(s-c)/2\rfloor$. Every expansion has at most $h$ target images. Joint refinement and the search for a distinguishing row entry are polynomial per node. The source compares each class's first row to its other rows to find a usable position. The search explores the resulting states depth first.

In the point–line case no more than $2^{t^2}$ invertible quotient matrices can occur. For any proposed matrix, table blocks have one or two pinned-span coordinates. A block has at most $(s+1)^2$ entries and the same bound on its number of translations. The equations share the actual entries of $B$ across all blocks. Constructing and solving the equations takes polynomial time in the physical input order. The cycle test commits to the image of a first oriented edge and recovers the linear map on its span. For an ordinary one-edge decoration either endpoint alignment extends to a basis map. Both routes verify the actual color and adjacency tables.

### Total cost across reductions

With ordinary matrix inputs, write $W(n)$ for the worst bit time of the executable solver. Its self-contained bound for $n\ge1$ is

~~~math
\Omega(n^2)\ \le\ W(n)\ \le\ (n+2)^{O(1)}\,n^{\lfloor(n-1)/2\rfloor}.
~~~

A unary quotient has one smaller child. At a split, suppose the source components have sizes $a_i$ and the target components have sizes $b_j$. An ordered pair of equal size is compared at most once. The sum of the squares of the sizes of child requests is at most $\sum_{i,j}a_i b_j=s^2$. The sum of these weights at any depth is at most $n^2$, and depth is at most $n$ because each child strictly shrinks. This absorbs preparation and lifting into one polynomial factor multiplying the largest exact comparison at a leaf. In particular a split whose largest component has order $b$ uses exact comparisons of order at most $b$. The same argument applies to a parity-cloud quotient with order $n/2^{d-1}$.

Colors in a child either retain the parent's names or add fields to those names. Thus the largest class size never increases, and bounded stable class sizes give polynomial time throughout. The cell bound also gives polynomial time for $h=O(\log n/\log\log n)$. On matrix inputs with a mismatch of degree multisets, the compact row counts and joint sort reject in $\Theta(n^2)$.

## What the supplied counterexample tests

For a connected $d$-regular base graph of girth at least five, take one cloud of $2^{d-1}$ words of a specified parity at every base vertex. Across a base edge put exactly the edges between words that agree on that edge coordinate. Each physical vertex has degree $d2^{d-2}$.

Vertices in distinct clouds have at most one common base neighbor and therefore at most $2^{d-3}$ common physical neighbors. Vertices in the same cloud that differ in two positions have $(d-2)2^{d-2}$ common neighbors. These two-coordinate moves connect all words of the given parity, so the computed codegree components recover exactly the clouds. The cross-table test then reconstructs the quotient and its half labels from the graph itself. A single odd cloud changes the total parity, so the recognized pair is rejected after polynomial work. The lift for matching total parity uses a spanning tree and one quotient comparison when colors are uniform within each cloud.

The attachment's contrast between stable refinement and an explicit input reduction is important. On a regular graph with one initial color, one-dimensional refinement leaves one color class. In that case a whole-string orbit can have $\frac{n!}{\lvert\mathrm{Aut}(X)\rvert}$ elements. This gives a bound for that particular enumeration. The new algorithm checks the physical parity structure first on these inputs. Its proof uses the two codegree calculations and exact port checks. It needs neither a claim about the growing-degree Weisfeiler–Leman dimension of the construction nor a small automorphism group of the base graph.

## Relation to earlier results

The repository also gives the complete v2 pseudocode, including the general and degree-sensitive string recursions and their locally specified subprocedures. The weighted phase and degree analyses apply to those entries. [Pseudocode](v2/README.md) · [V2 complexity](v2/complexity.md)

The archived driver included a search over binary programs and general graph and string solvers stated in a preprint. Its $\exp(O((\log(n+2))^2))$ bound used those solvers. The self-contained worst-case bound above follows from explicit finite operations. A uniform polynomial or quasipolynomial bound for those operations remains open in this analysis.

The archived branch-specific and restricted-negative results have their original hypotheses and continue to describe the previous solver. This includes the same-group recursion bound, equality-subclass reductions, and strict spectral bounds using the original record interface. The present code supplies its own cell and parity reductions and recovers the residual point–line bound directly by binary equations. [Archived proofs](https://github.com/kasnria001/gi_research/blob/781f41b2b5979ce405cefdd448522efd9dad8a9b/docs/complexity.md) · [Source results](library.md#research-comparisons)
