# 第四阶段高秩张量与表示论路线

## 目标

本报告尝试绕过低支撑张量和有限维 WL 的 CFI 障碍。输入是两个 `n` 点简单图，要求返回完整同构陪集，复杂度目标为

\[
\exp(o((\log n)^2)).
\]

结论是可以构造声音且达到该预算的低支撑高阶闭包，也可以构造一个理论上完备的主子式轨道不变量，但两者之间缺少一个新的紧凑完整性定理。

## 1. 可实现的次平方对数张量闭包

取

\[
D=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

令 `T_D(G)` 包含每个有序 `D`-元组的原子邻接类型、坐标投影与替换的颜色多重集、由当前颜色定义的矩阵有限域秩、整数行列式符号化系数，以及总自由指标数不超过 `D` 的张量收缩。矩阵行列数限制为 `n^{O(D)}`，所有模板用显式 DAG 共享公共子表达式。

```text
HighRankClosure(G):
    n <- |V(G)|
    D <- ceil(log(n+2) / (log log(n+3))^2)
    A <- all ordered D-tuples of V(G)
    color[a] <- atomic adjacency type of a

    repeat until stable or n^D rounds:
        R <- relation tables defined by color
        for a in A:
            desc <- []
            for every coordinate projection and replacement:
                append the sorted replacement-color multiset to desc
            for every admissible tensor template Q with at most D free indices:
                M <- BuildMatrix(Q, R, a)
                append (Q, rank_Fp(M)) for every p <= n^c
                append (Q, det(M)) when M is square
            for every admissible contraction C with at most D free indices:
                append (C, Contract(C, R, a)) to desc
            new_color[a] <- CanonicalCode(color[a], desc)
        color <- new_color

    return SortedProjectionAndColorCode(color, R)

HighRankGI(G,H):
    if |V(G)| != |V(H)|: return EMPTY
    return Equal(HighRankClosure(G), HighRankClosure(H))
```

模板族必须显式枚举。未计数的“所有张量收缩”不能用于复杂度证明。

### 声音性

若 `φ:G→H` 是图同构，它逐坐标作用在 `D`-元组上并保持原子类型。替换多重集在 `φ` 下重标号，所有关系定义域也同时重标号。每个对应矩阵满足

\[
M_H=P_{row}M_GP_{col}^{-1},
\]

因此有限域秩和行列式符号化系数保持。对收缩表达式按模板结构归纳可得 `T_D(G)=T_D(H)`。所以该程序不会把同构图拒绝，它在非同构图上可能碰撞。

### 复杂度

有序 `D`-元组数量为

\[
M=n^D=\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

若模板和收缩表达式的 DAG 数量为 `n^{O(D)}`，每轮矩阵和排序成本也是 `n^{O(D)}`。稳定轮数至多 `M`，总位复杂度仍为

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)=\exp(o((\log n)^2)).
\]

## 2. CFI 对低支撑闭包的障碍

设 `G_0,G_1` 是同一 CFI 基图上的两个不同扭转。对每个固定 `k`，存在规模足够大的非同构对，它们具有相同的 `C^k` 类型。原子类型、多重集替换和支持至多 `D` 的有限张量模板都可展开到变量宽度为 `O(D)` 的计数逻辑公式。于是当基图规模足够大且 `D=o(n)` 时，所有这类标签在两图上相同。

加入有限域秩可以处理特定二元 CFI 奇偶方程，却没有已知定理说明所有 CFI 扭转和所有非线性残余都能由这种有界支持秩证书恢复。对所有素数取秩也没有给出顶点置换的等变恢复。

## 3. 一个完备但不紧凑的主子式轨道不变量

令 `A_G` 是图的邻接矩阵，引入顶点变量 `x_i` 和有向边变量 `y_{ij}`。定义

\[
P_G(x,y)=\det\bigl(\operatorname{diag}(x)+Y_G(y)\bigr),
\]

其中 `Y_G(y)_{ij}=y_{ij}` 当 `{i,j}` 是边，否则为零。令

\[
\mathcal O_G(z,x,y)=\prod_{\pi\in S_n}
\left(z-P_G(x_{\pi(1)},\ldots,x_{\pi(n)},y_{\pi(1)\pi(1)},\ldots,y_{\pi(n)\pi(n)})\right).
\]

该多项式的系数是 `S_n` 不变量。整个轨道作为多项式根的多重集被保留，因此同构图拥有相同轨道。若把 `P_G` 扩充形式化标签变量来消除根重复，轨道相等即可恢复变量置换，从而恢复图同构。直接伪代码如下。

```text
FullOrbitPolynomial(G):
    construct P_G(x,y) as a determinant circuit
    roots <- empty symbolic multiset
    for pi in Sym(V(G)):
        roots.append(Substitute(P_G, pi))
    return Product_{Q in roots}(z-Q)
```

该程序枚举 `n!` 个置换，位复杂度至少为 `exp(Theta(n log n))`，远超目标。主子式电路可以很小，但在变量置换下比较两个电路仍包含原始 GI 问题。

## 4. 表示论压缩的精确缺口

把 `P_G` 分解到 `S_n` 的不可约表示中可以用 Schur 函数、Young 图和 Fourier 块替代显式轨道枚举。这个变换保持不变量性，却没有已知的完备且次平方对数大小的块集合。只取低阶块仍受 CFI 约束，取全部分拆需要 `p(n)=exp(Theta(sqrt(n)))` 个块，中心谱系数会把强正则图压到同一标签，最高阶块重新引入全排列规模。

因此需要新的定理，证明存在可确定构造的块集合 `B_n`，满足

\[
|B_n|\operatorname{poly}(n^{O(D)})=\exp(o((\log n)^2))
\]

并且这些块对所有图轨道完备，同时能恢复实际顶点置换和完整自同构陪集。当前没有这样的定理。

## 5. 结论

高秩路线得到一个真正达到 `exp(o((log n)^2))` 预算的声音闭包，以及一个理论上完备但需要 `n!` 分支的轨道不变量。把二者合成一般图同构算法需要新的紧凑完备表示论块定理。当前报告没有声称得到一般图同构算法。
