# 物理图的规约与回填

本页的 `X,cX` 表示物理邻接表和当前同名颜色。子图、分块、回填表都保留原编号。遇到并列时按排序键再按物理编号处理。两图之间选择的编号只确定一个代表，输出仍包含完整源群。 [统一主流程](algorithm.md)

## 稳定细化和分量

~~~text
Refine(X,cX,Y,cY):
    replace input color values by names from one common sorted dictionary
    repeat:
        if color multiplicities differ: return []
        for each vertex u on each side:
            key[u] ← [old color of u,
                      list of counts of neighbors of u in each common color]
        replace both sets of colors using the sorted distinct keys
        if the number of colors has not increased:
            if the new multiplicities differ: return []
            return [cX,cY]

SameColorCoset(cX,cY):
    r ← match the sorted source and target vertices of each common color
    S ← []
    for each source color in order:
        for each consecutive pair u,v in its sorted vertex list:
            g ← identity on all source vertices
            g[u],g[v] ← v,u
            append g to S
    return [r,S]

Components(G):
    visit vertices in increasing order
    for each unvisited u, make queue [u] and mark u visited
        repeatedly pop the first point, visit all its unvisited neighbors
            in increasing order, append and mark them
        output the sorted list of points marked by this queue

MatchComponents(X,cX,DX,Y,cY,DY,compare):
    if the multisets of component orders differ: return []
    T ← empty list of types
    for C in DX followed by DY:
        key ← [|C|, counts of each parent color on C]
        for a previous type with this key, in order of creation:
            let R be its representative component
            a ← compare(induced graph on R, R.colors,
                        induced graph on C, C.colors)
            if a is nonempty:
                store map p_C = a[0] from R to C
                store a[1] as generators on R if they have not been stored
                add C to the type and move to the next component
        if no previous type matched:
            append type with representative C and p_C = identity
    if any type has different source and target multiplicities: return []
    S ← []
    for each type:
        let C_0,...,C_j be its source components
        let D_0,...,D_j be its target components, in order
        set r on C_i to p_Di ∘ inverse(p_Ci)
        for each source C_i and each recorded generator g on the type representative:
            append p_Ci ∘ g ∘ inverse(p_Ci), extended by identity outside C_i
        for each consecutive pair C_i,C_(i+1):
            append the permutation swapping the two components via
                f = p_C(i+1) ∘ inverse(p_Ci) in one direction and inverse(f) in the other
    return [r, reduced S]
~~~

