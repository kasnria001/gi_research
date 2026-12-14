# 第七阶段：代数几何与交换代数路线

## 摘要

本阶段尝试把一般图同构编码为有限点集、轨道理想、排列矩阵理想和有限域代数对象。得到两个严格结果。

1. 完整轨道理想是完备不变量，并能恢复完整同构陪集，但直接构造需要遍历 `n!` 个排列。
2. 截断轨道理想可以在

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
\]

位时间内计算。它等价于有限大小子图的嵌入计数，声音但不完备。CFI 对可以使其碰撞。

因此 Gröbner 基、Hilbert 函数和轨道闭包没有绕开高支持轨道恢复问题。报告严格区分完整基准算法和目标级别的截断证书。

## 1. 图的轨道点集

令 `N=binom(n,2)`，把图的邻接上三角编码为

\[
v_G\in\{0,1\}^{N}.
\]

顶点置换群 `S_n` 在二元子集上作用，记为 `rho(pi)`。定义有限轨道点集

\[
\mathcal O_G=\{\rho(\pi)v_G:\pi\in S_n\}.
\]

两个图同构当且仅当其轨道点集相同。对每个点 `u` 令

\[
\mathfrak m_u=\langle x_1-u_1,\ldots,x_N-u_N\rangle
\subseteq \mathbb Q[x_1,\ldots,x_N],
\]

定义轨道理想

\[
I_G=\bigcap_{u\in\mathcal O_G}\mathfrak m_u.
\]

这是一个有限约化点集的根理想。由有限点集的零点定理，

\[
I_G=I_H\Longleftrightarrow\mathcal O_G=\mathcal O_H
\Longleftrightarrow G\cong H.
\]

完整理想还包含全部稳定子信息。给定一个点 `rho(pi)v_G=v_H`，其余轨道点给出 `Aut(G)` 的轨道。用 Schreier 扫描可返回完整自同构群生成元。

## 2. 完整代数几何基准算法

下面的程序显式构造轨道点集，再用点理想表示它。它不是目标复杂度算法，而是完备性基准。

```text
ExactOrbitIdealGI(G, H):
    if |V(G)| != |V(H)|:
        return EMPTY
    n <- |V(G)|
    A <- UpperTriangleVector(G)
    B <- UpperTriangleVector(H)
    OG <- empty set of N-bit vectors
    OH <- empty set of N-bit vectors
    witnessG <- empty map from vector to permutation
    witnessH <- empty map from vector to permutation

    for pi in Sym(n):
        u <- PermuteEdgeVector(A, pi)
        insert u into OG
        if u is new: witnessG[u] <- pi
        v <- PermuteEdgeVector(B, pi)
        insert v into OH
        if v is new: witnessH[v] <- pi

    if OG != OH:
        return EMPTY

    choose pi0 <- witnessH[A] composed with inverse(witnessG[A])
    K <- SchreierGeneratorsOfStabilizer(OG, A, witnessG)
    return [pi0, K]
```

### 正确性

若程序返回非空，`A` 和 `B` 属于同一个 `S_n` 轨道，因此 `pi0` 保持所有边位，是真实图同构。对任意稳定子元素，轨道扫描中的见证排列保持 `A`，所以生成元属于 `Aut(G)`。Schreier 生成元定理保证返回整个稳定子。

若图同构，两个轨道点集相同，程序一定找到相同轨道。故该程序是完备的。

### 复杂度

`Sym(n)` 有 `n!` 个元素，每次置换和向量比较至少需要 `N=Theta(n^2)` 位操作。时间上界为

\[
n!\,n^{O(1)}=\exp(\Theta(n\log n)),
\]

空间可以用哈希表保存至多 `n!` 个轨道点。这个基准远超目标。

## 3. 排列矩阵理想

另一个完整编码使用 `n^2` 个变量 `p_{ij}`。定义理想

\[
J_{A,B}=\langle
 P\mathbf 1-\mathbf1,
 P^T\mathbf1-\mathbf1,
 p_{ij}^2-p_{ij},
 PA-BP
\rangle.
\]

其中 `P=(p_{ij})`。其 `0/1` 点恰好是把 `A` 映到 `B` 的排列矩阵，因此

\[
J_{A,B}=\langle1\rangle
\Longleftrightarrow G\not\cong H.
\]

`GröbnerSolve(J_{A,B})` 可给出完整解集和自同构群，但一般 Gröbner 基的次数、单项式数量和系数位长没有目标级别上界。若使用 FGLM 或消元，需要先构造维数等于解点数的商代数。图的自同构群可以为 `S_n`，解集和商代数维数达到 `n!`。因此“把 GI 写成 Gröbner 基”没有压缩排列轨道。

```text
PermutationIdealGI(A, B):
    J <- BuildPermutationIdeal(A, B)
    GB <- ExactGroebnerBasis(J)
    if GB proves 1 in J:
        return EMPTY
    Sol <- ZeroDimensionalSolutions(GB)
    return ConvertSolutionsToCoset(Sol)
```

