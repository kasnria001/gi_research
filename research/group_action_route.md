# 平衡关联压缩与大交错作用的第三阶段审查

## 结论摘要

本报告发现一个可严格证明的局部改进。任意 `s`-均匀超图的置换同构问题，可以压缩为一个带三种颜色的普通图同构问题。压缩图的顶点数约为
\[
 m^{\lceil s/2\rceil},
\]
而原超图的坐标数是
\[
 N=\binom ms.
\]
因此在固定小 `s` 时，`s=2` 给出 `N^{1/2}`，`s=3` 给出 `N^{2/3}`。这严格改进了只建立超边—顶点关联图所得到的 `Theta(N)` 大小。

该改进不能单独解决一般图同构。`s=1` 的一元超边关系只是原子颜色，真正困难的是作用在 `s`-集位置上的二元残余 `A(S,T)`。当 `s=1` 时它退化为原子上的任意二元图关系，正是一般图同构。更一般地，`A(S,T)` 的自然关系阶数是 `2s`，不能把它当作一元 `q=1` 超图关系处理。于是完整算法仍需要一个能处理这些二元残余的次平方对数完整陪集求解器。

## 平衡关联编码

令 `H=([m],E)` 是一个 `s`-均匀超图。先将 `s` 替换为
\[
q=\min(s,m-s).
\]
当 `s>m/2` 时，将每个超边 `S` 换成其补集 ` [m]\setminus S`。这个变换与任意原子置换可交换，因此不改变置换同构问题。

当 `q=0` 时，域只有一个坐标，问题是常数时间可解。当 `q=1` 时，关系只是原子颜色，按颜色计数即可。以下假设 `q\ge 2`。

取
\[
k=\lfloor q/2\rfloor,\qquad \ell=q-k.
\]
对偶数 `q`，`k=\ell`，但使用两个不同的颜色副本。构造三色图 `B_q(H)`。

- 颜色 `A` 的顶点为 `a_i`，其中 `i\in[m]`。
- 颜色 `U` 的顶点为 `u_K`，其中 `K\in\binom{[m]}k`。
- 颜色 `V` 的顶点为 `v_L`，其中 `L\in\binom{[m]}\ell`。
- 加边 `a_i u_K` 当且仅当 `i\in K`。
- 加边 `a_i v_L` 当且仅当 `i\in L`。
- 当 `K\cap L=\varnothing` 且 `K\cup L\in E` 时，加边 `u_Kv_L`。

伪代码如下。

```text
BalancedIncidenceEncode(m, q, E):
    if q > m-q:
        E <- { [m] \ S : S in E }
        q <- m-q
    if q = 0:
        return TrivialColoredGraph
    if q = 1:
        return ColoredAtomSet(colors induced by E)

    k <- floor(q/2)
    l <- q-k
    create A = {a_i : i in [m]}
    create U = {u_K : K subset [m], |K|=k}
    create V = {v_L : L subset [m], |L|=l}

    for each K in C([m], k):
        for i in K: add edge(a_i, u_K)
    for each L in C([m], l):
        for i in L: add edge(a_i, v_L)
    for each S in E:
        for each K subset S with |K|=k:
            L <- S \ K
            add edge(u_K, v_L)
    return (A,U,V; all added edges)
```

重复的边可以用布尔邻接表消去。输入 `E` 可以作为长度 `N=\binom mq` 的位串读取。

## 正确性定理

**定理。** 对任意两个 `q`-均匀超图 `H_1,H_2`，存在保持三种颜色的图同构 `B_q(H_1)\to B_q(H_2)`，当且仅当存在 `\pi\in Sym(m)` 满足
\[
S\in E(H_1)\Longleftrightarrow \pi(S)\in E(H_2).
\]

**证明。**

若 `\pi` 保持超边，定义
\[
 a_i\mapsto a_{\pi(i)},\quad
 u_K\mapsto u_{\pi(K)},\quad
 v_L\mapsto v_{\pi(L)}.
\]
原子—子集关联边保持，且 `K\cup L\in E(H_1)` 当且仅当 `\pi(K)\cup\pi(L)\in E(H_2)`，因此这给出颜色保持图同构。

反过来，令 `\varphi` 是颜色保持图同构。颜色 `A` 上的限制给出一个置换 `\pi`。顶点 `u_K` 的 `A` 邻域恰好是
\[
N_A(u_K)=\{a_i:i\in K\}.
\]
图同构保持该邻域，所以 `\varphi(u_K)=u_{\pi(K)}`。同理 `\varphi(v_L)=v_{\pi(L)}`。取任意 `q`-集 `S` 和任意 `K\subset S`、`|K|=k`，令 `L=S\setminus K`。边 `u_Kv_L` 存在当且仅当 `S\in E(H_1)`。同构保持该边，得到
\[
S\in E(H_1)\Longleftrightarrow \pi(S)\in E(H_2).
\]
证毕。

当 `q=2` 时取 `k=\ell=1`，结论仍成立。`U,V` 是两个不同的颜色副本，所以不会发生左右交换。

## 规模和位复杂度

顶点数为
\[
M=m+\binom mk+\binom m\ell=O\left(m^\ell\right).
\]
关联边数为 `O(qM)`。每个超边产生 `\binom qk` 条 `U-V` 边。由于经过补集后 `q\le m/2`，有
\[
\binom qk\le 2^q\le \binom mq=N
\]
对 `q\ge2` 成立。因此总边数至多 `O(qM+N^2)`，是输入位长的多项式。构造时间也是这个量级的多项式。

