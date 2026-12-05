# 图同构的串行规约算法

`Graph(X, Y, colors, pins)` 返回空集 `[]`，或 `[r,S]`。`r` 从源图映到目标图，`S` 生成保持源图、颜色及钉点的完整自同构群。非空答案表示左陪集 $r\langle S\rangle$。物理图规约、色对表传输和坐标运输来自本仓库与配套研究。在它们产生的剩余字符串请求中使用继承分解子过程。 [研究交接](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/combined-gi-pseudocode.md) · [继承分解](inherited-decomposition.md)

## 数据和返回规则

顶点、位置、向量的位及列表下标均从零开始。置换用像的列表表示，`(f ∘ g)[i] = f[g[i]]`，逆置换由 `inverse(f)[f[i]] ← i` 得到。 $g$ 在串上作用后位置 $g[i]$ 的值为原串位置 $i$ 的值。两侧图、特征或关系表使用共同整数名。给字段加新角色时，用包含旧颜色的元组，再按两侧字段值的共同排序编短号。诱导子图按原编号的升序编本地号，保存原号表。

`Graph` 的空答案表示排除了所有完整映射。识别子过程的 `FAIL` 表示本端未通过该结构的检验。若检验只在一端通过，等变性给出整对的精确拒绝。双端都未通过时执行下一步。已经证明的递归规约空答直接传回。每次调用都顺序执行并保留已完成的返回值。

~~~text
Graph(X, Y, colors = two constant color lists, pins = []):
    let cX,cY be the supplied colors
    if the two orders differ: return []
    if a pin is out of range or pins do not form a partial bijection: return []
    if any pinned pair has different old colors: return []
    cX,cY ← jointly named colors [old_color, pin_tag]
        use tag 0 away from the pinned vertices
        give the pins distinct positive tags in their input order
        use the same tag at both ends of a pin
    cache the upper triangle of each matrix with symmetric copies and zero diagonal
    a ← Compare(X,cX,Y,cY) with these names
    if a is empty: return []
    assert that a[0] is bijective and preserves the augmented colors
        and all bits X[u,v] = Y[a[0][u],a[0][v]] for u < v
    assert every g in a[1] preserves X and its augmented colors by the same test
    return a

Compare(X,cX,Y,cY):
    if the orders differ: return []
    c ← Refine(X,cX,Y,cY)
    if c is empty: return []
    replace cX,cY by the two refined color lists
    if X and Y have no edges: return SameColorCoset(cX,cY)

    DX,DY ← the connected components of X and Y
    if either list has more than one component:
        return MatchComponents(X,cX,DX,Y,cY,DY,Compare)

    C,D ← Clouds(X), Clouds(Y)
    if exactly one succeeds: return []
    if both succeed:
        if their total parities differ: return []
        if exactly one has a constant color on every cloud: return []
        if both have a constant color on every cloud:
            return SolveClouds(C,cX,D,cY)

    P,Q ← PointLineCoordinates(X,cX), PointLineCoordinates(Y,cY)
    if exactly one succeeds: return []
    if both succeed: return SolvePointLine(P,Q,X,cX,Y,cY)

    T,U ← TriangleFibers(X), TriangleFibers(Y)
    if exactly one succeeds: return []
    if both succeed:
        Z_X,Z_Y ← SymbolGraph(T,cX), SymbolGraph(U,cY)
        if their orders differ: return []
        if their common order is strictly smaller than the original order:
            cZ ← Refine(Z_X,Z_X.colors,Z_Y,Z_Y.colors)
            if cZ is empty: return []
            return LiftSymbols(Residual(Z_X,cZ.source,Z_Y,cZ.target),T,U)

    A,B ← DominantTables(X,cX), DominantTables(Y,cY)
    if the records A.header and B.header differ: return []
    if A.graph has fewer vertices than X:
        return LiftTables(Compare(A.graph,A.colors,B.graph,B.colors),A,B)

    P,Q ← Twins(X,cX), Twins(Y,cY)
    if their quotient orders differ: return []
    if the quotient order is strictly smaller:
        return LiftTwins(Compare(P.graph,P.colors,Q.graph,Q.colors),P,Q)

    a ← SpectralSupport(X,cX,Y,cY)
    if a is not FAIL: return a

    U,V ← FlipRectangles(X,cX,Y,cY)
    DU,DV ← the connected components of U and V
    if either list has more than one component:
        return MatchComponents(U,cX,DU,V,cY,DV,Compare)
    return Residual(U,cX,V,cY)
~~~

`Refine`、`SameColorCoset`、分量比较、删点和压缩的参数及提升在下页逐项定义。点线坐标和方程有自己的子过程说明。图递归只在实点阶严格下降时进入下一层。符号图直接进入 `Residual`，用同一套字符串和球扩张。 [物理规约](reductions.md) · [点线方程](point-line.md)

## 剩余约束的处理