该程序的正确性来自排列矩阵理想的点集描述，复杂度只能写成输入多项式系统的精确 Gröbner 复杂度，不能写成 `exp(o((log n)^2))`。把 `ExactGroebnerBasis` 当作多项式黑盒会隐藏原始 GI。

## 4. 截断轨道理想的目标级候选

令 `D` 为

\[
D=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

对每个简单图 `F`，定义 `inj(F,G)` 为从 `F` 到 `G` 的诱导或非诱导嵌入数。考虑所有至多 `2D` 个顶点的测试图。

```text
TruncatedOrbitCertificate(G, D):
    C <- empty map
    for k in 0,...,2D:
        for each unlabeled simple graph F on k vertices:
            C[F] <- InjectiveEmbeddingCount(F, G)
    return CanonicalSort(C)

TruncatedOrbitGI(G, H):
    if |V(G)| != |V(H)|:
        return EMPTY
    D <- ceil(log(n+2)/(log log(n+3))^2)
    CG <- TruncatedOrbitCertificate(G,D)
    CH <- TruncatedOrbitCertificate(H,D)
    if CG != CH:
        return EMPTY
    return UNRESOLVED
```

### 为什么它属于代数几何截断

轨道理想的商代数是有限点集函数代数。次数不超过 `D` 的轨道平均单项式由

\[
\sum_{\pi\in S_n}\prod_{e\in E(F)}(\rho(\pi)v_G)_e
\]

给出。该和等于一个小模式 `F` 在 `G` 中的嵌入数乘以未用顶点的排列因子。因而截断轨道理想的低次矩可以由上述 `InjectiveEmbeddingCount` 完整计算。交换代数的多项式、外代数的低阶主子式和有限阶 Reynolds 算子都落在同一类低支持模式中。

### 正确性与复杂度

若 `G` 与 `H` 同构，任意测试图的嵌入数相同，因此算法不会拒绝同构输入。它在证书不同的非同构输入上正确拒绝。

至多 `2D` 个顶点的无标号测试图数量为

\[
\sum_{k\le2D}2^{\binom{k}{2}}=\exp(O(D^2)).
\]

对一个 `k` 顶点测试图，用 `n^k` 个有序映射直接计算嵌入数。总时间为

\[
\exp(O(D\log n+D^2))
=\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

这个上界是确定性的位复杂度上界，且没有调用 Gröbner、群枚举或随机 PIT。

## 5. 完备性失败

截断证书的每一项都只涉及至多 `2D` 个顶点。`C^k` 计数逻辑可以表达这些有限模式的嵌入数。CFI 构造给出任意固定 `k` 的非同构图对，它们具有相同的 `C^k` 类型。选择规模足够大的 CFI 基图，使 `2D` 小于其所需变量宽度，则

\[
\operatorname{TruncatedOrbitCertificate}(G,D)
=
\operatorname{TruncatedOrbitCertificate}(H,D)
\]

但 `G\not\cong H`。这个结论只针对该有界支持截断证书，不声称所有秩逻辑或所有未来全局证书都失败。

强正则图提供独立压力测试。Shrikhande 图和 `4\times4` 车图共享参数 `(16,6,2,2)`，因此谱、低阶迹和许多低次邻接代数不变量相同。它们需要更高阶的全局关系才能区分。

## 6. 交换代数的统一障碍

令 `R_n` 为图边变量上的多项式环。`S_n` 作用下的不变量环 `R_n^{S_n}` 可以通过 Reynolds 算子和轨道和构造。完整不变量族分离轨道，但完整轨道和可能有 `n!` 个项。若只保留次数至多 `D` 的不变量，得到的正是有限支持模式计数，CFI 会产生碰撞。

Hilbert 函数只记录各次齐次部分的维数和商代数的粗粒度信息。不同轨道点集可以具有相同的低次 Hilbert 函数。取 Gröbner 基的单项式序会破坏置换等变性，必须对所有置换运输后再规范化，这又回到轨道枚举。

任何试图使用唯一分解、主理想或范数的路线都面临同一分叉。

- 保留完整因子，得到完备证书但要处理 `n!` 个轨道因子。
- 截断因子，得到目标级预算但缺少完备性。

## 7. 条件性定理

若存在一个确定性程序 `CompactEquivariantGroebner`，对任意 `n` 点图在

\[
\exp(o((\log n)^2))
\]

位时间内输出一个等变、无碰撞的轨道理想表示，并返回对应稳定子完整生成元，则
`CompactEquivariantGroebner` 加上原始边位核验即可决定一般 GI。这个条件性定理的缺失部分正是高支持轨道压缩。当前没有证明该程序存在。

## 结论

代数几何路线给出一个完备但 `n!` 复杂度的精确基准，以及一个目标级别、声音但被 CFI 击穿的截断证书。排列矩阵理想和 Gröbner 基没有隐藏多项式算法，交换代数中的等变规范化仍需要高支持轨道恢复定理。该路线目前不能作为一般图同构的目标算法。
