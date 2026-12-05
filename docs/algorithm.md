# 串行图同构算法

`Graph(X, Y)` 接收两张显式简单图的邻接矩阵，返回 `[]` 或 `[代表同构, 源图自同构群的生成元]`。球扩张调用有界度字符串子过程，配置归约调用一般字符串子过程。各子过程按固定次序执行，完成后才返回完整答案。流程采用 Hajiaghayi 与 JafariRaviz 的继承分解。 [论文](https://arxiv.org/pdf/2611.01399v2)

从 `Graph(X, Y)` 开始，沿地址表可以逐条模拟每次调用。目录给出参数、返回值和基础运算规则。复杂度证明说明各类递归如何计费。 [子过程目录](procedures.md) · [正确性与复杂度](complexity.md)

## 输入和答案

- 所有顶点、位置、列表下标从零开始。置换 `g` 存成像的列表，`compose(g,h)[i] = g[h[i]]`，`identity(k) = [0,...,k-1]`。群值 `[k,[id,g1,...,gt]]` 的首项给出作用域大小。在生成元中保留一个恒等置换，空生成列表也能编码。
- 对位置集 `Omega`、作用群 `G` 和字符串 `x,y`，所求集合是所有满足 `y[g[i]] = x[i]` 的 `g in G`。非空答案编码为 `[r,[k,[id,h1,...,ht]]]`，表示 `r H`，其中 `H = <h1,...,ht> = Aut_G(x)`。空答案编码为 `[]`。
- 一个状态按固定顺序存 `[k, G, active, x, y, tower, rows, floor, h, N]`。`k` 是物理作用域大小，`active` 是长为 `k` 的 0/1 数组。颜色用共同的整数名。`tower` 保存实际分块及其比率、交错宽度上限和来源。`rows` 为空或保存行坐标、行内作用和列分块。`floor` 表示是否保留列限制，`h` 是可用的行构造次数，`N` 是本轮起始活动域大小。
- 选定原域的顺序、压缩颜色和固定平局次序是确定性操作。两侧的相同颜色记录获得同一个整数，先按原串再按目标串首次出现的顺序赋值。新鲜调用在自己的活动域上建立忠实像，调用方保留核与提升表。

~~~text
Graph(X, Y):
    if number of vertices differs: return []
    n ← number of vertices
    countX, countY ← two lists of n+1 zeros
    for i in increasing order with 0 ≤ i < n:
        dx, dy ← 0, 0
        for j in increasing order with 0 ≤ j < n:
            dx ← dx + X[i,j]
            dy ← dy + Y[i,j]
        countX[dx] ← countX[dx] + 1
        countY[dy] ← countY[dy] + 1
    if countX differs from countY: return []
    if countX[0] = n:
        S ← []
        for i in increasing order with 0 ≤ i and i+1 < n:
            g ← identity(n)
            g[i], g[i+1] ← i+1, i
            append g to S
        return [identity(n), S]
    v ← [n] followed by the two adjacency matrices in row-major order
    a ← F[5000173](v)
    if a[0] = 0: return []
    r ← the next n entries
    t ← the following entry
    S ← the next t*n entries cut into t rows of length n
    remove identity rows and retain the first occurrence of each other row
    return [r,S]

StringValue(k, generators, x, y):
    jointly replace the colors in x and y by integers starting at 0
    kept ← []
    for g in generators in order:
        if Membership[52]([[k,[identity(k)] followed by kept],g]) = 0:
            append g to kept
    G ← [k, [identity(k)] followed by kept]
    return [k, G, list of k ones, x, y, [], [], 0, 2, k]

GeneralString(k, generators, x, y):
    return F[0]([6, StringValue(k, generators, x, y)])

DegreeString(k, generators, x, y, d):
    return F[5000040]([max(6,d), StringValue(k, generators, x, y)])
~~~

`DegreeString` 的前提是作用群的组成因子都可嵌入 `Sym(d)`。`Graph` 根据输入的最大度构造满足该条件的调用。对于带色图，可以令原顶点带三个专用叶子和一条编码颜色的等长悬挂路径，依次在每个编码位置按位添加叶子，并在最后一个编码位置后保留两条路径边。所有原顶点恰好是度至少四的点，路径位序由距原顶点的距离确定。路径保证每个位置的含义一致。原顶点的固定对在共同颜色中另加相同的唯一编号。这样扩张顶点数为 $O(n\log(n+2))$，最大度增加至多四，返回后限制到原顶点即可。不同阶、冲突的固定对和颜色计数不等可在扩张前拒绝。

例如在两个位置上取允许群 `[2,[[0,1],[1,0]]]`，源色 `[0,1]`，目标色 `[1,0]`。按上式构造状态后，以度参数 6 调 `F[5000040]`。基础情况检查允许群中的恒等与互换。只有互换把源色送到目标，且只有恒等保持源色，所以返回 `[[1,0],[2,[[0,1]]]]`。这也是直接按地址表解释指令所得的值。

## 图归约

固定源根 `u` 和目标根 `v`，从它们的单点球开始。将目标球按当前代表同构重排，使旧球两侧位置对齐。按以下顺序逐层扩大，实际指令在图入口后的球比较表中。

~~~text
Rooted(X,u,Y,v):
    source_ball ← [u]; target_ball ← [v]; source_generators ← []
    current map ← u mapped to v
    B ← 6 + max(maximum degree of X, maximum degree of Y)
    repeat:
        make B slots over every vertex of each current ball
        over a vertex in the outer layer, place its neighbors outside the
            ball in the first slots, in vertex order; leave other slots blank
        if both balls have no live slot: return [current map, source_generators]
        if the two distinct live-endpoint counts differ: return []
        allowed slot generators ← lifts of source_generators that keep slot
            numbers, plus the swaps of consecutive slots over each vertex
        apply each generator to both coordinates of every ordered slot pair
        color each ordered pair on both sides by the blank/live pattern,
            equality of live endpoints, and adjacency of live endpoints
        a ← DegreeString(number of pairs, pair generators, colorsX, colorsY, B)
        if a is empty: return []
        recover the slot permutation of the representative and each source
            generator from its action on diagonal pairs
        for each live endpoint take its first slot and project the slot map
            to that endpoint's vertex; project old vertices by slot blocks
        append the new vertices to the two balls and set the representative
            and source_generators to their projected maps
        reorder target_ball so its entries are the images, under the new map,
            of the source_ball entries in the same order
~~~

同一个新点的所有槽由相等位识别，邻接位检查新层中的边，旧球到新层的边由槽归属检查。每个扩展都可提升为相容槽置换，槽作用的核只影响槽表示。投影整个字符串答案可生成全部固定根的自同构。无根比较按顺序尝试目标根。生成源图群时，把固定根群和送根到已求出的其它根像的移动生成元合并。对不连通的图按连通分量匹配，把分量内部的群及等类型分量的互换扩展到全图。 [论文第 9 节](https://arxiv.org/pdf/2611.01399v2)

## 字符串递归

以下流程标出每次调用的数学含义。求具体分块、群、证书、残余矩阵和扩展时，使用目录中的实际指令，包括本原商识别、列上的作用以及最后的提升。`fresh` 和 `continue` 都返回完整陪集。

~~~text
fresh(S):
    if active size ≤ N0: run the finite-base solver
    restrict to the faithful image on the active set and compress colors
    set N ← active size and h ← 2
    initialize the tower and all caps on each original orbit
    solve through continue, then lift through the stored image map

continue(S):
    if active size^10 ≤ N^9: return fresh(S)
    if the action has multiple orbits: return OrbitChain(S)
    if the active domain lies in a proper retained column:
        clear rows and floor, reset h to 2, retain the tower and its origins
    expose a primitive quotient of the whole current group above the floor
    if its order satisfies the small-quotient test:
        enumerate quotient elements and lift each; run continue in the
            full kernel with target pulled back by the lift
        merge the resulting exact cosets
    else if the exposed action has multiple Johnson coordinates:
        enumerate the actual preimage cosets of the base action
        insert the coordinate partitions and inherit each cap
        run continue for each exact restriction and merge
    else:
        split into at most two cosets of the preimage of the even factor
        if the preimage of the even factor is intransitive: run OrbitChain
        else: run GiantStep immediately for each target twist and merge

degree_continue(S,d):
    if active size ≤ N0: run the same finite-base solver
    if the action has multiple orbits: return OrbitChain(S)
    expose the primitive quotient using the actual stored tower
    if its order passes the degree order test: enumerate as above
    else recover the alternating socle and its coordinates
    if there is more than one coordinate:
        enumerate cosets of the actual socle preimage
        refine the tower by the coordinate intervals and recurse
    else normalize the single alternating factor and dispatch to the
        orbit chain or immediately to DegreeGiantStep
~~~

**轨道链。** 先取初始最大轨道，然后按其余原轨道顺序处理。当前剩余候选为 `r H` 时，把目标在该轨道上改为 `i ↦ y[r[i]]`。在 `H` 的限制像上求完整陪集，把代表与群一起通过原像提升，再更新 `r,H`。后来因条件缩小而分裂的轨道只继承其原轨道的塔，按新比率钳住每层 cap。对于穷尽的分支答案，取首个代表 `r0`，合并所有子答案的源侧生成元，并加入 `inverse(r0) ∘ ri`。这个合并只在穷尽了同一个完整问题的分支后使用。

## 大交错商

`phi` 是当前实际作用到理想标签的满同态。它带着物理位置到 Johnson 块的映射。一般递归中，若 `q^5 > N^2`，先恢复实际核轨道上的单标签或成对标签作用。单标签作用在没有保留行或其度更大时消耗一次 `h`，进入行正规形。转置行内坐标或重新编号不重置 `h`。

~~~text
LocalCertificate(A, T, x, inherited_state):
    A ← full preimage of the setwise stabilizer of T with even action on T
    W ← empty set
    loop:
        if image of A on T is proper: return [nonfull,W,A]
        E ← points outside W whose stabilizers in A have proper image on T
        if E is nonempty: V ← E
        else:
            U ← active points outside W
            K ← pointwise stabilizer of U in A
            if image of K on T is all Alt(T): return [full,W,A,K]
            V ← union of A-orbits Δ in U for which the pointwise
                 stabilizer of Δ has trivial image on T
        A ← the full subgroup preserving x on V
             obtained by lifting test-quotient cosets and inherited
             queries on their actual kernel orbits inside V
        W ← W union V
~~~

有序证书比较从两个有序测试元组的完整传输陪集开始，同步扩窗。每一侧按自己的端点群算新增窗口，要求两窗口对应，再以限制后的完整陪集继续。用当前端点群算所有源源、源目标和目标目标的比较，给等价的有序测试元组同一个颜色。聚合用完整证书群的轨道、支撑大小和比较类做以下递归。

1. 支撑足够大且没有占主导的轨道时，以轨道长度和实际块构造平衡分区。分区稳定子包括允许的块交换。
2. 主导类上已知了全部交错作用时，找保持源串的生成元提升。分成至多两种成对奇偶类，在由主导标签的逐点稳定子得到的物理半域上运行轨道链，再补回这些生成元。
3. 其余情况按共同锚点和轨道颜色产生共同调色板，以成对或固定元数细化取得平衡分区或非平凡齐次 coherent configuration。保持全部锚点分支。小配置用 `fresh` 解决完整有序对结构。大的配置从第一个矩形构造平衡分区或在实际继承轨道上解决其矩阵。
4. 把矩阵或配置的完整答案投影、扩张到全体理想标签并取正确奇偶类。用原父群取完整原像。只收紧父状态所选区间的 cap，再检查原始颜色。矩形子调用学到的 bounds 不写回父状态。完成全部聚合分支后合并。

行正规形把奇偶选择与行内变换分开。如果行内变换传递，则求所需的完整行传输表，在所有行同时施加相同残余参数和奇偶，并提升完整答案。如果行内变换不传递，则其轨道给出跨行的列。把旧塔按可分裂的区间因子重排到列塔，继承来源和 cap，并在同一轮继续。这个转换及矩阵终端的有理/整数和有限群运算都在[子过程目录](procedures.md)中展开。

有界度递归的大商步骤走同一证书和聚合流程。它省去行构造与矩形，任何配置都在至多 `q*q` 个位置上发起新鲜的一般调用。其它继承递归调用 `degree_continue`，保持原有塔和 cap。 [论文第 4–8 节及附录 A](https://arxiv.org/pdf/2611.01399v2)
