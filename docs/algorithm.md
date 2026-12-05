# Complete algorithm

The solver in [gi.py](../gi.py) and [point_line.py](../point_line.py) runs on Python 3.10 or later with the standard library. The two files contain the complete control flow, permutation operations, and binary elimination. All vertex numbers start at zero. The result is either EMPTY or an ordered list $f$ with $f[u]$ the image of vertex $u$.

## 1. Input and joint refinement

Read two symmetric zero-diagonal adjacency matrices. Reject different orders or contradictory pins. A pin assigns the same additional tag on both sides and keeps each original color. All other vertices get tag zero. Give identical tuples the same integer name using one table for the two graphs.

To refine, form the signature of each vertex from its old name and a vector of neighbor counts, one entry per current name. Rename the signatures jointly. Reject unequal name multiplicities. Iterate until the number of names stops growing. Because each signature includes its old name, every change before the final round splits a class. A color-preserving isomorphism preserves every new name.

To align classes, pair equal-color vertices in their input order. To verify an alignment, check that it is a permutation, has equal augmented colors at each pair, and agrees on all unordered adjacency positions.

## 2. Serial comparison

~~~text
COMPARE(X, Y):
    reject unequal orders, color multiplicities, or degree multisets
    if both graphs are edgeless: return the alignment by color
    jointly refine the colors, rejecting a multiplicity mismatch
    form the alignment by stable color
    if the alignment verifies: return it
    if all classes are singletons: return EMPTY

    compute same-color twin blocks on both sides
    if block counts differ: return EMPTY
    if a quotient is smaller:
        compare the two twin quotients
        return EMPTY or lift the quotient map by pairing block members in order

    find the best strict component split of the source from Section 3
    if a split was found:
        compare and match components in that representation, then lift

    if the largest class has size at most two:
        return CELL-TRANSPORT on the stable class pairs

    try to recognize the parity-cloud representation of Section 5
    if the source passed:
        reject a failed target recognition or different total parity
        if exactly one side is monochromatic within every cloud: return EMPTY
        if both sides are monochromatic within every cloud:
            compare the colored quotient graphs and lift by edge flips

    compute the two bounds B and H in Section 4
    try to recognize the point-line representation of Section 6
    if the source passed:
        reject a failed target recognition
        use its polynomial tests and the residual transport when its bound fits
        if this gives an exact answer: return it

    if B is at most H: return CELL-TRANSPORT
    return PIN-SEARCH
~~~

A call on a quotient or component finishes before its parent resumes. Each child has fewer vertices. The Python driver keeps this stack explicitly and verifies the final lifted map on the original input. An inapplicable recognition simply leaves the request to the next step. Within-cell orbit traversal and pinning operate on explicit input data.

## 3. Twins and component splits

Two equal-color vertices are twins if their adjacency bits to all other vertices agree. For nonadjacent twins their open neighborhood rows coincide. For adjacent twins their closed rows coincide after setting the diagonal position to one. Index the two kinds of rows by color, and take the first corresponding row index as the representative. A vertex cannot have both an adjacent and a nonadjacent twin, since the two row equalities would prescribe opposite bits between those twins. Equality of the rows thus builds exactly the twin blocks.

Use one quotient vertex per block, with the color triple (old color, block size, internal adjacency bit). The bit is zero for a singleton. All candidate edges between two blocks have the same value, so one representative pair gives the quotient edge. Quotient maps lift by arbitrary bijections within matched blocks, with the internal and cross-block bits determined by the quotient data.

Find components by taking the smallest unused vertex and traversing its neighbors until no new vertex is reached. Test the source graph, its complement when the source is connected, and the following color-dependent representation when there are several colors. For each unordered pair of stable colors, including a color paired with itself, count the edges in that rectangle. Within a square color block exclude the diagonal and count ordered pairs. If strictly more than half the available bits are one, flip the whole rectangle on both sides. Every color-preserving map preserves the set of flipped positions, so the transformation preserves and reflects isomorphism.

