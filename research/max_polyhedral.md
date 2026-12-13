# 第五阶段：多面体、半正定和关联方案路线

## 摘要

本报告审查把图同构写成部分双射的一致性多面体，再用 Sherali–Adams、关联方案和半正定矩方法压缩残余的路线。可以得到一个完全显式、确定性、声音的候选证书族，参数

\[
k=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil
\]

时，线性规划规模和位复杂度为

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
=\exp(o((\log n)^2)).
\]

该证书在非同构图上可能仍然可行。CFI 的双射 pebble 策略给出相同的局部可行点。把局部多面体提升到完备多面体需要 `k` 达到实例规模，或者需要一个新的全局积分性定理。关联方案和低阶 SDP 投影不能提供这个定理。

## 1. 部分双射一致性多面体

输入是两个同阶有色图

\[
G=(V,E_G),\qquad H=(W,E_H),\qquad |V|=|W|=n.
\]

对 `i≤k` 的每个偏双射

\[
\varphi:S\to T,
\qquad S\subseteq V,\ T\subseteq W,
\qquad |S|=|T|=i,
\]

建立变量 `z_phi`。变量表示一个全局同构随机限制包含 `phi` 的局部概率。若 `phi` 在颜色或诱导子图上已经违反保持关系，则把 `z_phi` 固定为零。

### 完整伪代码

```text
BuildPartialBijectionLP(G, H, k):
    if |V(G)| != |V(H)|:
        return INFEASIBLE

    P <- all injective partial maps phi:S -> T with |S|=|T| <= k
    create a rational variable z[phi] for every phi in P

    add z[empty_map] = 1

    for every phi:S -> T in P with |S| < k:
        for every u in V(G) minus S:
            add sum(z[extend(phi,u,v)] for v in V(H) minus T)
                = z[phi]
        for every v in V(H) minus T:
            add sum(z[extend(phi,u,v)] for u in V(G) minus S)
                = z[phi]

    for every phi in P:
        if phi does not preserve colors on S:
            add z[phi] = 0
        if there exist u,u' in S with
             1_{uu' in E(G)} != 1_{phi(u)phi(u') in E(H)}:
            add z[phi] = 0

    for every phi in P:
        add z[phi] >= 0

    return (P, all constraints)

SAReject(G, H, k):
    LP <- BuildPartialBijectionLP(G,H,k)
    if LP = INFEASIBLE:
        return NONISOMORPHIC
    if RationalLPFeasible(LP):
        return LOCALLY_FEASIBLE

SARefine(G, H, k):
    # Optional sound refinement, not a complete solver.
    LP <- BuildPartialBijectionLP(G,H,k)
    if LP is infeasible:
        return EMPTY
    for every phi in P with z[phi] forced to zero by LP:
        keep the corresponding local color class forbidden
    return the surviving partial-map certificate
```

`RationalLPFeasible` 使用确定性的有理线性规划算法。系数只有 `-1,0,1`，所以没有浮点容差或随机性。`SARefine` 只返回局部证书，不把可行性误报为同构。

## 2. 声音性和正确性边界

### 命题 2.1

若 `G` 与 `H` 同构，则 `BuildPartialBijectionLP(G,H,k)` 可行。

### 证明

设 `pi:V(G)→V(H)` 是一个图同构。对任意偏双射 `phi`，令

\[
z_\phi=
\begin{cases}
1,&\phi\subseteq\pi,\\
0,&\text{否则}.
\end{cases}
\]

空映射变量为一。给定 `phi⊆pi` 和 `u`，恰好有一个 `v=pi(u)` 使 `phi∪{u↦v}` 仍是 `pi` 的限制，所以扩展和等于 `z_phi`。其余 `v` 对应变量为零。目标侧扩展同理。图边、非边和颜色保持条件由 `pi` 保证。所有变量非负。因此该赋值可行。证毕。

### 命题 2.2

若 `SAReject` 返回 `NONISOMORPHIC`，则 `G` 与 `H` 非同构。

### 证明

命题 2.1 说明任何真实同构都会产生可行点。因此线性规划不可行时不存在同构。证毕。

可行性不能推出同构。若某个可行点为积分点，令 `pi(u)=v` 当且仅当 `z_{u\mapsto v}=1`。边和颜色约束再加上扩展一致性会给出图同构。问题在于一般实例的多面体可能有分数顶点。

## 3. 位复杂度

偏双射的数量满足

\[
|P|=\sum_{i=0}^{k}\binom ni^2 i!
\le (k+1)n^{2k}.
\]

约束数量至多 `O(n|P|)`。每个系数的位长是常数，右端的位长也是常数。确定性有理线性规划的时间对显式输入大小是多项式，因此总位复杂度为