`Refine` 最多有两侧总顶点数次严格细化。分量比较中，每个候选调用只约束一对实际连通分量。共同类型的选择只需检验与第一个代表的同构。成功配对时，每种类型两端都非空，因而已有一次成功的代表比较提供源群。跨分量无边，分量交换和内群生成全部源群。 [原分解与共有类型](https://github.com/kasnria001/gi_research/blob/781f41b2b5979ce405cefdd448522efd9dad8a9b/docs/algorithm.md#algorithm-2-baseline-refinement-and-decomposition)

## 孪生点商和颜色矩形

~~~text
Twins(G,c):
    for each pair u < v with c[u] = c[v]:
        connect u and v in an auxiliary graph if
            G[u,w] = G[v,w] for all w distinct from u,v
    blocks ← Components(auxiliary graph on all vertices)
    for each block A:
        colors[A] ← [c[first(A)], |A|, internal edge bit or 0 for a singleton]
    for distinct blocks A,B:
        graph[A,B] ← G[first(A),first(B)]
    return [graph,colors,blocks]

LiftTwins(answer,P,Q):
    if answer is empty: return []
    lift any block map f by matching sorted members of A and f(A)
    r ← lift answer[0] between P and Q
    S ← lifts of the source block generators within P
    for each source block:
        append its adjacent member swaps extended by identity elsewhere
    return [r,reduced S]

FlipRectangles(X,cX,Y,cY):
    U,V ← copies of X,Y
    for every unordered common color pair C,D, including C = D:
        q ← |D| - indicator(C = D)
        a ← number of X-neighbors in D of the first source vertex in C
        if 2a > q:
            flip the bit of every distinct vertex pair of these colors on both sides
    return [U,V]
~~~

同色孪生是等价关系。块内邻接恒定，两块之间整表恒定。商色保存块内边位和大小，因此任一商映射可按任意块内配对回填。块内对称群是限制到商的核。翻转按具名色对同时做，稳定性保证每个受影响的行从 $a$ 个邻居降到 $q-a$。对跨类的另一方向有相同密度，度数也只降。配对始终保颜色，所以翻转前后代表和源群完全相同。 [旧算法的物理规约](https://github.com/kasnria001/gi_research/blob/2433680ccbf757f05cb09bc4a0f017eab2a15799/docs/algorithm.md)

## CFI 型奇偶云

~~~text
Clouds(G):
    require regular degree d = r*2^(r-2) for an integer r ≥ 3
        try r in increasing order starting at 3 until r*2^(r-2) ≥ d
    for all pairs u < v:
        count common neighbors by scanning the vertex list
        mark an auxiliary edge if the count exceeds 2^(r-3)
    blocks ← Components(auxiliary graph)
    require every block to be independent of size 2^(r-1)
    join two blocks in the base graph exactly when their rectangle is nonempty
    require the base to be connected and r-regular with no three- or four-cycle
        check cycles by scanning pairs of adjacent base vertices for a common
        neighbor and all distinct pairs for two common neighbors
    for each base edge e = {A,B}, with A first in the block order:
        in A, take the neighbor set in B of the first vertex
        require it contains half of B and name that half 0, the other half 1
        name the vertices of A with this neighbor set 0 and the others 1
        require half of A has each name and check the entire rectangle:
            an edge exists exactly when the two names for e agree
    for each block A:
        order its incident edges by the other block's number
        record each vertex's word of names in that order, as a bit mask
        require all words distinct and of one parity p[A]
    return [base,blocks,word data,p,sum(p) mod 2]
    any failed requirement returns FAIL

CloudMap(C,D,f):
    set mismatch[A] ← C.p[A] XOR D.p[f[A]]
    choose a spanning tree of C.base by the ordered queue search
        store each newly reached vertex's parent edge
    set every flip bit b[e] to 0
    for each nonroot block A in reverse discovery order:
        b[parent_edge(A)] ← mismatch[A]
        XOR mismatch[A] into mismatch[parent(A)]
    assert mismatch[root] = 0
    send a physical point of A to the vertex of f[A] whose bit at f[e]
        is its old bit at e XOR b[e], for each incident edge e
    return this map

SolveClouds(C,cX,D,cY):
    a ← Compare(C.base,one physical color per C block,
                D.base,one physical color per D block)
    if a is empty: return []
    r ← CloudMap(C,D,a[0])
    S ← [CloudMap(C,C,g) for each source base generator g in a[1]]
    using the same spanning tree, for each nontree edge:
        form its cycle by the edge and the unique tree path between its ends
        append the permutation that toggles exactly those edge coordinates
            in every incident cloud, keeping all clouds fixed
    return [r,reduced S]
~~~

跨云两点至多有 $2^{r-3}$ 个共同邻居。同云内相差两位的点有 $(r-2)2^{r-2}$ 个，这些翻转连通该奇偶类。因此合法构造的识别必找回原云。识别的所有表都经实际核验。换半名同时翻两个端点的局部奇偶，总奇偶始终是原图不变量。固定基图映射后，边翻转满足每云一条异或方程。生成树给任一可解右端一份解，非树边基本圈给零右端的全部生成元。比较基图用的是云的共同旧色。颜色在云内非恒定时，检测仍可用总奇偶判异构；相同总奇偶的其余颜色约束继续由主流程处理。 [共同邻居识别和奇偶证明](https://github.com/kasnria001/gi_research/blob/2433680ccbf757f05cb09bc4a0f017eab2a15799/paper/recent.tex)

## 三角纤维的真实符号压缩

~~~text
TriangleFibers(G):
    if some point has degree below 6: return FAIL
    mark each edge u,v that has any common neighbor
    fibers ← Components(the graph of marked edges on all input vertices)
    for each fiber C:
        for each internal edge u,v:
            W ← the common neighbors of u,v inside C
            make a set containing u,v and each w in W with a neighbor in W
        use the distinct sets as symbols of C, ordered by their sorted members
        require at least 5 symbols
        require every point belongs to exactly two symbols
        require every two different symbols meet in exactly one point
        require that two distinct points are adjacent inside C iff they share a symbol
        store both lookups between a point and its pair of symbols
    for each nonempty cross-fiber rectangle:
        require exactly one edge in every row and column
        require its matching preserves every adjacency bit within the fibers
        for each source symbol, map all its members through the matching
            use the symbol with exactly that image set as its image
            require that it is present
    return [fibers,symbol data,matchings]
    any failed requirement returns FAIL

SymbolGraph(T,c):
    for each fiber C:
        L_C ← the sorted list of distinct physical colors on C
        create one anchor with color [anchor, L_C]
        for each symbol i:
            σ_i ← sorted multiset of physical colors of its member points
            create its core i with color [core, σ_i] and join it to its anchor
        if |L_C| > 1:
            k ← least integer with 2^k ≥ |L_C|
            t ← least positive integer with t*(t-1)/2 ≥ k
            for each i and each layer a in 0,...,t-1:
                create i_a of color [copy, a, σ_i] and join it to core i
            assign the first k layer pairs a<b in lexicographic order to the k bits
            for the physical point {i,j} of each distinct symbol pair:
                w ← index of its color in L_C
                for each one bit of w at assigned layer pair a<b:
                    join i_a to j_b and j_a to i_b
    for every recorded cross-fiber matching:
        join each source core to the core of its matched symbol
    return the graph and its colors

LiftSymbols(answer,T,U):
    if answer is empty: return []
    for the representative and every source generator of answer:
        read its maps on anchors and cores
        map each physical point via the two images of its symbols
    return the resulting representative and reduced source generators
~~~

检验从实际三角边分量出发。若三方匹配产生跨块三角形，三角边会把涉及的块合在同一候选分量，仍按整份候选的星与矩形核验。匹配保持内部邻接，因而搬运每个实有星。层间码位读回全部原颜色，跨纤维两物理点相邻恰当同一符号匹配搬运它们全部两枚符号。基圈的匹配复合可以任意。每个实际压缩保完整陪集。 [三角纤维和跨匹配](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/triangle-fiber-matching-clock.md)

## 实际同步换位与大表删除

这里的表是同一原色中的一个实际点轨道。每份换位从原邻接的强制对开始，逐边通过后才加入生成群。父算法使用配套研究中满足 $2r\gt m$ 的大轨道删除，其中 $m$ 为当前最大稳定色类。 [同步换位、商和物理删除](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/dominant-alternating-orbit-reduction-clock.md)

~~~text
ForcedSwaps(G,c,u,v):
    requirements ← one entry {u,v} under their common color
    queue ← [{u,v}]
    while queue is nonempty:
        pop the first required pair a,b, ordered by vertex index
        for each color class C:
            L ← its points w with G[a,w] = 1 and G[b,w] = 0
            R ← its points w with G[a,w] = 0 and G[b,w] = 1
            if L and R are both empty: continue
            if either list does not have exactly one point: return FAIL
            e ← the unordered pair of their unique points
            if class C already has a different requirement: return FAIL
            if class C has no requirement:
                record e for C and append it to the queue
    g ← the permutation swapping all required pairs and fixing the rest
    if any original adjacency bit changes under g: return FAIL
    return g

DominantTables(G,c):
    m ← largest color-class size
    if m < 9: return [empty header, empty maps, G, c]
    E ← empty auxiliary edge set
    for each same-color pair u<v:
        g ← ForcedSwaps(G,c,u,v)
        if g succeeds: add all of its exchanged pairs to E
    tables ← the Components(V,E) of size r≥9 and 2r>m, sorted by color
    for each table A:
        require that it has a constant internal off-diagonal bit
        record [color of A, |A|, that bit] in header
    for each ordered-by-color pair A,B:
        if the rectangle is constant: store its bit in header
        else:
            require a square rectangle that is a perfect matching or its complement
            store the type in header and the matching bijection in the records
    for each connected cluster of the matching links:
        let its root be the first named table
        propagate the root's labels using a queue along matching links
        store λ_A from root labels to table A
        require every matching P from A to B satisfies P ∘ λ_A = λ_B
    for each vertex w outside all tables:
        require constant adjacency from w to each deleted table
        color w by [old color, list of these bits in table order]
    return [header, stored maps, induced graph of retained vertices, colors]

LiftTables(answer,A,B):
    if answer is empty: return []
    set r on the retained points to answer[0]
    for every matching cluster:
        align the root's labels by their order in A and B
        transport this alignment to table T by the two stored λ_T maps
        write those images into r
    S ← answer[1] extended by identity on the deleted points
    for every source cluster:
        for each adjacent pair of root labels:
            append the permutation swapping these labels in every table of the cluster
                by its stored λ_T, fixed elsewhere
    return [r,reduced S]
~~~

同构搬运强制对闭包和核验成功的换位，故这些换位生成的 $N$ 是源群的正规子群。辅助图的分量是它的点轨。每个生成元在一个轨道内至多一份换位，连通边换位生成该轨的全对称像。

对一个选出的 $r$ 点表，任何外点在表内的 $k$ 邻集若非空非满，会在该点的 $N$-轨内遍历 $\binom rk$ 个邻集。轨道大小至多 $m\lt 2r$，故 $k=1$ 或 $r-1$。每种邻集在该轨等量出现，且 $m\lt 2r$，所以恰好一份，得到同阶的匹配表或补匹配表。所涉第二个轨道也被删除。表内恒定来自全对称像。沿匹配环的复合与全对称群交换，只能是恒等。这样所有 `require` 均可由构造保证。每色至多一份大表，表名字被固定。任一保留点的对应和各匹配簇任意独立的根标签双射都能拼回原图，也覆盖全部原同构。研究给出的 $H/N$ 组成因子结论及短支撑推广仍在对应证明中。 [大交错因子证明](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/dominant-alternating-orbit-reduction-clock.md#为什么大交错商不能幸存) · [一般线性阶因子](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/obstacles-272.md)

## 谱端点的可认证支撑

`SpectralSupport` 使用稳定色类定义的零和空间检验严格端点。在可由实际点对恢复树或单环支撑时，走字段保持的完整支撑对应，并限制到物理点。 [惯性检验、支撑和树回填](spectral-support.md)
