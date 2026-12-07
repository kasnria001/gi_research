# 二元点线规约与剪切方程

本步骤从实际邻接取回线、点、私有配点和二元加法。tight-bound 分支使用活动的全 GL 线性映射精确兜底；匹配的最坏情况上下界见 [tight-worst-case-bound.md](tight-worst-case-bound.md)。输入已由主流程分离连通分量。 [原点线伪代码](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/combined-gi-pseudocode.md#4-点线坐标与剩余群的组合) · [旧剪切实现](https://github.com/kasnria001/gi_research/blob/2433680ccbf757f05cb09bc4a0f017eab2a15799/point_line.py)

## 从层和关联恢复坐标

~~~text
PointLineCoordinates(G,c):
    require a unique maximum-degree vertex r
    L,P,V ← the vertices at distances 1,2,3 from r
        find successive layers by listing all unseen neighbors of the last layer
    require that these layers and r cover the graph
    require |P|+1 is a power of 2 at least 4 and |V| = |P|
    next,line ← two empty lookup tables on unordered pairs of points
    for each ℓ in L:
        require its neighbors are r and exactly three points p,q,w of P
        for each of the three pairs of distinct points in the triple:
            require the pair has no entry
            store its third point in next, and ℓ in line
    require every unordered pair of distinct points of P has an entry
    for each p in P:
        require its neighbors outside L consist of one point v in V
        mate[p] ← v
    require the mates are all distinct

    indexing ← [zero], where zero is a new symbol
    for each p in P in physical order:
        if p already has an index: continue
        added ← [p if u = zero else next[{p,u}] for u in indexing]
        require all added points distinct and absent from indexing
        append added to indexing
    assign each point the bit mask equal to its index
    for each recorded pair {p,q}:
        require index[next[{p,q}]] = index[p] XOR index[q]

    point ← indexing
    for each index u:
        private[u] ← mate[point[u]] if u ≠ 0, otherwise a sentinel
        unary[u] ← [color of point[u],color of private[u]], or a sentinel at 0
        for each index v:
            if either index is 0 or u = v: binary[u,v] ← [0,no-line sentinel]
            else: binary[u,v] ← [G[private[u],private[v]],color of line[{point[u],point[v]}]]
    line_at_index[{u,v}] ← line[{point[u],point[v]}] for every pair of nonzero distinct indices
    edges ← all u<v with binary[u,v].edge equal to 1
    return [root and its color, point, private, line_at_index, unary, binary, edges]
    any failed requirement returns FAIL
~~~

层、三点线和私有配对由原边决定。异点的第三点给异或，相等点相加得零，零相加不动。发掘坐标时延展的索引是以固定次序标号的所有非零向量。验证全部第三点表后，任一图同构必在线性空间上可逆，并保持单点和二点表。反向的线像可任选该线的首个点对，取向量像对应的原线。根、点、线和配点因此全部恢复。原根与所有线相邻，故本结构的原最大度 $d$ 至少为 $(2^k-1)(2^k-2)/6$，其中 $k$ 为维数。

## 约束、商作用及完整答案

~~~text
SolvePointLine(P,Q,X,cX,Y,cY):
    if their numbers of vectors, root colors or edge counts differ: return []
    bucket all nonzero vectors by their unary values on each side
    if unary bucket multiplicities differ: return []
    fixed ← all pairs from a unary bucket with one vector on each side
    cases ← [fixed]
    if P.edges consists of a single edge {u,v}:
        let {a,b} be the single target edge
        cases ← [fixed + [(u,a),(v,b)], fixed + [(u,b),(v,a)]]
    else if the nonisolated part of P.edges is one cycle spanning the vectors:
        read its order c[0],...,c[l-1], starting at the least nonisolated index
            and choosing its least neighbor to go forward
        require that Q.edges also has exactly one such nonisolated cycle of length l
            otherwise return []
        read its cyclic order d[0],...,d[l-1] by the same rule
        cases ← fixed plus each cyclic alignment (c[j],d[(i+e*j) mod l])
                 for i = 0,...,l-1 and e = -1,+1
    partial ← PartialSymplecticComponentTransport(P,Q,cases)
    if partial ≠ NOT_APPLICABLE: return partial
    quadratic ← QuadraticLagrangianFiberTransport(P,Q)
    if quadratic ≠ NOT_APPLICABLE: return quadratic
    pending ← []
    for pairs in cases:
        compute [L,R,a] ← PairedBases(P,Q,pairs)
        if inconsistent: continue
        lists ← ColumnLists(P,Q,L,R,a)
        if a list is empty: continue
        append [L,R,a,lists] to pending
    symplectic ← FullSymplecticTransvectionTransport(P,Q,X,Y,pending)
    if symplectic ≠ NOT_APPLICABLE: return symplectic
    signature ← CosetBlockSignatureTransport(P,Q,pending)
    if signature ≠ NOT_APPLICABLE: return signature
    b,b2 ← largest and second largest sizes of the physical color classes
    fast ← SparseConstraintBasisTransport(P,Q,X,pending)
    if fast ≠ NOT_APPLICABLE: return fast
    fast ← SparseRelationSmallIndexTransport(P,Q,X,cX,Y,cY,b,b2,pending,cases)
    if fast ≠ NOT_APPLICABLE: return fast
    return EnumerateAllLinearPointLineTransports(P,Q)

PairedBases(P,Q,pairs):
    L,R ← [0],[0]
    for (u,v) in pairs in order:
        if u appears in L or v appears in R:
            if either is missing or the indices differ: return inconsistent
        else:
            extend L by a copy of its entries XOR u, and R using v
    a ← floor_log2(|L|)          # freeze the dimension of the prescribed span
    for each side separately:
        scan its nonzero physical vector masks in increasing order
        if a scanned vector is outside the span of the current list:
            extend that list by a copy of its entries XOR the scanned vector
    return [L,R,a]               # L and R now each list all 2^k vectors

ColumnLists(P,Q,L,R,a):
    lists ← []
    t ← floor_log2(|L|)-a
    for j = 0,...,t-1:
        w ← L[2^(a+j)]
        take every vector v with Q.unary[v] = P.unary[w]
        project v onto its last t bits in the basis R
            by looking up its index in R and dropping the first a bits
        append the distinct nonzero masks in increasing order to lists
    return lists

EnumerateColumns(lists):
    return VisitColumns([], {0}, lists)

VisitColumns(columns,span,lists):
    j ← length(columns)
    if j = length(lists): emit columns and return
    for h in lists[j] in increasing order:
        if h is outside span:
            VisitColumns(columns followed by h, span union {u XOR h for u in span}, lists)

SparseConstraintBasisTransport(P,Q,X,pending):
    if pending is empty: return NOT_APPLICABLE
    N ← number of nonzero vectors in P and Q
    k ← floor_log2(|pending[0].L|)
    require |pending[0].L| = 2^k and N = 2^k-1

    if all source unary values are one common value α
       and all target unary values are the same α
       and all source binary values on distinct pairs are one common value β
       and all target binary values are the same β:
        f ← identity on the nonzero vector masks
        S ← []
        for i = 0,...,k-1:
            for j = 0,...,k-1 with j ≠ i:
                define g(x) = x XOR (((x >> i) AND 1) << j)
                append VertexMap(g,P,P) to S
        return [VertexMap(f,P,Q),ReduceGenerators(|V(X)|,S)]

    [unaryX,unaryY,pairX,pairY] ← PairRefine2WL(P,Q)
    if histogram of [unaryX[u] for u=1,...,N] differs from
       histogram of [unaryY[u] for u=1,...,N]: return []
    if histogram of [pairX[u,v] for u ≠ v] differs from
       histogram of [pairY[u,v] for u ≠ v]: return []
    group nonzero vectors by unaryX and unaryY
    for each source vector q, group all r ≠ q by pairX[q,r]
    for each target vector q, group all z ≠ q by pairY[q,z]

    maps ← []
    unsupported ← false
    for [L,R,a,lists] in pending:
        LA ← the prefix L[0,...,2^a-1]
        RA ← the prefix R[0,...,2^a-1]
        if not TablesAgree(P,Q,LA,RA): continue

        if a = 0:
            d ← L[1]
            candidates ← target unary bucket with value unaryX[d]
            if its size differs from the source unary bucket size: continue
            for y in candidates:
                ExtendLinearBases([0,d],[0,y],1)
                if unsupported: return NOT_APPLICABLE
        else:
            ExtendLinearBases(LA,RA,a)
            if unsupported: return NOT_APPLICABLE

    if maps is empty: return []
    r0 ← the first map in maps
    S ← [inverse(r0) ∘ f for each later map f in maps]
    return [r0,ReduceGenerators(|V(X)|,S)]

ExtendLinearBases(LA,RA,j):
    if j = k:
        f ← VertexMap(VectorMap(LA,RA,k,[],[]),P,Q)
        append f to maps
        return

    W ← {LA[u] : 1 ≤ u < 2^j}
    Wtarget ← {RA[u] : 1 ≤ u < 2^j}
    unaryOutsideCount ← counts of unaryX colors on vectors outside W
    pairOutsideCount ← counts of pairX[q,r] for each q in W and r outside W
        build both count tables in one O(N^2) scan
    best ← NONE

    for each source vector d outside W:
        c ← unaryOutsideCount[unaryX[d]]
        if c ≤ 5 and (best = NONE or c < best.count):
            best ← [UNARY,d,unaryX[d],c]

    for each q in W:
        u ← the unique index with LA[u] = q
        for each r outside W:
            λ ← pairX[q,r]
            c ← pairOutsideCount[q,λ]
            if c ≤ 5 and (best = NONE or c < best.count):
                best ← [PAIR,q,r,λ,c]

    if best = NONE:
        unsupported ← true
        return

    if best.type = UNARY:
        [UNARY,d,color,c] ← best
        candidates ← target unary bucket of color, restricted to y outside Wtarget
        if its size ≠ c: return
        for y in candidates:
            if y in Wtarget: continue
            Lnew,Rnew ← ExtendPairedBasis(LA,RA,d,y)
            if TablesAgree(P,Q,Lnew,Rnew):
                ExtendLinearBases(Lnew,Rnew,j+1)
                if unsupported: return

    else:
        [PAIR,q,r,λ,c] ← best
        u ← the unique index with LA[u] = q
        qtarget ← RA[u]
        candidates ← target pair-label bucket at qtarget for λ, restricted to z outside Wtarget
        if its size ≠ c: return
        d ← q XOR r
        for z in candidates:
            dtarget ← qtarget XOR z
            if dtarget in Wtarget: continue
            if unaryX[d] ≠ unaryY[dtarget]: continue
            Lnew,Rnew ← ExtendPairedBasis(LA,RA,d,dtarget)
            if TablesAgree(P,Q,Lnew,Rnew):
                ExtendLinearBases(Lnew,Rnew,j+1)
                if unsupported: return

ExtendPairedBasis(LA,RA,d,dtarget):
    for x = 0,...,|LA|-1:
        Lnew[x] ← LA[x]
        Rnew[x] ← RA[x]
        Lnew[x+|LA|] ← LA[x] XOR d
        Rnew[x+|RA|] ← RA[x] XOR dtarget
    return [Lnew,Rnew]

PairRefine2WL(P,Q):
    N ← number of nonzero vectors
    for each ordered pair (u,v), u,v in 1,...,N:
        if u = v:
            sigX[u,v] ← [DIAGONAL,P.unary[u]]
            sigY[u,v] ← [DIAGONAL,Q.unary[u]]
        else:
            sigX[u,v] ← [OFF_DIAGONAL,P.binary[u,v]]
            sigY[u,v] ← [OFF_DIAGONAL,Q.binary[u,v]]
    [CX,CY] ← JointCompress(sigX,sigY)

    repeat:
        for each ordered pair (u,v):
            nextSigX[u,v] ← [CX[u,v],
                sorted multiset of [CX[u,w],CX[w,v]] over w=1,...,N]
            nextSigY[u,v] ← [CY[u,v],
                sorted multiset of [CY[u,w],CY[w,v]] over w=1,...,N]
        [NX,NY] ← JointCompress(nextSigX,nextSigY)
        oldCount ← number of distinct colors in CX and CY together
        newCount ← number of distinct colors in NX and NY together
        CX,CY ← NX,NY
    until newCount = oldCount

    unaryX[u] ← CX[u,u]
    unaryY[u] ← CY[u,u]
    pairX[u,v] ← CX[u,v] for u ≠ v
    pairY[u,v] ← CY[u,v] for u ≠ v
    return [unaryX,unaryY,pairX,pairY]

JointCompress(A,B):
    take all signatures appearing in A and B
    sort their distinct values lexicographically
    assign consecutive common integer colors in that order
    replace every signature in A and B by its common integer color
    return [A,B]

TablesAgree(P,Q,L,R):
    for x = 1,...,|L|-1:
        if P.unary[L[x]] ≠ Q.unary[R[x]]: return false
    for 1 ≤ x < y < |L|:
        if P.binary[L[x],L[y]] ≠ Q.binary[R[x],R[y]]:
            return false
    return true


SparseRelationSmallIndexTransport(P,Q,X,cX,Y,cY,b,b2,pending,cases):
    if length(cases) ≠ 1 or length(pending) ≠ 1: return NOT_APPLICABLE
    [L,R,a,lists] ← pending[0]
    if a ≠ 0: return NOT_APPLICABLE
    k ← floor_log2(|L|)
    require |L| = |R| = 2^k

    λP ← the line-color field of P.binary[L[1],L[2]]
    λQ ← the line-color field of Q.binary[R[1],R[2]]
    for 1 ≤ q < r < 2^k:
        if P.binary[L[q],L[r]].line_color ≠ λP
           or Q.binary[R[q],R[r]].line_color ≠ λQ:
            return NOT_APPLICABLE
    if λP ≠ λQ: return []

    Hx ← the colored simple graph on masks 1,...,2^k-1
        with vertex color P.unary[L[q]]
        and edge qr exactly when P.binary[L[q],L[r]].edge = 1
    Hy ← the analogous graph using Q and R
    if max_degree(Hx) > 5 or max_degree(Hy) > 5:
        return NOT_APPLICABLE

    iso ← BallGraph(Hx,Hx.colors,Hy,Hy.colors)
    if iso is empty: return []

    N ← 2^k-1
    G ← [N,[identity(N)] followed by ReduceGenerators(N,iso[1])]

    fixed ← []
    for q=1,...,N:
        if every generator g of G fixes q-1:
            append [L[q],R[iso[0][q-1]]] to fixed
    if fixed is nonempty:
        [L1,R1,a1] ← PairedBases(P,Q,fixed)
        if inconsistent: return []
        lists1 ← ColumnLists(P,Q,L1,R1,a1)
        if any list in lists1 is empty: return []
        C1 ← the product of the sizes of all lists in lists1
        J ← b! * b2!
        if C1 > J*J: return CellChain(X,cX,Y,cY,b,J)
        result ← empty coset accumulator
        for columns in EnumerateColumns(lists1):
            D ← the linear map given by columns
            equations ← ShearEquations(P,Q,L1,R1,a1,D)
            if equations are inconsistent: continue
            solution ← SolveBinary(equations,a1*(k-a1))
            if solution is inconsistent: continue
            [B1,kernel1] ← solution
            f1 ← VertexMap(VectorMap(L1,R1,a1,B1,D),P,Q)
            K1 ← [inverse(f1) ∘ VertexMap(
                    VectorMap(L1,L1,a1,B1 XOR h,D),P,P)
                  for each h in kernel1]
            add [f1,K1] to result
        return result

    cap ← N^4
    [T,Kgens,status] ← RightCosetsByLinearSubgroup(G,k,cap)
    if status = TOO_LARGE: return NOT_APPLICABLE

    choose the first t in T for which
        f0perm[q-1] ← iso[0][t[q-1]] for every q=1,...,N
        LinearPermutation(f0perm,k) = true
    if no such t exists: return []

    define f0(0)=0 and f0(q)=1+f0perm[q-1] for q>0
    D0 ← [f0(1),f0(2),f0(4),...,f0(2^(k-1))]
    equations ← ShearEquations(P,Q,L,R,0,D0)
    if equations are inconsistent: return NOT_APPLICABLE
    [B0,kernel] ← SolveBinary(equations,0)
    if kernel is nonempty: return NOT_APPLICABLE

    r ← VertexMap(VectorMap(L,R,0,B0,D0),P,Q)
    S ← []
    for g in Kgens:
        define fg(0)=0 and fg(q)=1+g[q-1] for q>0
        Dg ← [fg(1),fg(2),fg(4),...,fg(2^(k-1))]
        append VertexMap(VectorMap(L,L,0,[],Dg),P,P) to S
    return [r,ReduceGenerators(|V(X)|,S)]

LinearPermutation(g,k):
    define f(0)=0 and f(q)=1+g[q-1] for q=1,...,2^k-1
    for q=0,...,2^k-1:
        for j=0,...,k-1:
            e ← 2^j
            if f(q XOR e) ≠ f(q) XOR f(e): return false
    return true

RightCosetsByLinearSubgroup(G,k,cap):
    # Enumerate right cosets tK, where K = G intersect GL(k,2)
    N ← G's permutation degree
    S ← G's generators in input order followed by their inverses
    T ← [identity(N)]
    queue ← [identity(N)]
    Schreier ← []
    while queue is nonempty:
        t ← pop the first element of queue
        for s in S:
            x ← s ∘ t
            found ← false
            for u in T in insertion order:
                h ← inverse(u) ∘ x
                if LinearPermutation(h,k):
                    if h is not identity: append h to Schreier
                    found ← true
                    break
            if not found:
                append x to T
                append x to queue
                if |T| > cap: return [[],[],TOO_LARGE]
    return [T,ReduceGenerators(N,Schreier),COMPLETE]


VectorMap(L,R,a,B,D):
    for each index i in L, split it into low a bits u and upper bits q
    compute B*q and D*q by XOR of the columns selected by one bits of q
    set map[L[i]] ← R[(u XOR B*q) + 2^a*(D*q)]
    return map

VertexMap(f,P,Q):
    send the root of P to the root of Q
    for each nonzero index u:
        send its point and its mate to the point and mate at f[u] on the target
    for every source line, take two of its point indices u,v in order
        send the line to the target line at the unordered pair {f[u],f[v]}
    return the resulting map
~~~

循环的判据是非孤立支点都度二、队列搜索只得到一个连通分量、且支点掩码生成全空间。检验张成时从 $\lbrace 0\rbrace$ 起逐点做上述异或扩展。每个基础组生成元是一条坐标指令，在 $L$ 基下把某一位 $q_j$ 加到某一位 $u_i$，或把 $q_j$ 加到 $q_i$（$`i\ne j`$）。逐条在全部 $2^k$ 个掩码执行。比较每个源一元字段与其像的一元字段，并比较每个源二元字段与两下标的像处的二元字段，便可核验一份向量映射。前类生成任意剪切，后类经列加法及三个列加法实现的交换生成全部可逆商。空陪集累加器在第一次得到答案时存代表，随后增添各分支的源生成元和代表差，按主流程的成员删除规则保留。


字段提取约定：`EDGE_BIT` 取 `P.binary[u,v].edge`，`LINE_COLOR` 取 `P.binary[u,v].line_color`，`PAIR_LABEL` 取整个二元元组。源侧选出的字段和值在目标侧原样使用；若目标关系图的度数序列或连通性不匹配，则可以直接拒绝，因为任何合法点线映射都必须保持该字段关系。

## 联合 2-WL 对色细化

在构造稀疏候选桶之前，`PairRefine2WL` 对非零向量上的全部有序点对运行二维 Weisfeiler–Leman 细化。初始对角颜色记录 unary 值，非对角颜色记录完整 binary 元组；每轮用所有中间点 $w$ 的颜色对
\[
(\chi_t(u,w),\chi_t(w,v))
\]
的排序多重集细化当前有序对颜色。源、目标两侧始终联合压缩，因此相同整数颜色表示同一个结构签名。

签名保留旧颜色，故只会细分，不会合并。至多 $N^2-1$ 轮后稳定。稳定对角色作为新的 unary 颜色，稳定非对角色作为新的 binary 候选标签。对角和非对角颜色直方图分别比较；若不一致，任何点线同构都不可能存在。

任何真实点线同构保持初始 unary/binary 表，因此归纳保持每一轮 2-WL 颜色。故细化后的颜色桶仍是所有真实同构必须满足的必要条件。它们只用于缩小候选集，最终仍由原始完整表 `TablesAgree` 核验，不会把 2-WL 等价误当成同构。

## 从实际邻接恢复辛地址并认证全部真换位

这一终端吸收旧研究 `gi_algorithm/docs/true-symplectic-transvections.md` 的核心思路：不要求二元边位已经是当前 PointLine 坐标中的双线性表，而是先从私有关系图的邻接矩阵恢复一个内在辛空间，再逐个检查其辛换位是否也保持 PointLine 的加法线结构。

设 $A$ 是 $P.binary$ 的私有邻接位矩阵，阶为 $N=2^k-1$。在
\[
E=\mathbb F_2^N/\ker A
\]
上定义
\[
\beta([x],[y])=x^{\mathsf T}Ay.
\]
因为 $A$ 对称且对角为零，这是非退化交替空间。用同构 $[x]\mapsto Ax$ 把 $E$ 实现为 $\operatorname{im}A$；第 $q$ 个 PointLine 向量点的地址是
\[
p_q=Ae_q.
\]
要求 $\operatorname{rank}A=k$，且 $p_1,\ldots,p_N$ 两两不同并且非零。由于 $N=2^k-1$，这些地址恰好枚举 $E\setminus\{0\}$。选 $k$ 个独立列作为基，得到每个 $p_q$ 的隐藏坐标 $\alpha_q\in\mathbb F_2^k$，以及 Gram 矩阵 $J$。有
\[
\alpha_q^{\mathsf T}J\alpha_r=A[q,r].
\]

对每个隐藏方向 $w\ne0$，构造辛换位
\[
\tau_w(z)=z+\beta(z,w)w.
\]
通过地址反查得到其在 PointLine 向量点上的置换
\[
\phi_w(q)=\alpha^{-1}(\tau_w(\alpha_q)).
\]
检查
\[
\phi_w(q+r)=\phi_w(q)+\phi_w(r)
\quad\text{对所有不同非零 }q,r.
\]
这是该置换延拓为 $\mathbb F_2^k$ 线性映射、从而保持全部三点线 $\{q,r,q+r\}$ 的充要条件。还要求 unary 值和线颜色在各自输入上全局恒定，且源、目标的常值分别相等。若有任一 $w$ 不通过，本终端返回 `NOT_APPLICABLE`，而不是猜测未找到的群交。

若全部 $N$ 个方向都通过，则辛换位生成定理说明它们生成整个 $\operatorname{Sp}(E,\beta)$。每个生成元已被认证为 PointLine 线性映射，且私有边位由 $\beta$ 给出，其他 unary/line-color 字段为常值。因此源 PointLine 图的完整自同构群恰为该辛群（再经 `VertexMap` 提升到物理顶点）。

目标侧同样要求邻接矩阵秩为 $k$ 且列地址恰好枚举全部非零隐藏向量；否则源目标不可能同构。对两侧 Gram 矩阵作辛 Gram–Schmidt，得到任意一个隐藏辛等距 $H:E_X\to E_Y$。定义
\[
d(q)=\alpha_Y^{-1}(H(\alpha_X(q))).
\]
检查 $d(q+r)=d(q)+d(r)$。若不成立，则没有 PointLine 同构：任何其他隐藏辛等距都形如 $H\circ g$，其中 $g\in\operatorname{Sp}(E_X)$；而每个这样的 $g$ 在源 PointLine 坐标中已经是线性自同构，所以右复合一个线性双射不可能把非线性的 $d$ 变成线性映射。若通过，则 $d$ 是唯一需要的线性代表；常值 unary/line-color 和辛配对保证完整表被保持。

~~~text
FullSymplecticTransvectionTransport(P,Q,X,Y,pending):
    if length(pending) != 1 or pending[0].a != 0:
        return NOT_APPLICABLE
    if source unary and source line-color fields are not each globally constant:
        return NOT_APPLICABLE
    if target constants do not match source constants:
        return []

    [alphaX,inverseX,JX] ← ObservedSymplecticAddresses(P.edge)
    if FAIL: return NOT_APPLICABLE
    for each nonzero w in F_2^k:
        phi_w(q) ← inverseX(tau_w(alphaX[q]))
        if phi_w(q XOR r) != phi_w(q) XOR phi_w(r)
           for some distinct nonzero q,r:
            return NOT_APPLICABLE

    [alphaY,inverseY,JY] ← ObservedSymplecticAddresses(Q.edge)
    if FAIL: return []
    H ← SymplecticIsometry(JX,JY)
    d[q] ← inverseY(H(alphaX[q])) for every q
    if d is not additive: return []

    r ← VertexMap(VectorMap(L,R,0,[],[d[2^i] for i=0,...,k-1]),P,Q)
    if r does not preserve the physical graph: return NOT_APPLICABLE

    S ← []
    for each nonzero w in F_2^k:
        columns[i] ← phi_w(2^i) for i=0,...,k-1
        append VertexMap(VectorMap(L,L,0,[],columns),P,P) to S
    return [r,ReduceGenerators(|V(X)|,S)]

ObservedSymplecticAddresses(A):
    require A is symmetric with zero diagonal
    require rank(A)=k and N=2^k-1
    p[q] ← column q of A
    require all p[q] are distinct and nonzero
    choose a basis p[b_1],...,p[b_k] of im(A)
    alpha[q] ← coordinates of p[q] in this basis
    J[i,j] ← A[b_i,b_j]
    require J is nondegenerate alternating
    verify alpha[q]^T J alpha[r] = A[q,r] for all q,r
    return [alpha, inverse-address-table, J]
~~~

**正确性。** 对任意图自同构，邻接矩阵的列地址及其配对被搬运，故其在 $E$ 上诱导唯一辛变换。反过来，若该辛变换保持 PointLine 加法，则它保持所有三点线；加上私有边和常值字段，就保持整个图。全部非零辛换位生成 $\operatorname{Sp}(E,\beta)$，因此返回的生成元恰好生成完整源自群。跨图代表由任意辛等距诱导；加法检验既是必要条件也是充分条件。

**费用。** 对 $N$ 阶邻接矩阵做二元消元、恢复所有列地址及 Gram 矩阵为多项式时间。枚举 $N$ 个辛方向，每个方向检查 $O(N^2)$ 个加法三元组，总费用 $O(N^3\operatorname{polylog}N)$；输出 $N$ 个物理生成元的回填也是 $O(N|V(X)|)$。所以该终端是确定性多项式时间，不展开 $\operatorname{Sp}(k,2)$，也不枚举 $GL(k,2)$。

它正好解决标准辛图及线性重标号辛图上的极大各向同性子空间障碍。它不解决任意随机置换共轭：若真实辛换位没有一个保持 PointLine 加法，该终端会安全回退。这个边界与旧研究中“无真换位的高秩输入”一致，后续需要处理可用方向图的非平凡分量，而不能把“未找到真换位”误认为自群平凡。

## 非退化真辛换位分量剥离

本节把 `gi_algorithm/docs/true-symplectic-transvections.md` 的方向图分量方法用于 PointLine。当前第一版只处理源、目标各恰有一个可认证的完整非退化分量，且初始 `cases=[[]]` 的入口；多个同型分量的匿名配对尚未接入。

### 真方向必须保持完整表

对每个隐藏辛方向 $w\ne0$，先照前节恢复其物理点置换 $\phi_w$，然后要求同时满足：
[
\phi_w(q+r)=\phi_w(q)+\phi_w(r),\quad
P.unary[q]=P.unary[\phi_w(q)],\quad
P.binary[q,r]=P.binary[\phi_w(q),\phi_w(r)].
]
binary 比较完整的二元记录，既含私有边位，也含点对所在线的颜色。这样得到的集合 $\mathcal T_P$ 恰好是完整 PointLine 自同构中的真辛换位方向。跨图同构共轭辛换位，故把源、目标真方向集合及其配对图的连通分量相互搬运。

在 $\mathcal T_P$ 上按 $\beta(u,v)=1$ 连边。对每个连通分量 $C$，令 $S=\langle C\rangle$。若 $C=S\setminus\{0\}$ 且 $\beta|_S$ 非退化，则全部 $\tau_w$（$w\in C$）生成
[
K_S=\operatorname{Sp}(S,\beta|_S),
]
并在 $S^\perp$ 上恒等。每个生成元都通过完整表检查，所以 $K_S$ 是真实的 PointLine 线性自同构群。不同方向图分量的张成空间彼此正交。

### 规范化并降低剩余维数

若源、目标各恰有一个这样的分量，维数同为 $s$，任选两侧辛基并逐项配对。将隐藏辛基向量通过地址逆表转回物理 PointLine 点，作为初始固定点对。任意真实跨图同构在该分量上的限制都是辛等距；因为源侧已有完整 $\operatorname{Sp}(S)$ 自同构群，可以在源侧复合一个 $K_S$ 元素，把任意同构规范化到所选辛基映射。因此这个点钉不损失任何同构陪集。

固定该基后，残余线性映射在 $S$ 上已被完全确定。由 $S$ 非退化，它必须把 $S^\perp$ 映到目标 $S'^\perp$，没有跨块剪切。剩余商维数从 $k$ 降到 $k-s$。残余求解器给出逐点固定 $S$ 的稳定子 $H$；加入所有真换位生成元即可恢复完整源群：
[
\operatorname{Aut}(P)=\operatorname{Sp}(S)\times H.
]

伪代码、证明和费用见[非退化真辛换位分量剥离](pointline-transvection-components.md)。额外检测费用为 $O(N^3+N|V(X)|)$，而原列枚举的剩余候选乘积上界变为
[
C_{\rm res}\le\min(b,2^{k-s})^{k-s}.
]
该入口不改变无证书输入的一般最坏上界。

## Gold-cube Lagrangian 交群终端（商函数恢复已证明，物理 lift 尚未接入主流程）

本终端专门处理商函数线性等价于 \(x\mapsto x^3\) 的奇数维 APN 情形。它不枚举 \(GL(t,2)\)，而是先恢复商函数到标准 Gold 形式的线性等价，再用两个生成元输出完整交群。

~~~text
GoldCubeLagrangianTransport(P,Q):
    recover observed symplectic addresses alphaP,alphaQ
    compute their additivity radicals RP,RQ
    require both radicals are Lagrangian of dimension t and t is odd, t>=5
    construct quotient functions fP:V/RP -> RP* and fQ:V/RQ -> RQ*

    [LiP,LoP] ← CanonicalizeGoldCube(fP)
    [LiQ,LoQ] ← CanonicalizeGoldCube(fQ)
    if either canonicalization returns NOT_APPLICABLE:
        return NOT_APPLICABLE

    # Convention: fP = LoP o sigma o inverse(LiP), likewise for Q.
    B ← LiQ o inverse(LiP)
    C ← LoQ o inverse(LoP)
    require fQ(B(x)) = C(fP(x)) for every quotient x

    for each side Z in {P,Q}:
        choose a physical linear splitting V_Z=R_Z ⊕ W_Z
        choose a hidden symplectic splitting E_Z=L_Z ⊕ L_Z^*
        express alpha_Z(u+s_Z(xi))=(P_Z*u+gamma_Z(xi), f_Z(xi))
        solve over F_2 for linear M_Z and symmetric H_Z:
            gamma_Z(xi)+M_Z*xi = H_Z*f_Z(xi) for every xi
        if no solution: return NOT_APPLICABLE
        replace the physical section by s'_Z(xi)=s_Z(xi)+P_Z^(-1)M_Z*xi
        define N_Z(u+s'_Z(xi))=(Lo_Z^T*P_Z*u, Li_Z^(-1)*xi)

    T ← N_Q^(-1)*N_P
    source_generators ← N_P^(-1)*{g_alpha,g_F}*N_P
    verify T preserves point-line addition and the full unary/binary tables
    verify both source_generators preserve the source tables
    if any verification fails: return NOT_APPLICABLE
    return [T,source_generators]

    alpha ← a primitive element of F_(2^t)
    source quotient generators:
        B_alpha(x)=alpha*x, C_alpha(y)=alpha^3*y
        B_F(x)=x^2, C_F(y)=y^2
    conjugate these by LiP,LoP and lift using A_R
    verify the two physical source generators
    return [verified transporter, verified source generators]

CanonicalizeGoldCube(f):
    require f(0)=0 and f is a permutation
    require every nonzero Jacobian slice J_f(x) has rank t-1
    sigma(x) ← x^3 over the fixed canonical field F_(2^t)
    w ← (1, alpha, alpha^2), where alpha is primitive in F_(2^t)
    # Theorem 4.2 proves this fixed reference triple is rigid.
    for each ordered independent target triple v=(v1,v2,v3) in the domain of f:
        S ← solutions of
             X J_f(vi)=J_sigma(wi) Y, Y vi=wi, i=1,2,3
        if dim(S) != 0: continue
        [X,Y] ← the unique solution
        if X or Y is singular: continue
        derive the remaining EA correction C0,a
        require C0=0 and a=0
        require sigma(x)=X*f(Y^(-1)*x) for every x
        return [Li=Y^(-1), Lo=X^(-1)]
    return NOT_APPLICABLE
~~~

**安全性。** 本原型只在完整 truth table、加法及所有生成元都逐项核验通过后返回。若没有 rigid triple 或没有找到候选，它返回 NOT_APPLICABLE，主流程继续走原精确兜底，因此不会因启发式失败而漏解。

**复杂度。** 令 \(q=2^t\)。固定参考三元组后，只需枚举至多 \(O(q^3)\) 个目标三元组；每个只解一个含 \(2t^2\) 个二元未知量的线性系统。正确候选的系统零维。即使对每个零维候选都做一次完整 \(O(q)\) 函数核验，总费用也不超过 \(O(q^4\operatorname{poly}(t))\)。原 PointLine 图阶 \(n=\Theta(q^4)\)，故商函数恢复为 \(O(n\operatorname{polylog}n)\)。
**刚性定理。** 第 4.2 节已证明标准三元组 \((1,\alpha,\alpha^2)\) 对所有奇数 \(t\ge5\) 都是刚性的；第 4.3 节证明正确目标三元组的解空间维数与该标准系统相同。因此可固定标准参考三元组，不需要搜索源侧参考三元组。\(t=9\) 中落在真子域 \(\mathbb F_8\) 的其他三元组仍可能不刚性，但不影响使用固定本原元三元组。

详细分类、有限验证及刚性证明见 [Gold-cube group intersection](gold-cube-group-intersection.md)。**范围限制。** quotient canonicalization 的刚性证明已经完成，但本节的完整 PointLine 物理 lift（从 quotient 等价恢复 A、纤维偏移与对称剪切，并在完整物理表上返回全部生成元）仍是研究伪代码，尚未接入活动主流程。因此目前只能宣称 Gold-cube quotient 恢复有多项式时间算法，不能宣称整个 PointLine/GI 主流程已因此获得多项式最坏上界。

## 二次 Lagrangian 纤维群交终端

该终端在块签名搜索之前识别一个精确的二次商映射类。它不尝试对任意置换求群交；只有两侧都通过以下完整证书时才返回，否则返回 NOT_APPLICABLE。

~~~text
QuadraticLagrangianFiberTransport(P,Q):
    require P and Q have constant unary values and constant line colors
    recover hidden symplectic addresses alphaX, alphaY and their forms
    if either recovery fails: return NOT_APPLICABLE

    RX ← {h : alphaX(x+h)=alphaX(x)+alphaX(h) for every x}
    RY ← the analogous target radical
    require RX,RY are t-dimensional subspaces and t=k/2
    require alphaX(RX), alphaY(RY) are Lagrangian subspaces

    choose linear complements WX,WY and dual hidden quotient bases
    express each address map as:
        alphaX(u,xi) = (PX*u + gammaX(xi), fX(xi))
        alphaY(v,eta) = (PY*v + gammaY(eta), fY(eta))
    require gammaX and gammaY are linear maps

    DX ← RecognizeQuadraticFiberPermutation(fX)
    DY ← RecognizeQuadraticFiberPermutation(fY)
    if exactly one succeeds: return []
    if both fail: return NOT_APPLICABLE
    if their primitive irreducible minimal polynomials differ: return []

    canonicalize both quotient maps to
        sigma(a,z)=(a,z+a*M*z)
    use the exact pair classification:
        B(w,D)(a,z)=(a,a*w+D*z)
        C(w,D)(a,z)=(a,a*(I+M)*w+D*z)
        w ranges over a basis of F_2^(t-1)
        D is generated by M

    choose one canonical quotient pair (C,B)
    set A=C^(-T) on the hidden Lagrangian
    solve the linear fiber-offset equations for physical cross block T
        and symmetric hidden shear S:
        PY*T(xi) + gammaY(B*xi)
          = A*gammaX(xi) + A*S*fX(xi)
    require S symmetric and verify the resulting full map on every table entry
    construct the full source group generators from:
        the t-1 additive w generators,
        the centralizer generator M,
        the one allowed symmetric shear
    lift all generators to physical PointLine permutations and verify them
    return [the verified cross-transporter, the verified source generators]
~~~

**正确性依据。** [稳定子链与二次纤维分类](lagrangian-stabilizer-chain.md)证明：极化映射的秩分层唯一恢复超平面 \(H\)；归一化后的商置换由一个不可约算子 \(M\) 决定；所有满足 \(C\sigma=\sigma B\) 的线性对恰好是上述 \(B(w,D),C(w,D)\)。由于任何物理 PointLine 同构都是线性的，并且必须保持加法根 \(R\)，其隐藏辛映射必稳定对应 Lagrangian 子空间，因而必在该抛物子群中。剩余纤维偏移只含线性未知量 \(T,S\)，可由二元线性方程精确求出。最终仍对完整 unary/binary 表、加法和每个源群生成元逐项核验。

**费用。** additivity radical 需要 \(O(N^2)\) 次表访问；商置换只有 \(2^t=\Theta(\sqrt N)\) 个输入；极化秩、循环向量、最小多项式和线性纤维方程均为多项式时间。该终端输出 \(O(t)\) 个生成元。因此在其识别的输入类上，transport 与完整自群生成元都能在 \(\operatorname{poly}(n)\) 时间内得到。

**范围限制。** 该识别器要求 quotient polar map 有“秩一超平面”结构。旧 Gold-cube 族的每个非零极化映射秩均为 \(t-1\)，因此本终端正确返回 NOT_APPLICABLE；它没有消除旧分支的全局 \(2^{\Theta((\log n)^2)}\) 最坏情况障碍。

## 可选实验后端：PointLine 最小忠实关系辅助图（不在 tight-bound 主流程中调用）

粗辛分量 profile 只记录逐点/逐对轨道类型，不能保证同一全局映射同时实现全部记录；相关三元组秩反例见[历史 profile 说明](pointline-anonymous-transvection-components.md)。这是一个精确的可选 GI 后端，用于实验和性能对比；tight-bound 主流程不调用它，以免无预算 Bliss 破坏可证明的最坏情况上界。当前主流程的活动精确兜底是后文的全 GL 线性映射枚举。

对每个 \(q\in\mathbb F_2^k\) 建一个 ADDRESS 节点，颜色记录 unary 值及零标记。对每个无序非零点对 \(q<r\)，在 ADDRESS-\(q\) 和 ADDRESS-\(r\) 之间放一条带色边，颜色记录完整 binary 元组。再建一个加法记录点 \(D_{q,r}\)，用两条同色 ADD-ENDPOINT 边连接 \(q,r\)，用 ADD-SUM 边连接 \(q+r\)。这里的 \(q\) 是 PointLineCoordinates 从三点线结构恢复的物理向量坐标，因此第三端点就是物理坐标 XOR；不使用私有邻接矩阵的隐藏辛地址。

**正确性。** 任一 PointLine 同构保持三点线，故满足 \(f(q+r)=f(q)+f(r)\)，并保持 unary/binary，所以会诱导辅助图同构。反过来，辅助图同构诱导地址双射 \(f\)；加法记录强制它对所有不同非零 \(q,r\) 满足加法，零和相等情形平凡，故 \(f\) 是线性双射。ADDRESS 颜色和 binary 带色边保证完整表保持，故 \(f\) 是 PointLine 同构。加法记录点由端点对唯一确定，binary 边细分点由端点和颜色唯一确定，所以
\[
\operatorname{Aut}(P)\cong\operatorname{Aut}(\mathcal R_P).
\]
Bliss 的源自同构生成元限制到 ADDRESS 节点后，直接给出完整 PointLine 自群生成元。

原辅助图有 \(N+1+\binom N2\) 个节点和 \(4\binom N2\) 条带色边，其中 \(N=2^k-1\)。由于原物理图阶 \(n=\Theta(N^2)\)，辅助图点数和边数都是 \(O(n)\)。Bliss 边细分后仍是 \(O(n)\) 规模。这个回退只调用一次 GI transporter，不枚举 \(GL(k,2)\)，也不枚举分量排列。

~~~text
BuildPointLineRelationAuxiliaryGraph(P):
    create ADDRESS node A_q for every q=0,...,N
        color(A_q) ← [ADDRESS, P.unary[q], q=0]
    for every unordered pair 1 ≤ q < r ≤ N:
        add colored edge A_q A_r with color [BINARY, P.binary[q,r]]
        create ADDITION_RECORD node D_(q,r)
        connect D_(q,r) to A_q and A_r with ADD-ENDPOINT edges
        connect D_(q,r) to A_(q XOR r) with an ADD-SUM edge
    return the colored graph

FaithfulPointLineTransport(P,Q):
    AX ← BuildPointLineRelationAuxiliaryGraph(P)
    AY ← BuildPointLineRelationAuxiliaryGraph(Q)
    [phi,AutGenerators,status] ← ColoredGraphTransport(AX,AY)
    if status = BACKEND_UNAVAILABLE or TOO_LARGE:
        return NOT_APPLICABLE
    if status = NO_ISOMORPHISM: return []

    f[q] ← ADDRESS-q image under phi
    verify f is a bijection and f(0)=0
    for all q,r:
        verify f(q XOR r)=f(q) XOR f(r)
    verify all unary and complete binary values
    if any verification fails: return NOT_APPLICABLE

    representative ← VertexMap(f,P,Q)
    generators ← []
    for each auxiliary automorphism generator g:
        h[q] ← ADDRESS-q image under g
        verify h is additive and preserves the complete source table
        append VertexMap(h,P,P) to generators
    return [representative,ReduceGenerators(generators)]
~~~


这个可选后端可以在专用辛终端、块签名和稀疏约束路径之后调用，但它不属于本分支的活动主流程。若无预算地启用 Bliss，下面的 tight-bound 定理不再适用。

## 活动精确兜底：穷举全部线性映射

本分支将下面的线性映射枚举作为活动精确兜底，不调用无预算 Bliss。PointLine 的三点线结构已经强制任一同构满足 \\(f(q+r)=f(q)+f(r)\\)，所以任何同构都由 \\(k\\) 个基向量的像唯一决定。

~~~text
EnumerateAllLinearPointLineTransports(P,Q):
    N ← number of nonzero PointLine vectors
    k ← log2(N+1)
    if k is not an integer: return []

    representative ← NONE
    generators ← []
    for each ordered k-tuple (v_1,...,v_k) of linearly independent
        nonzero target vectors:
        define the unique linear map f by f(e_i)=v_i
        # Do not prune partial bases; this loop visits every element of GL(k,2).
        if any unary entry fails: continue
        if any ordered distinct nonzero binary entry fails: continue

        if representative = NONE:
            representative ← f
        else:
            append VertexMap(inverse(representative) composed with f,P,P)
                to generators

    if representative = NONE: return []
    return [VertexMap(representative,P,Q),generators]
~~~

**正确性。** 任意可逆线性映射都由有序基像唯一确定；循环枚举的恰好是全部 \(GL(k,2)\) 元素。逐项比较完整 unary/binary 表是同构的必要且充分条件，因为三点线和物理图其余结构已由 PointLine 坐标恢复。故 maps 恰好是全部线性 PointLine 同构。固定一个代表 \(f_0\) 后，\(\{f_0^{-1}f\}\) 恰好是完整源自同构群，而不是其子群。

**费用。** 有序独立 \(k\)-元组数为
\[
|GL(k,2)|=\prod_{j=0}^{k-1}(2^k-2^j)=2^{k^2+O(1)}.
\]
每个候选检查 \(O(N^2)\) 个表项，故
\[
T_{\rm GL}(N)=2^{k^2+O(1)}\operatorname{poly}(N)
=n^{O(\log n)},
\]
因为 \(n=\Theta(N^2)\) 且 \(k=\Theta(\log n)\)。该兜底不需要 Bliss，也不需要 CellChain。它给完整 PointLine 伪代码提供了明确的 n^{O(log n)} 最坏情况上界；本分支的匹配下界见 tight-worst-case-bound.md。

**后端调度说明。** Bliss 仅保留为可选实验后端，不在本分支的理论主流程中调用。若将来加入确定性节点预算，可在预算耗尽时原子回滚并转入线性映射枚举；只有这种带证明的预算调度才能保留上述最坏情况上界。

## 忠实关系图回退：可执行伪代码

该回退不依赖是否识别出真辛换位分量。分量节点和投影槽只作为可选的结构加速；精确性的核心是地址、完整 binary 表和加法记录。

~~~text
FaithfulPointLineTransport(P,Q):
    if |P.points| != |Q.points|: return []
    k ← log2(|P.points|+1)
    if k is not an integer: return NOT_APPLICABLE
    N ← 2^k-1

    # Cheap, necessary tests before allocating O(N^2) record nodes.
    if unary-value histograms differ: return []
    if full ordered-pair binary-value histograms differ: return []
    if ordered-pair binary-value histograms after conditioning on
       each unary color differ: return []

    FX ← BuildFaithfulPointLineGraph(P,k)
    FY ← BuildFaithfulPointLineGraph(Q,k)
    if construction is invalid: return NOT_APPLICABLE

    result ← colored_graph_transport(FX,FY)
    if not result.isomorphic: return []

    f[q] ← result.mapping[("ADDRESS",q)] for q=0,...,N
    require f[0]=0 and f is a permutation of {0,...,N}
    require f[q XOR r]=f[q] XOR f[r] for every q,r
    require P.unary[q]=Q.unary[f[q]] for every q
    require P.binary[q,r]=Q.binary[f[q],f[r]]
        for every ordered pair q,r of distinct nonzero vectors
    if any check fails: raise INTERNAL_CERTIFICATE_ERROR

    representative ← VertexMap(f,P,Q)
    source_generators ← []
    for g in result.automorphism_generators:
        h[q] ← g[("ADDRESS",q)] for q=0,...,N
        verify h is a permutation, additive, and preserves
            every source unary and binary table entry
        if any check fails: raise INTERNAL_CERTIFICATE_ERROR
        append VertexMap(h,P,P) to source_generators

    return [representative,ReduceGenerators(|V(P)|,source_generators)]

BuildFaithfulPointLineGraph(P,k):
    create one ADDRESS node A_q for every q in F_2^k
        node color stores q=0 marker and complete unary value
    for every ordered pair q,r in F_2^k:
        create PAIR node B_qr
        node color stores complete binary value if q,r are
            distinct and nonzero, otherwise a role-specific sentinel
        connect B_qr to A_q by a LEFT-colored edge
        connect B_qr to A_r by a RIGHT-colored edge

        create ADD node D_qr
        connect D_qr to A_q by ADD_LEFT
        connect D_qr to A_r by ADD_RIGHT
        connect D_qr to A_(q XOR r) by ADD_SUM

    if certified orthogonal nondegenerate components are available:
        for each component S_i:
            create a dimension-colored COMPONENT node C_i
            create a vector node V_(i,a) for every a in S_i
                distinguish zero; connect C_i to all V_(i,a)
                connect V_(i,a),V_(i,b) when beta(a,b)=1
            for each address q:
                create slot T_(q,i)
                connect it to A_q, C_i, and V_(i,projection_i(q))

        create residual vector nodes and their beta=1 edges
        connect each A_q to its actual residual projection

    return the colored graph
~~~

**完整性。** 任一 PointLine 同构保持 unary、binary 和加法，故诱导辅助图同构。反过来，辅助图同构限制到 ADDRESS 节点得到双射 $f$；ADD 记录强制 $f(q+r)=f(q)+f(r)$，PAIR 记录强制完整 binary 表保持，ADDRESS 颜色强制 unary 保持。因此 $f$ 是 PointLine 线性同构。对自同构同理，辅助图自同构群与 PointLine 地址自同构群一一对应。

**计费。** 不含分量信息时有 $N+1$ 个地址点、$O(N^2)$ 个二元/加法记录点和 $O(N^2)$ 条边。加入完整分量向量与槽点后仍为 $O(N^2)$ 个节点和边。边颜色通过唯一细分点转成 Bliss 顶点颜色后仍是 $O(N^2)$ 规模。构造和最终验证均为 $O(N^2)$ 表访问，另加多项式的颜色压缩和回填。总时间为
\[
O(N^2\operatorname{polylog}N)+T_{\rm Bliss}(O(N^2),O(N^2)).
\]
由于 $n=\Theta(N^2)$，这等于 $\operatorname{poly}(n)+T_{\rm Bliss}(O(n),O(n))$。这里的 $T_{\rm Bliss}$ 不能替换成理论准多项式 GI 时间；当前实现的最坏界仍为指数级。

## 子空间—陪集完整块签名

前面的自适应搜索只用一个 unary 桶或一个点对标签限制新基向量。这里把约束提升为整个子空间与一个陪集之间的关系块。

设当前已经核验的线性映射为 $f:W\to W'$，$\dim W=\dim W'=a$，且 $d\notin W$。任何线性扩展都必须满足
\[
F(d+q)=y+f(q),\qquad y=F(d),\quad q\in W.
\]
因此 $F$ 在 $U_d=W\cup(d+W)$ 上的全部表值，完全由 $f$ 与 $y$ 决定。

定义有序块签名
\[
\Sigma_P(W,d)=
\left(
  (P.unary[d+q])_{q\in W},  (P.binary[q,d+r])_{q\in W\setminus\{0\},\ r\in W},  (P.binary[d+q,d+r])_{q<r\in W}
\right).
\]
目标侧的签名按 $f$ 诱导的索引顺序定义：
\[
\Sigma_Q(W',y;f)=
\left(
  (Q.unary[y+f(q)])_{q\in W},  (Q.binary[f(q),y+f(r)])_{q\in W\setminus\{0\},\ r\in W},  (Q.binary[y+f(q),y+f(r)])_{q<r\in W}
\right).
\]
实际实现使用联合 2-WL 稳定对角色和稳定有序对色代替原始表值；颜色编号必须在源、目标两侧联合压缩。完整原表仍在终端核验。

**局部完备性。** $Sigma_P(W,d)=\Sigma_Q(W',y;f)$ 当且仅当由 $f$ 与 $d\mapsto y$ 定义的线性双射 $W+\langle d\rangle\to W'+\langle y\rangle$ 保持扩展子空间上的全部 unary 和 binary 表值。证明是直接分块：$W\times W$ 已由当前不变量保证，签名恰好覆盖 $W$ 与 $d+W$ 的交叉块、陪集内部块和陪集上的 unary 值。

**全补集直方图剪枝。** 对当前 $W,f$，计算
\[
\mathcal H_P(W)=\{!{\Sigma_P(W,d):d\notin W\}!},\qquad
\mathcal H_Q(W',f)=\{!{\Sigma_Q(W',y;f):y\notin W'\}!}.
\]
任何完整线性同构都把 $V\setminus W$ 双射到 $V\setminus W'$，并逐项保持块签名。因此两个多重集不相等时，该部分映射不可能延伸，可安全剪枝。若直方图相等，固定下一枚源基向量 $d=L[2^a]$，只枚举满足
\[
\Sigma_Q(W',y;f)=\Sigma_P(W,d)
\]
的目标向量 $y$。这不会遗漏任何完整同构。选定 $y$ 后用 $F(d+q)=y+f(q)$ 扩展整份基，再递归。

伪代码如下：

~~~text
CosetBlockSignatureTransport(P,Q,pending):
    if pending is empty: return NOT_APPLICABLE
    run PairRefine2WL jointly on P and Q
    N ← number of nonzero vectors; k ← log2(N+1)
    a0 ← ceil(log2(4k+1))
    budget ← N^(a0+2)
    maps ← empty set; nodes ← 0; aborted ← false

    for [L,R,a,lists] in pending:
        LA,RA ← first 2^a entries of L,R
        if not TablesAgree(P,Q,LA,RA): continue
        Search(LA,RA,a,L)

    if aborted: return NOT_APPLICABLE
    if maps is empty: return []
    r0 ← first map in maps
    S ← [inverse(r0) ∘ f for f in maps]
    return [r0,ReduceGenerators(|V(X)|,S)]

Search(LA,RA,j,L):
    nodes ← nodes+1
    if nodes > budget: aborted ← true; return
    if j = k:
        append VectorMap(LA,RA,k,[],[]) to maps
        return

    W ← {LA[i] : 0 ≤ i < 2^j}
    Wtarget ← {RA[i] : 0 ≤ i < 2^j}
    compute every source signature ΣP(W,d), d outside W
    compute every target signature ΣQ(Wtarget,y;f), y outside Wtarget
    if the two signature multisets differ: return

    d ← L[2^j]
    candidates ← {y outside Wtarget : ΣQ(Wtarget,y;f)=ΣP(W,d)}
    for y in candidates:
        Lnew,Rnew ← ExtendPairedBasis(LA,RA,d,y)
        Search(Lnew,Rnew,j+1,L)
        if aborted: return
~~~

**复杂度。** 令 $m=|W|=2^a$。每个签名含 $m+(m-1)m+\binom m2=O(m^2)$ 个字段。为所有 $d$ 构造签名、排序分组及比较源目标直方图，每个节点耗时至多 $O(Nm^2\log N)\le O(N^3\log N)$。节点总数被显式预算 $N^{a_0+2}$ 截断，故该快速路径的最坏费用为
\[
O(N^{a_0+5}\log N)=N^{O(\log\log N)}.
\]
若超过预算，丢弃所有局部结果并安全回退旧路径；因此它不改变完整算法原有的正确性或一般最坏上界。

**对子空间—陪集签名分支的限制。** 单独看签名搜索，标准辛图保留一个 $t=k/2$ 维极大各向同性子空间 $U$，在 $U$ 内任意线性子空间同构都能由辛自同构延拓，故签名搜索会枚举 $|GL(t,2)|$ 个部分映射。但当前主流程已在签名前加入 `FullSymplecticTransvectionTransport`：标准坐标下全部辛换位都保持 PointLine 加法，因此该终端会直接输出 $Sp(k,2)$ 生成元，旧的标准辛图例子不再是当前算法的反例。真正剩余的障碍是只在 $U$ 上保持线性、在补空间上随机重标号的拉格朗日共轭族，见[拉格朗日共轭障碍](pointline-lagrangian-conjugate-obstruction.md)。

## 自适应稀疏约束线性基扩展

本分支不再要求存在一个全局连通的稀疏关系图。它在每个当前子空间 $W$ 上，动态寻找一个候选数至多为 $5$ 的必要约束，然后据此扩展一维。 若所有 unary 值和所有不同点对的 binary 值分别全局恒定，则直接返回恒等代表及 $GL(k,2)$ 的初等换位生成元，无需搜索。

设当前已知线性映射 $f:W\to W'$。可以使用两类扩展约束：

1. **一元颜色约束。** 对任意 $d\notin W$，其像必须属于目标侧与 $d$ 具有相同稳定对角色的颜色类。候选数就是该颜色类大小。
2. **二元关系约束。** 对任意 $q\in W\setminus\{0\}$ 和 $r\notin W$，令 $d=q+r$、$\lambda=\chi(q,r)$，其中 $\chi$ 是稳定 2-WL 有序对色。任何合法扩张都必须满足
   \[
   f(d)=f(q)+z,\qquad \chi_Y(f(q),z)=\lambda.
   \]
   因而候选数是源侧在 $q$ 处具有二元标签 $\lambda$ 的邻居数。

算法先运行联合 2-WL，再建立稳定对角色桶和每个点的稳定有序对色邻居桶。在每个节点扫描所有上述约束，选择候选数最小且不超过 $5$ 的一个。若选中一元约束，就枚举目标颜色桶；若选中二元约束，就枚举目标点 $f(q)$ 的对应标签邻居。目标桶大小与源桶大小不同时，该分支不可能有同构，直接剪枝。对每个候选新基向量，检查扩展子空间上的完整 unary 与 binary 表值。

若某个搜索节点不存在候选数至多 $5$ 的必要约束，快速搜索返回 `NOT_APPLICABLE`，整个请求安全回退到原算法；此前已探索的部分结果全部丢弃。若每个到达节点都能找到这样的约束，则每层分支数至多 $5$，搜索穷尽全部线性映射。

**完备性。** 算法选择的约束无论是一元还是二元，都是任何真实点线同构必须满足的条件。对二元约束，若源边标签为 $\lambda$，真实映射必将它送到目标侧同标签邻居，因此真实的 $f(d)$ 必在枚举集合内。对一元约束，真实像必在相同 unary 颜色桶内。归纳于子空间维数，搜索不会遗漏任何映射；终端完整表核验排除所有伪映射。

**复杂度。** 预处理所有 unary 桶和二元行标签桶需要 $O(N^2)$ 时间。每个搜索节点扫描至多 $O(N^2)$ 个候选约束，并做一次 $O(N^2)$ 完整表检查。若固定子空间为零，首个基向量至多有 $N$ 个目标像；之后每层至多 $5$ 个候选，共 $k=\log_2(N+1)$ 层。端点/循环对齐分支至多 $2N$ 个。因此在快速搜索成功或中途安全中止前，节点数至多 $O(N^2 5^k)$，总开销粗略为
\[
O(N^4 5^k)=O(N^{4+\log_2 5}).
\]
这是多项式。成功时收集所有映射，并用首个代表与其余代表的差生成完整源稳定子群。

**与连通稀疏关系图的关系。** 若某个二元标签关系图连通且最大度数至多 $5$，那么对每个非空真子空间 $W$，必有一条跨越 $W$ 与补集的关系边；它给出一个二元候选数至多 $5$ 的约束。因此此前的连通稀疏方法是本算法的一个充分特例。反过来，即使每个标签关系图都不连通，只要每个到达子空间仍存在一个小候选的一元或二元约束，本算法也能成功。例如每个点对具有唯一二元标签时，二元候选数为 $1$，不需要任何全局连通关系图。


### 2-WL 回归例子：六正则循环立方图

取 $k=4$、$N=15$，将非零向量按 $\mathbb F_{16}^{\times}$ 的循环次序排列，在其上构造
\[
H=C_{15}^{3}.
\]
原始邻接关系每个点有 $6$ 个候选，超过基扩展阈值 $5$。但联合 2-WL 在这个例子中把每个点的非对角关系细化成七个颜色类，每类恰有两个点。自适应搜索因此每层最多分支 $2$，而不是枚举 $GL(4,2)$ 的 $20,160$ 个元素。

把目标图通过一个可逆线性变换重标号后，参考程序与独立穷举 $GL(4,2)$ 得到相同的 $15$ 个线性传输；一次搜索共访问 $60$ 个节点，2-WL 在两轮后稳定。可运行 `python3 experiments/pointline_sparse_basis.py` 重现该测试。该例是有限规模的算法回归测试，不是对所有 $C_{2^k-1}^3$ 的渐近定理。

## 历史：强正则图对 2-WL 与稀疏搜索的障碍

上面的 $C_{15}^3$ 说明 2-WL 能把六个邻居细分成小桶。下面的随机共轭辛图曾击穿只有 2-WL、稀疏约束和小指数路径的旧版本；加入子空间—陪集签名后，随机小子空间几乎必然张满隐藏辛空间，因此这一族已不再是当前版本的下界。它仍是检验 2-WL 盲区的有效回归族。当前版本的剩余下界改由后面的拉格朗日共轭构造给出。

令 $k$ 为充分大的偶数，$N=2^k-1$，在 $\mathbb F_2^k$ 上取非退化交错双线性型 $\omega$。在非零向量上定义图
\[
H_0:\quad x\sim y\iff \omega(x,y)=1.
\]
每个顶点度数为 $2^{k-1}$。对任意不同非零向量 $x,y$，线性函数 $\omega(x,\cdot)$ 与 $\omega(y,\cdot)$ 独立。记 $\varepsilon=\omega(x,y)$。排除 $z=x,y$ 后，四种值对 $(\omega(x,z),\omega(z,y))$ 的计数为：当 $\varepsilon=1$ 时依次为
\[
2^{k-2},\quad 2^{k-2}-1,\quad 2^{k-2}-1,\quad 2^{k-2}-1;
\]
当 $\varepsilon=0$ 时依次为
\[
2^{k-2},\quad 2^{k-2},\quad 2^{k-2},\quad 2^{k-2}-3.
\]
端点 $z=x,y$ 在 2-WL 中分别贡献固定的对角/非对角颜色项。故这些计数只依赖于原始边位 $\varepsilon$，不会在边类或非边类内部继续细分。也可直接由 $\operatorname{Sp}(k,2)$ 在两种有序点对轨道上的传递性得到这一结论。因此 2-WL 稳定后，非对角点对仍只有“边”和“非边”两种颜色；每个点对应的桶大小分别为
\[
2^{k-1},\qquad 2^{k-1}-2.
\]
当 $k\ge4$ 时两者都大于 $5$，对角颜色桶也有 $N>5$ 个点。故自适应稀疏约束基扩展在第一维后没有可用的小约束，安全回退。

此外，
\[
\operatorname{Aut}(H_0)=\operatorname{Sp}(k,2).
\]
事实上，图自同构保持所有 $\omega(x,y)$；把它延拓为 $f(0)=0$，利用 $\omega$ 非退化可由
\[
\omega(f(x+y),f(z))=\omega(f(x)+f(y),f(z))
\]
推出 $f(x+y)=f(x)+f(y)$，所以 $f$ 是保 $\omega$ 的线性变换。

现在取一个顶点置换 $\pi\in S_N$，令 $H=\pi(H_0)$。可以选择 $\pi$ 使
\[
\operatorname{Aut}(H)\cap GL(k,2)=\{1\}.
\]
这里有一个简洁的概率论证。任何非恒等线性变换在非零向量上至少移动 $2^{k-1}\ge N/2$ 个点。若一个置换移动 $M$ 个点，其循环型中央化子满足
\[
|C_{S_N}(g)|=(N-M)!\prod_{j\ge2}j^{a_j}a_j!
\le (N-M)!N^{M/2}.
\]
所以其 $S_N$ 共轭类大小至少为 $\exp(\Omega(N\log N))$。对均匀随机 $\pi$，用并集界得到
\[
\mathbb E\left[|\pi\operatorname{Sp}(k,2)\pi^{-1}
\cap GL(k,2)|-1\right]
\le |\operatorname{Sp}(k,2)|\,|GL(k,2)|
\exp(-\Omega(N\log N))<1
\]
对充分大的 $k$ 成立，因为两个群的阶都至多 $2^{k^2}$。因此存在所需的 $\pi$。对 $k=4$，回归脚本还给出了一个显式置换，并穷举 $GL(4,2)$ 验证线性自同构只有恒等元。

把 $H$ 放到 PointLine 构造的私有配点上：保留标准的二元向量点与三点线 $\{x,y,x+y\}$，每个点连一个私有配点，私有配点之间按 $H$ 连边。所得无色简单图的顶点数为
\[
n_k=1+\frac{N(N-1)}6+2N=\Theta(N^2)=\Theta(4^k).
\]
根、线、点、私有配点的度数分别为
\[
\frac{N(N-1)}6,\quad 4,\quad 2^{k-1},\quad 2^{k-1}+1,
\]
彼此不同。因此稳定颜色细化恰好得到这四类；PointLine 坐标识别成功，所有非零向量的 unary 值相同，线颜色恒定，私有二元关系正是 $H$。私有关系不是单边或单环。

于是当前快速路径的情况是：

- 2-WL 后的对角桶大小为 $N$，非对角桶大小为 $2^{k-1}$ 和 $2^{k-1}-2$，均大于 $5$；
- 小指数关系图路径因 $\deg(H)=2^{k-1}>5$ 而不适用；
- 每个商列候选列表都有 $N$ 个元素，故 $C=N^k$；
- 最大与次大稳定颜色类大小为 $b=N(N-1)/6$、$b_2=N$，所以 $J=b!b_2!$，且 $C\le J^2$，不会进入 CellChain。

因此程序会执行 `EnumerateColumns` 的全部有序基，数量为
\[
|GL(k,2)|=\prod_{i=0}^{k-1}(2^k-2^i)=\Theta(2^{k^2}).
\]
由于 $\operatorname{Aut}(H)\cap GL(k,2)=\{1\}$，只有恒等商作用通过完整表核验；但当前伪代码没有提前终止，必须遍历所有候选。代入 $n_k=\Theta(4^k)$，得到
\[
\boxed{T(n_k)\ge n_k^{\Omega(\log n_k)}}.
\]

这段只证明旧版快速路径会回退；它不再单独证明当前版本的最坏下界。当前版本仍有下界，但需要同时击穿真换位终端与子空间签名，见[拉格朗日共轭障碍](pointline-lagrangian-conjugate-obstruction.md)。

## 当前版本仍存的拉格朗日共轭障碍

加入真辛换位终端后，标准辛图已可多项式识别并生成完整辛群；但若隐藏坐标仅在一个极大各向同性子空间上与 PointLine 坐标线性一致、在其补空间上作随机置换，则全部辛换位不再与 PointLine 加法兼容，而子空间—陪集签名仍会保留 $|GL(k/2,2)|$ 个部分映射。完整概率论证、预算比较及 $k=4$ 显式回归置换见[拉格朗日共轭障碍](pointline-lagrangian-conjugate-obstruction.md)。

## 固定子空间与小指数线性子群快速分支

当没有预先固定的向量（$a=0$）、只有一个待处理分支、且所有不同非零向量对的线颜色相同时，完整二元表可由一个带顶点颜色的简单图表示。顶点是非零坐标掩码 $q$；顶点颜色为 $P.unary[L[q]]$；边位为 $P.binary[L[q],L[r]].edge$。目标侧同样构造 $H_Y$。统一线颜色是该表示精确保留完整二元表的必要条件。

令 $G=\operatorname{Aut}(H_X)$，并令
\[
K=G\cap GL(k,2),
\]
其中 $GL(k,2)$ 通过其在非零向量上的自然作用嵌入 $S_{2^k-1}$。对任意 $g\in G$，可以在 $O(k2^k)$ 时间内检查其是否线性：把 $g$ 延拓为 $f(0)=0$，检查
\[
f(q+e_j)=f(q)+f(e_j)
\]
对全部 $q$ 和标准基向量 $e_j$ 成立。这是线性的充要条件。

先用 HJ 的 `BallGraph` 比较 $H_X,H_Y$。当两者不构时，原点线请求也不构。若同构，设 $s$ 是返回的一个关系图同构，则所有关系图同构恰为 $sG$。我们不直接枚举 $G$，而是通过上述线性成员测试计算 $K$ 的右陪集横截。
我们先计算 $G$ 在非零向量上的公共固定点集 $F$。对任意 $q\in F$，所有关系图同构 $sG$ 都把 $q$ 送到同一个目标点 $s(q)$，所以这些对应是任何线性同构必须满足的强制条件。把所有 $(q,s(q))$ 加入 `PairedBases`，得到固定子空间 $U=\langle F\rangle$ 及其维数 $a_0$。若 $a_0>0$，直接在商空间维数 $k-a_0$ 上执行原有列候选和剪切方程；这一步仍然精确，因为每个真实同构都必须满足这些固定点对应。若 $a_0=k$，商列为空，只需做多项式规模的表核验和回填。

只有当 $F$ 为空（因而没有可预先固定的非零子空间）时，才使用下面的小指数子群步骤。这样即使 $[G:K]$ 很大，只要 $G$ 的公共固定点张成较大子空间，也能先把线性搜索维数降下来。

`RightCosetsByLinearSubgroup` 枚举右陪集 $tK$。从 $T=\{1\}$ 开始，对每个代表 $t$ 和生成元 $s$ 处理 $x=st$。若存在 $u\in T$ 使
\[
u^{-1}x\in K,
\]
则 $x$ 与 $u$ 属于同一个右陪集 $uK$，并记录 Schreier 元 $u^{-1}x\in K$；否则把 $x$ 加入横截。若横截大小超过 $N^4$（$N=2^k-1$），快速路径放弃并回退原算法。遍历完成后，Schreier 引理保证记录的元素生成整个 $K$。

因为全部关系图同构为 $sG$，而 $K=G\cap GL(k,2)$，满足线性条件的同构若存在，其源群元素集合恰为某个右陪集 $tK$：若 $s t k$ 线性且 $k\in K$，则 $s t=(s t k)k^{-1}$ 也线性，反向显然。因此只需检查每个横截代表 $t$ 的 $s t$ 是否线性。找到后，$D$ 由 $f_0(e_j)$ 的列唯一确定，$K$ 的生成元逐一提升为原点线图的自同构生成元。最后仍调用 `ShearEquations` 核验完整二元表并回填。

此快速路径覆盖：
- 公共固定点张成非零子空间的关系图（先固定该子空间，再搜索较低维商）；
- 刚性关系图（此时 $K=1$）；
- 非刚性但 $[\operatorname{Aut}(H_X):\operatorname{Aut}(H_X)\cap GL(k,2)]\le N^4$ 的关系图；
- 即使 $\operatorname{Aut}(H_X)$ 本身很大，只要线性子群的指数小于该阈值，也无需枚举整个自同构群。

若公共固定点为空且指数过大，或存在多个待处理分支、初始 $a\ne0$、线颜色不统一或关系图度数超过 $5$，则返回 `NOT_APPLICABLE` 并执行原有列枚举。故这是一个保持完备性的充分条件优化，而不是对一般置换群交问题的多项式算法声称。



## 非刚性关系图的显式覆盖族

该快速路径不只覆盖刚性图。取 $N=2^k-1\ge7$，把非零向量标记为有限域 $\mathbb F_{2^k}^{\times}$ 的元素 $\alpha^i$，其中 $\alpha$ 是乘法群的生成元。定义关系图
\[
H=C_N^2,\qquad
\alpha^i\sim\alpha^j
\iff j-i\equiv\pm1,\pm2\pmod N.
\]
它是连通 4-正则图。距离一的边有两个共同邻居，距离二的边有一个共同邻居，因此图内可以仅凭共同邻居数恢复原循环 $C_N$。所以
\[
\operatorname{Aut}(H)=D_{2N}.
\]
乘法映射 $x\mapsto\alpha x$ 是 $\mathbb F_2$-线性的，并生成一个阶为 $N$ 的循环子群 $C_N\le K=\operatorname{Aut}(H)\cap GL(k,2)$。因此
\[
[\operatorname{Aut}(H):K]\le2.
\]
关系图非刚性，且不是单个环；但小指数快速路径只需处理至多两个右陪集。

把这个 $H$ 放在 PointLine 构造的私有配点上，并令所有原顶点颜色相同。则稳定颜色细化区分根、线、点和私有配点，PointLine 坐标识别成功；私有二元表的边图正是 $C_N^2$，所有线颜色相同，且最大度数为 $4$。由于它不是单边也不是单一生成环，原来的列搜索会进入 $GL(k,2)$ 枚举；新的连通稀疏关系分支直接沿 $C_N^2$ 的连通边扩展线性基，每层至多四个候选；它不枚举 $GL(k,2)$，也不需要先计算整个二面体群。

这给出了一个具体的非刚性、非平凡自同构群输入族，说明连通稀疏关系扩展不依赖关系图刚性。对 $k=4$ 的有限域循环平方关系图，独立枚举 $GL(4,2)$ 与该扩展搜索均得到 15 个线性传输，结果一致；这只是小规模交叉测试，不替代上面的归纳证明。

## 在物理块上联立方程

把 $i$ 解释为低 $a$ 位 $u$ 和高 $t$ 位 $q$。固定商 $D$ 后，矩阵 $B$ 的 $a t$ 个未知位按列排序。对于相同的 $q$，源单点块表 $U_q[u]$ 取 `P.unary[L[u+2^a q]]`。二点块 $V_{q,r}[u,v]$ 取 `P.binary[L[u+2^a q], L[v+2^a r]]`。目标用 $R$ 和 $Dq,Dr$ 建对应块。两侧任一物理值包含前节列出的全部字段。

~~~text
ShearEquations(P,Q,L,R,a,D):
    equations ← []
    t ← number of columns of D
    for all unary blocks at q and all binary blocks at (q,r):
        let J = [q] or [q,r], with j = |J|
        enumerate all masks z of a*j bits as candidate shifts
        keep a mask if for every tuple of inner coordinates, the source value
            equals the target value at that tuple XOR z
        if none are kept: return inconsistent
        z0 ← first kept mask
        _, normals ← SolveBinary([[z XOR z0, 0] for each kept z], a*j)
        for each normal w in normals:
            coefficient ← a*t zeros
            for each nonzero bit l of w:
                i ← l mod a
                s ← J[l div a]
                for each one bit p of s:
                    flip coefficient[i+a*p]
            append equation with this coefficient and right-hand side w dot z0 mod 2
    return equations

SolveBinary(rows,N):
    each row is an N-bit coefficient followed by its right-hand side
    p ← 0
    for col from 0 through N-1:
        find the first row with index ≥ p and coefficient col = 1
        if absent: continue
        swap that row into index p
        XOR row p into every other row whose coefficient col equals 1
        record pivot(col,p) and advance p
    if a zero coefficient has right-hand side 1: return inconsistent
    solution ← N zeros
    assign each pivot coordinate its recorded row's right-hand side
    for each nonpivot coordinate j:
        make a homogeneous vector that is 1 at j and 0 at every other nonpivot
        assign each pivot coordinate the coefficient of column j in its pivot row
        append that vector to kernel
    return [solution,kernel]
~~~

在固定商作用下，同一块的可行平移组成一个仿射陪集。任意两个可行平移之差保持源块，而一个可行平移加上任何源平移稳定子仍可行。与差空间正交的全部 $w$ 因而刻画它，代入每个真实的 $Bq$ 便得到共用方程组。异或齐次基可展开全部 $B$，同一商的代表差为关于剪切的加法子群。合并遍历的所有商与端点分支得到完整源群。

一个商列来自原点的一份单点桶。若最大稳定色类为 $b$，该桶最多 $b$ 点，每列也最多 $2^t$ 个不同掩码。每个分支的非线性枚举总数至多 $\min(b,2^t)^t\le 2^{t^2}$，每份商的块扫描和消元均为原输入的多项式。列数乘积的合计大过 $J^2$ 时，色对链的每个像群阶都至多 $J$，可以直接用原表的精确枚举界。全张成私有圈使 $t=0$。普通单边装饰上，固定两个端点的基础组保全部源表，故直接给出这两份分支的完整生成元。 [位时间分析](complexity.md)
