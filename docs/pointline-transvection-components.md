# 非退化真辛换位分量的 PointLine 剥离

本节把 `gi_algorithm/docs/true-symplectic-transvections.md` 的“方向图—非退化分量”方法接入 PointLine。这里记录的是**单个完整非退化分量**的基规范化入口；多个完整分量现在由[忠实分量辅助图运输](pointline-faithful-component-transport.md)统一处理。粗轨道 profile 只用于预筛选，限制见[历史说明](pointline-anonymous-transvection-components.md)。

## 1. 从完整 PointLine 表定义真方向

令 $A$ 为私有配点之间的邻接矩阵，$N=2^k-1$。按邻接列恢复
\[
E=\mathbb F_2^N/\ker A,\qquad
\beta([x],[y])=x^{\mathsf T}Ay,
\]
以及每个 PointLine 非零向量点的地址 $\alpha(q)\in E\setminus\{0\}$。要求 $\operatorname{rank}A=k$，所有地址两两不同且非零。

对每个 $w\ne0$，构造
\[
\tau_w(z)=z+\beta(z,w)w,\qquad
\phi_w(q)=\alpha^{-1}(\tau_w(\alpha(q))).
\]
定义真方向集合
\[
\mathcal T_P=\{w\ne0:
\begin{array}{l}
\phi_w(q+r)=\phi_w(q)+\phi_w(r)\quad(q,r\ne0, q\ne r),\\
P.unary[q]=P.unary[\phi_w(q)],\\
P.binary[q,r]=P.binary[\phi_w(q),\phi_w(r)]\quad(q\ne r)
\end{array}\}.
\]
这里 binary 是完整有序对记录，包含私有边位和对应线的颜色。私有边位由 $\tau_w$ 保辛自动保持；显式比较整个 binary 记录是为了同时认证线颜色。加法检验保证 $\phi_w$ 是 PointLine 向量空间上的线性双射，因此也保持所有三点线关联。故 $w\in\mathcal T_P$ 当且仅当该辛换位是完整 PointLine 结构的自同构。

任意源到目标的 PointLine 同构 $F$ 诱导辛等距 $\widehat F:E_P\to E_Q$，并满足
\[
\widehat F\tau_w\widehat F^{-1}=\tau_{\widehat F(w)}.
\]
所以它必把 $\mathcal T_P$ 双射到 $\mathcal T_Q$，并保持下面定义的方向图及其分量。

## 2. 方向图与可认证分量

在顶点集 $\mathcal T_P$ 上构造简单图
\[
D_P:\quad w\sim v\iff\beta(w,v)=1.
\]
对每个连通分量 $C$，令 $S=\langle C\rangle$。若
\[
|C|=2^{\dim S}-1
\quad\text{且}\quad
\beta|_S\text{ 非退化},
\]
则 $C=S\setminus\{0\}$，称其为完整非退化真换位分量。

不同方向图连通分量之间没有配值为一的边，故其张成空间两两正交。对完整非退化分量 $C=S\setminus\{0\}$，所有 $\tau_w$（$w\in C$）在 $S$ 上生成整个 $\operatorname{Sp}(S,\beta|_S)$，并在 $S^\perp$ 上恒等。这是标准辛换位生成定理。又因为每个 $w\in C$ 都通过完整表检查，这个群的每个元素都是 PointLine 的真实线性自同构。

记
\[
K_S=\langle\tau_w:w\in S\setminus\{0\}\rangle
=\operatorname{Sp}(S).
\]
算法只输出 $2^{\dim S}-1$ 个真实换位生成元，不枚举 $K_S$ 的全部群元素。

## 3. 唯一分量的规范化定理

假设源、目标各恰有一个完整非退化真换位分量，分别张成 $S_X,S_Y$，且维数相同。任选一份辛基
\[
(e_1,f_1,\ldots,e_s,f_s)
\]
和目标辛基
\[
(e'_1,f'_1,\ldots,e'_s,f'_s),
\]
其中 $s=\dim S_X=\dim S_Y$。令 $h:S_X\to S_Y$ 为把两份辛基逐项对应的辛等距。