Use the representation that reduces the largest component the most, breaking ties by the order above. Match the two component lists by the multiset of vertex colors within each component. Compare a source component to unused targets of its type until one succeeds. Remove that match and repeat. A successful match is interchangeable with any other target of the same isomorphism type. The union of matched maps preserves all relations across components, including the bits restored by the chosen transformation.

## 4. Choosing the remaining exact procedure

For a prepared request of order $n$ with $c$ stable classes, let $h$ be the largest class size and let $h_2$ be the second largest, or zero when there is one class. Compute $B=(h!\cdot h_2!)^2$ and $H=h^{\lfloor(n-c)/2\rfloor}$. The square charges sequential scans of the orbit records in the multitape model. Use the smaller bound to choose one of the procedures below. A recognized point–line request first tries the cheap direct tests, and uses its residual solver when the largest remaining matrix bound fits $\min(B,H)$.

### Cell transport

List adjacent transpositions within each source color class. They generate the entire group of class-preserving permutations. Let $g$ be the alignment by color, and $K$ the group given by these generators.

For every unordered class pair, in ascending order of the corresponding orbit bound, use the source adjacency table on its ordered row and column indices. Pull the corresponding target table back by $g$. For a table $x$, a generator $a$ acts by replacing entry $(u,v)$ with $x(a^{-1}u,a^{-1}v)$. The target table is compared against the orbit of $x$ under these rearrangements. Store reached tables in a binary trie, following a left or right link for each successive adjacency bit.

~~~text
CELL-TRANSPORT:
    for each class pair:
        if every generator fixes the source table:
            reject unequal tables and otherwise advance to the next pair
        enumerate reachable tables by a queue starting with the source table
        record h_s with h_s applied to the source table equal to s
        start h_source at the identity
        for each generator edge a from s to t:
            if t is new: record h_t = a composed with h_s and enqueue t
            if this is the last table and t is the target: return g composed with h_t
            collect h_t inverse composed with a composed with h_s
        if target was absent: return EMPTY
        replace g by g composed with the representative of the target
        replace K by the generators collected for the source-table stabilizer
    return g
~~~