\[
|P|^{O(1)}
=\exp(O(k\log n))
=\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

该估计没有枚举 `S_n`，也没有隐藏群成员测试。它只说明局部证书可在目标预算内构造。

## 4. 与双射 pebble 游戏和 CFI 的关系

上述变量可以视为一个 `k`-局部双射分布。其边缘一致性正是 `k` 个 pebble 的局部一致性条件。若 Duplicator 在两个图之间有一个双射 `k`-pebble 策略，把每一轮策略的局部双射分布按历史聚合，就得到满足上述约束的可行点。反向地，对每个偏双射的非零扩展按约束归一化，可以产生局部策略。因此该 LP 至少包含标准 `k`-变量计数逻辑能看见的局部信息。

CFI 图族给出非同构图对，在 `k=o(n)` 的范围具有相同的双射 pebble 类型。对这些实例，`BuildPartialBijectionLP` 不能作为完备拒绝证书。这里的结论只针对这个显式局部多面体及其有界支持扩展，不延伸到所有可能的秩逻辑或任意全局 SDP。

这排除了如下错误推论。

1. 把有理 LP 的可行性当作同构的充分条件。
2. 把 `k=log n/(log log n)^2` 的复杂度预算当作完备性证明。
3. 仅凭 CFI 局部策略声称所有高阶代数或所有秩算子都会失败。

## 5. 半正定提升

可以把 `z_phi` 放进一个矩阵 `M`，其行列索引为大小至多 `r` 的偏双射，并要求

\[
M\succeq0,
\qquad M_{\phi,\psi}=z_{\phi\cup\psi}
\]

在并一致时成立。真实同构给出秩一矩阵。这个 Lasserre 型提升比线性局部多面体更强，但要把它作为确定性最坏位时间算法必须处理两个独立问题。

- 有限精度 SDP 可行不等于精确有理可行。若使用近似特征值，必须给出非零间隔和拒绝阈值，任意输入没有这样的间隔下界。
- 精确半正定可行性需要把实代数证书或有理 Gram 分解纳入输入。直接把 SDP 当作多项式黑盒会隐藏指数或实体理论判定成本。

因此本报告只把 `SAReject` 作为完整可审计的线性候选。SDP 只给出条件性增强接口，不纳入已证明的复杂度结论。

## 6. Johnson 关联方案的投影

若位置域是

\[
\Omega_t=\binom{[m]}t,
\]

Johnson 方案的基矩阵按 `|S\cap T|` 分类。其 Bose–Mesner 代数维数至多 `t+1`。把 `A(S,T)` 替换为该代数中的平均投影，只需解一个低维 LP 或 SDP，运行时间可为多项式或目标预算内。

这个投影只保存交集层的聚合系数。一般二元残余包含每个 `(S,T)` 的独立关系位。两个不同关系可以拥有相同的所有交集层计数。对 `t=1`，Johnson 方案只看到相等与不等两种位置关系，任何图的全部邻接结构都被压掉。对强正则图，邻接谱、共同邻居数和交集层参数也可能完全相同。CFI 的全局奇偶信息同样不由固定阶交集系数保留。

所以关联方案的低维性来自丢失坐标信息。要使它完备，必须证明一个新的“全局方案分离定理”，它需要返回原子置换的完整陪集。没有该定理，低维 LP 只是必要条件。

## 7. 适应性分支不能自动得到次平方界

可以在 LP 可行时选一个分数最大的变量 `z_{u\mapsto v}` 并分支。最坏情况下有 `n` 个候选值，深度可能为 `n`，得到 `n^n=\exp(Theta(n\log n))`。CFI 的局部策略可以让所有候选保持对称，不能保证每次分支都降低一个固定比例的活动域。

也可以按支持集合做分支。若每轮选择 `r` 个点，候选数为 `n^r`。取 `r=O(log n/(log log n)^2)` 保持目标预算，但没有定理保证剩余多面体在有限轮后积分。要证明这一点，就需要一个对所有图的全局基数或分离定理。

## 8. 条件性完备性定理

假设存在一个可在 `n^{O(k)}` 位时间构造的等变 lift `L_k`，满足

\[
\text{LP}(L_k(G,H))\text{ 可行}
\Longleftrightarrow G\cong H
\]

对所有 `n` 点图成立，并且可从每个积分证书返回完整自同构群生成元。取 `k=\lceil\log n/(\log\log n)^2\rceil`，则 `SAReject` 加 `L_k` 在

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
\]

时间内决定一般 GI。

这个条件性定理把整个新难点压缩为一个明确的多面体积分性命题。已知 CFI 局部策略说明原始 `BuildPartialBijectionLP` 不满足该命题。把 lift 设计成全局坐标信息而仍保持上述规模，是当前未解决的核心。

## 9. 结论

多面体路线提供了一个真正的、确定性、目标级别复杂度的声音候选程序。其严格失败点是积分性与完备性，关联方案和低阶 SDP 投影在强正则、Johnson 和 CFI 压力测试下丢失全局坐标。若要得到用户要求的算法，必须证明一个新的、可构造的、小规模完备 lift 或一种同等强度的全局积分性定理。当前报告没有声称一般图同构已经解决。