把隐藏地址转回 PointLine 点编号，形成固定点对
\[
\alpha_X^{-1}(e_i)\mapsto\alpha_Y^{-1}(e'_i),\qquad
\alpha_X^{-1}(f_i)\mapsto\alpha_Y^{-1}(f'_i).
\]
将这些点对交给 `PairedBases`，固定维数因此至少为 $s$。

**定理。** 这一固定不损失任何跨图同构。若 $F:X\to Y$ 是任一真实 PointLine 同构，则 $F$ 把唯一的完整非退化分量映到目标的唯一分量，故 $F|_{S_X}$ 是辛等距。令
\[
k_0=(F|_{S_X})^{-1}\circ h\in\operatorname{Sp}(S_X)=K_{S_X}.
\]
$k_0$ 是源图的真实自同构，且 $F\circ k_0$ 在 $S_X$ 上恰为 $h$。所以每个同构陪集都含一个满足上述固定点对的代表。

反过来，任何通过这些点对的线性映射都在 $S_X$ 上等于 $h$。由于 $S_X$ 非退化，它把 $S_X^\perp$ 映到 $S_Y^\perp$，不会出现从正交补到 $S_Y$ 的剪切。故剩余搜索只需处理正交补上的维数
\[
k-s.
\]

对源自比较，固定 $S_X$ 的逐点稳定子记为 $H$。任意源自同构都可乘一个 $K_{S_X}$ 元素而进入 $H$，且 $K_{S_X}\cap H=1$，所以
\[
\operatorname{Aut}(P)=K_{S_X}\times H.
\]
将 $K_{S_X}$ 的换位生成元加入残余求解器返回的 $H$ 生成元，即得完整源群；跨图一份代表与这个源群给出全部同构。

## 4. 当前有界入口

当前第一版只在下列条件下运行：

- 初始 `cases` 恰为一个空约束列表 `[[]]`，避免与更早的点钉发生未处理的投影兼容问题；
- 源、目标都能恢复完整的非退化辛地址空间；
- 源、目标各恰有一个完整非退化真换位分量，维数相同；
- 每个方向均按 unary 与完整 binary 记录验证，而不只检查加法。

若源没有这样的分量，返回 `NOT_APPLICABLE`。若源有唯一分量而目标没有唯一同维分量，则由同构不变性可安全返回空集。若存在多个完整分量，当前版本暂时回退；下一版将按维数分组枚举分量配对，或使用匿名分量辅助图消去阶乘因子。

~~~text
PartialSymplecticComponentTransport(P,Q,cases):
    if cases != [[]]: return NOT_APPLICABLE
    recover [alphaX,inverseX,JX] and [alphaY,inverseY,JY]
    if either address recovery fails: return NOT_APPLICABLE

    TX ← all w != 0 for which:
          phi_w is additive,
          P.unary is preserved,
          the full P.binary record is preserved
    TY ← the analogous target set

    CX ← connected components of TX using betaX(w,v)=1
    CY ← the analogous target components
    SX ← components C with C=span(C)\{0}
         and betaX restricted to span(C) nondegenerate
    SY ← the analogous target components

    if SX is empty: return NOT_APPLICABLE
    if |SX| != |SY|: return []
    if |SX| > 1: return NOT_APPLICABLE
    if dim(span(SX[0])) != dim(span(SY[0])): return []

    BX ← a symplectic basis of span(SX[0])
    BY ← a symplectic basis of span(SY[0])
    pairs ← [(inverseX[BX[i]], inverseY[BY[i]]) for every basis slot]

    residual ← SolvePointLineCore(P,Q,pairs)
    if residual is empty: return []

    Kgens ← physical linear maps induced by tau_w, w in SX[0]
    for each returned residual source group H:
        replace H by ReduceGenerators(H union Kgens)
    return residual
~~~

这里的 `SolvePointLineCore(P,Q,pairs)` 指现有 `SolvePointLine` 在初始 `cases` 建立之后的主体：以给定点对调用 `PairedBases`，再执行 2-WL、块签名、稀疏约束、小指数群和原列回退；它不再次调用本分量入口，因而不会递归。当前入口仅在 `cases=[[]]` 时构造一个辛基点对列表，再把它交给该主体。

**费用。** 每个方向的加法、unary 和 binary 检查为 $O(N^2)$，共 $N$ 个方向，费用 $O(N^3)$。方向图至多 $N$ 个顶点，建图与连通分量计算为 $O(N^2)$；张成、非退化检验和辛基计算为多项式。生成元回填为 $O(N|V(X)|)$。因此该入口额外费用为
\[
O(N^3+N|V(X)|)=\operatorname{poly}(|V(X)|).
\]
固定 $s$ 个独立基向量后，原列枚举的剩余商维数由 $k$ 降为 $k-s$，其列候选乘积上界相应变为
\[
C_{\rm res}\le \min(b,2^{k-s})^{k-s}.
\]
它不改变无证书输入的一般最坏上界。

## 5. 回归构造

取 $k=6$，隐藏空间分解为 $S\perp W$，其中 $\dim S=2$、$\dim W=4$。令置换 $\pi(s,w)=(s,\sigma(w))$，其中 $\sigma$ 只交换 $W$ 中的两个非零向量并固定其余向量。定义私有边
\[
q\sim r\iff\omega(\pi(q),\pi(r))=1.
\]
所有 $S$ 内辛换位在 PointLine 坐标中仍是线性自同构；补空间的非线性重标号破坏其他方向。回归脚本自动恢复地址、枚举所有 $63$ 个方向、构造方向图并验证唯一完整分量恰有 $3$ 个方向、张成维数为 $2$、其生成群阶为 $6$。它再对目标施加一个线性重标号，验证通过源分量群的某个元素可以把任意已知同构规范化到固定的辛基点对。

该有限测试证明了分量检测和基规范化的实现正确；渐近正确性由上面的辛换位生成定理与规范化定理给出。当前实现没有声称已经解决多个同型分量的匿名配对，也没有改变所有输入的一般最坏上界。