取共同稳定颜色类按颜色名排序，令 $b,b_2$ 为最大及次大类的大小，缺少次大类时 $b_2=0$。令 $d$ 为两图的最大度数， $z=\min(d,b)$。相同色类的初始对齐 $r$ 按编号配对。候选源群从各色类相邻交换生成的直积开始。串迁移按色对矩形消费实际邻接位，每步把已满足条件的整个群保留给下个矩形。 [原有字符串组合与群原像](https://github.com/kasnria001/gi_algorithm/blob/28951564b60baf7cd959b5adaa677084bdbaae3d/docs/combined-gi-pseudocode.md#3-给定群的内部融合)

~~~text
Residual(X,cX,Y,cY):
    n ← the common order
    if there are no vertices: return [[], []]
    if both graphs have no edges: return SameColorCoset(cX,cY)
    d ← maximum row sum across X and Y
    b,b2 ← largest and second largest common color-class sizes
    z ← min(d,b)
    limit ← (n+2) raised to floor_log2(z+2)
    Q ← b! * b2!, stopping arithmetic at limit+1
    if b ≤ d or Q ≤ limit: return CellChain(X,cX,Y,cY,b,limit)
    return BallGraph(X,cX,Y,cY)

CellChain(X,cX,Y,cY,b,limit):
    [r,S] ← SameColorCoset(cX,cY)
    for i ≤ j in the common color-class list, in lexicographic order:
        Ω ← the pairs (u,v) with u in class i and v in class j
                retain only u < v when i = j
        if Ω is empty: continue
        order Ω lexicographically
        for (u,v) in Ω:
            x[u,v] ← X[u,v]
            y[u,v] ← Y[r[u],r[v]]
        for h in S:
            π(h)[u,v] ← index in Ω of (h[u],h[v])
                          with its two entries sorted if i = j
        G ← [|Ω|, [identity(|Ω|)] followed by these images in generator order]
        if every generator of G fixes x:
            if x differs from y: return []
            continue
        M ← |class i|! if i = j, otherwise |class i|! * |class j|!
        if M ≤ limit or Order[60](G) ≤ limit:
            a ← CellOrbit(n,paired generators [h,π(h)],x,y)
        else:
            a ← DegreeString(|Ω|,G[1],x,y,b)
            if a is not empty: a ← LiftImage(S,π,a)
        if a is empty: return []
        [t,S'] ← a
        r ← r ∘ t
        S ← S'
    return [r,S]

CellOrbit(n,pairs,x,y):
    record x with representative identity(n) in an initially one-element queue
    K ← []
    while there is an unprocessed recorded string s:
        for [h,g] in pairs and their paired inverses, in fixed order:
            t ← the string obtained by writing s[i] at g[i]
            if t has no record: record it with representative h ∘ rep[s]
            insert inverse(rep[t]) ∘ h ∘ rep[s] into K
        mark s as processed
    if y was never recorded: return []
    return [rep[y],ReduceGenerators(n,K)]

LiftImage(S,π,[p,K]):
    n ← physical permutation length
    m ← image permutation length
    scan the pairs [π(h),h] for h in S
    retain a pair only if its image is outside the group of retained images
        test membership with Membership[52]
    G ← [m, [identity(m)] followed by retained images]
    t ← identity(n)
    if p is not identity(m):
        instructions ← Word[52]([G,p])[1]
        interpret instructions on the corresponding retained physical permutations
            for a generator use its paired lift, for an inverse invert the
            referenced previous value, for a product compose the two previous values
        t ← the final value
    J ← [n+m, [identity(n+m)] followed by h ⊕ π(h) for h in S]
    H ← Preimage[0]([n,J,K])
    return [t, ReduceGenerators(n,H)]

ReduceGenerators(n,S):
    K ← []
    for g in S in order:
        if Membership[52]([[n,[identity(n)] followed by K],g]) = 0:
            append g to K
    return K
~~~

`Order[60]`、`Membership[52]`、`Word[52]` 和 `Preimage[0]` 读取 `[作用域大小,[id,生成元…]]`。`DegreeString` 返回的 `K` 已用此格式编码。拼接生成元 $h\oplus\pi(h)$ 在首 $n$ 个位置写 $h$ 的像，在位置 $n+i$ 写 $n+\pi(h)[i]$。组装完一批同一域的生成元后，依输入顺序用成员测试只保留增大生成群的元素。每加入一枚群阶至少翻倍，因而非恒等生成元最多 $\lfloor\log_2(n!)\rfloor$。成批合并若干完整分支时，取首个代表 $r_0$，把各分支子群生成元及 $r_0^{-1}r_i$ 输入同一保留过程。所有分支的并覆盖原请求时，这正是原请求的完整陪集。 [底层参数和指令](procedures.md)

色对的初始像群阶至多 $b!b_2!$。小像的队列按字符串去重，每条边保留实际物理生成元 $h$。任一起点到自身的生成元字沿队列边分解成 $\operatorname{rep}(t)^{-1}h\operatorname{rep}(s)$ 的乘积，包含投影核的作用。大像使用生成元字和完整逆像回填。两类返回均保留整个物理群，供后续矩形使用。球归约用统一颜色的路径附属把颜色及钉点变成无色图输入，随后把结果限制回物理点。 [球扩张和字符串递归](inherited-decomposition.md) · [证明及统一复杂度](complexity.md)