If the last table already agrees, return $g$ immediately. In every other orbit traversal, insert each collected permutation into the [generator table](library.md#permutations-and-generator-storage) as it is produced. The resulting list includes the effects of permutations that fix the current table. Keeping this full stabilizer is essential for subsequent tables. A finite permutation's inverse is a nonnegative power of that permutation, so following the generators alone reaches the group orbit. Following a generator word around a loop at the source table expresses any stabilizer element as a product of the collected edge generators.

### Pin search

At each node, refine jointly and try the alignment. At the initial node these calculations have already been done. After a failed alignment, take the first vertex of each source class and compare its row to each remaining member's row, ignoring the two entries at those vertices. Find a position where a pair differs. Among all such positions take the vertex $w$ in the smallest current class, breaking ties by its index.

If there is no position, every current source class consists of twins, so every class-preserving permutation of the source is an automorphism. A failed alignment then proves EMPTY. Otherwise branch over the target vertices of the current color of $w$. Use a fresh common color on each candidate pair, re-refine, and explore depth first in vertex order. Return the first verified map or EMPTY after exhaustion. The differing position has at least two vertices in its class by equitability. Pinning it adds a class and separates the original two vertices in the next refinement, giving at least two additional classes on every surviving child.

## 5. Parity clouds

For an adjacency matrix of order $N$, compute the degree of its first row. Try the unique integer $d\ge3$ for which that degree is $d2^{d-2}$, increasing $d$ until the product reaches or exceeds the degree. Require regularity, divisibility of $N$ by $s=2^{d-1}$, and at least $d^2+1$ proposed clouds. The recognition proceeds with these exact checks.

1. Compute every codegree by summing the products of two adjacency rows. Join distinct vertices in an auxiliary graph when their codegree exceeds $2^{d-3}$. Take its components. Each must be an independent set of exactly $s$ vertices in the input.
2. For each pair of components read the cross table. If it is zero, record no quotient edge. Otherwise require its first row to have $s/2$ ones, and require exactly half the rows to equal the first row and half to equal its complement. Name the first-row class zero. On the opposite side its neighbors also get zero. This records one bit at each end of the actual quotient edge.
3. Require the quotient to be connected and $d$-regular. Reject the recognition if an adjacent quotient pair has a common neighbor or any distinct quotient pair has more than one common neighbor. This checks girth at least five.
4. Read each cloud's vertex words in incident-edge order. Require $s$ distinct words with a single common parity. Store the dictionary from words to original vertices.

The sum of the cloud parities modulo two is independent of every edge's half naming. A graph isomorphism permutes clouds and either keeps or swaps the two halves at both ends of each quotient edge. Unequal total parity is therefore an exact rejection. For equal totals with uniform colors within each cloud, use one color-preserving quotient map. To lift it, compute the required parity discrepancy at each vertex of the source quotient. Set all nontree edge flips to zero. Visit the vertices of a spanning tree from leaves to root, assigning each parent edge the current discrepancy at its child and transferring this bit to the parent. The root discrepancy is zero by equality of the totals. Move a vertex word along the port correspondence, flip those bits, and look up its resulting target word.

When equal totals leave nonuniform cloud colors, the solver proceeds using the original colored graph. [Code](../gi.py)

## 6. Binary point–line transport

Remove isolated vertices and use the unique maximum-degree vertex as the putative root. Read its three distance layers as lines, points, and private vertices. Require precisely the root–line, line–point, and point–private incidences from this description, plus arbitrary edges within the private layer. Require each line to contain three points, every distinct point pair to appear on exactly one line, and every point to have one distinct private partner. The other vertices must be isolated.

Adjoin zero. The sum of two distinct nonzero points is the third point of their line. To label the points, start with zero, repeatedly take the first unlabeled point $v$, and add the coset of the current labeled set obtained by adding $v$. Verify distinct new points and give them the existing labels with one additional high bit. At the end check that the three labels on every line have XOR zero. This certifies the complete binary vector model.

The unary table on vectors records point and private colors. Zero has a separate sentinel value. The binary table on ordered vector pairs records private adjacency and the color of their line when the vectors are distinct and nonzero. Other pairs get a sentinel for the line field. Independently check root color and isolated color counts.

If the private edges form a cycle on a set that spans the vector space, enumerate its two orientations and the image of one starting vertex. Each candidate determines at most one linear map. More generally, equal unary values give candidate classes. Record the forced pairs from singleton classes. When there is exactly one private edge, try each of its two endpoint alignments in addition. For every case, extend compatible source and target pinned spans to full bases using the least vectors outside the span. Test the direct basis map once.

In the remaining cases let the pinned span have dimension $a$ and use coordinates $(u,q)$ on the pinned span and quotient. An allowable map sends $(u,q)$ to $(u+Bq,Dq)$, for an invertible quotient matrix $D$ and an arbitrary binary matrix $B$. Enumerate $D$ by choosing each column outside the span of its predecessors. Only the quotient matrices are enumerated.

For a fixed $D$, compare each unary block at $q$ to the block at $Dq$. Compare each binary block at $(q,r)$ to the one at $(Dq,Dr)$. For each block, try its finite translation vectors by XOR on the local table index. Check that every translated table entry agrees. An empty set of translations excludes $D$. Otherwise the translation set is a coset of the subgroup stabilizing the table. Take a first allowed shift $s$ and span the differences to it. The normals orthogonal to this span give equations for membership in the coset. Substitute $Bq$ and $Br$ as the shift variables. Reduce the resulting binary equations as described in the [local operations](library.md#binary-linear-equations). If they are consistent, the solution gives $B$. Use the two coordinate bases to recover the original point map, read the induced line and private maps, and pair isolated vertices by color. [Code](../point_line.py)