对固定 `q` 且 `m\to\infty`，有
\[
\log N=q\log m+O_q(1),\qquad
\log M=\ell\log m+O_q(1).
\]
所以
\[
\log M=\left(\frac{\lceil q/2\rceil}{q}+o(1)\right)\log N.
\]
奇数 `q\ge3` 的最坏比例为 `2/3`，偶数 `q` 的比例为 `1/2`。当 `q` 随 `m` 增长时，比例趋近于 `1/2`，低阶多项式项不影响结论。有限的小 `m` 可以直接枚举原子置换。

## 精确陪集提升

若上层置换群为 `G\le Sym(m)`，而残余关系是 `E\subseteq\binom{[m]}q`，则上述编码可以带有原子颜色或原子轨道标签。对两个编码图求颜色保持同构，并从颜色 `A` 的限制读取 `\pi`，得到原问题的精确同构集合
\[
\{\pi\in G: \pi(E_1)=E_2\}.
\]
若底层 GI 例程提供自同构群生成元，则编码图的自同构群在 `A` 上的限制直接给出原问题的核和陪集生成元。正确性依赖于底层例程确实返回完整陪集，单个代表不足以完成上层群提升。

因此可以使用以下条件性批处理器。

```text
JohnsonBatch(G, m, q, E1, E2):
    H1 <- BalancedIncidenceEncode(m, q, E1)
    H2 <- BalancedIncidenceEncode(m, q, E2)
    C <- ExactColoredGICoset(H1, H2)
    if C = EMPTY: return EMPTY
    return RestrictCosetToA(C, G)
```

这里的 `ExactColoredGICoset` 是完整 GI 陪集算法接口，不是新黑盒可以省略的证明步骤。该批处理器仅说明，一旦进入 `q\ge2` 的 Johnson 残余，问题规模可以严格下降。

## 与目标复杂度的关系

若一个已有流程在活动域大小 `N=\binom mq` 的 Johnson 残余节点上没有额外的根层枚举，并能调用规模为 `M` 的完整 GI 算法，则该节点的递归参数满足
\[
M=N^{\alpha+o(1)},\qquad
\alpha=\frac{\lceil q/2\rceil}{q}\le\frac23.
\]
这会把该节点的后续平方对数项常数乘以 `\alpha^2`。它没有把根层费用自动变为 `o((\log N)^2)`，因为底层完整 GI 例程仍可能在 `A(S,T)` 这样的二元残余上付出 `\exp(\Theta((\log M)^2))`。当 `s=1` 时，这个残余就是普通图的邻接关系。

## 自然作用的不可消除障碍

`q=1` 时，`E\subseteq\binom{[m]}1` 只给出一元颜色，编码本身容易。一般图同构的原始输入却是作用在原子上的二元关系
\[
R\subseteq [m]^2.
\]
这可以看作 Johnson 参数 `t=1` 的 `A(S,T)` 残余，而不是 `q=1` 的超边关系。将它直接压缩到更小的普通图会遇到信息量障碍。无标号 `m`-顶点图的数量为
\[
2^{\Theta(m^2)},
\]
而所有 `M=o(m)` 顶点图只有 `2^{O(M^2)}=2^{o(m^2)}` 个，因此不可能用任意小规模的普通图编码全部同构类。

更高阶的平衡关联编码不能绕过这一点。它能压缩一元 `q`-均匀关系，却会把 `A(S,T)` 保留为 `2s` 阶关系。对 `s=1`，这仍是原始任意图关系，无法由该编码本身提供完整陪集求解器。

## 压力测试

- 对 `H` 为空或为完全超图，编码图仍有大量自同构。邻域恢复证明保证不会产生额外的非置换自同构。
- 对 CFI 型高阶奇偶关系，平衡编码保持全部超边信息，不依赖固定阶交集统计，因此不会错误声称 CFI 已被局部不变量分离。
- 对 Johnson 图和补图，编码得到的颜色 `A` 邻域仍恢复原子坐标，巨大自同构群被精确保留。
- 对强正则关系，编码不使用谱或共同邻居数，避免把重复局部证书误当作完整同构证书。

## 最终判断

这是一个可证明的、可复用的高阶残余压缩定理。它填补了旧报告中“只能使用 `O(m+|E|)` 关联图”的过窄说法，但没有解决一般图同构。要达到 `exp(o((\log n)^2))`，仍需处理 `t=1` 的任意 `A(S,T)` 二元关系，或者证明所有进入自然作用的图节点都能在根层以次平方对数时间得到完整陪集。后者正是未解决的核心。

## 等变压缩的群论障碍

平衡编码利用的是已有 Johnson 作用的原子群 `Sym(m)`。若试图把一般 `m` 点图的自然作用直接等变地压缩到 `r<m` 个坐标，则会遇到一个独立的群论障碍。

设编码 `F` 对所有图和所有顶点置换满足
\[
F(\pi G)=\sigma_\pi F(G),
\]
其中 `\sigma_\pi\in Sym(r)` 只依赖于 `\pi`，并且保持复合。于是 `\pi\mapsto\sigma_\pi` 是群同态 `S_m\to S_r`。当 `m\ge5` 时，`S_m` 的正规子群只有 `1,A_m,S_m`。若要求编码同时保留完整的顶点置换陪集和可回传的映射，那么该同态必须忠实。此时
\[
 m!=|S_m|\le r!,
\]
所以 `r\ge m`。若核包含 `A_m`，像至多两阶，至少会把大量不同的顶点置换折叠到同一个目标作用，无法作为完整陪集提升器。仅凭这个群论事实不能排除只返回同构判定的非忠实编码，因此它不是一般 GI 的复杂度下界。它说明简单的“把原子编码成更少原子并保留等变映射”路线不能绕过自然作用。
