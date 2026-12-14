# EntropyTransfer 引理的严格尝试

## 目标

本报告把 \`EntropyTransfer\` 写成一个可验证的充分条件，并分析支持测试是否足以证明它。结论是复杂度部分可以完整证明，结构性二分目前不能证明。

令当前状态为

\[
S=(r,K,R_0,R_1,\Lambda),
\]

其中 \`rK\` 是候选陪集，\`K\` 由生成元给出，\`R_0,R_1\` 是尚未消费的关系表。状态的精确扩展集合记为 \`Ext(S)\`。

## 1. 支持测试步骤

令

\[
x=\log(N+2),\qquad L=\log(x+2),\qquad
b=\left\lceil\frac{x}{L^2}\right\rceil.
\]

\`SupportTests(S,b)\` 枚举所有已经明确计数的模板，其展开支持至多 \`b\` 个位置。模板可以是有根小图计数、加权特征系数、有限 Young 块、有限域秩或显式局部 LP。模板必须用 DAG 表示，不能把未枚举的公式族当作黑盒。

\`\`\`text
EntropyTransferStep(S):
    N <- active relation-domain size of S
    x <- log(N + 2)
    L <- log(x + 2)
    b <- ceil(x / L^2)

    T <- SupportTests(S, b)
    P <- ExactFiberPartition(S, T)

    if P has children S_1,...,S_q and
           q <= exp(C*x^2/L^2) and
           log(|Domain(S_i)|+2) <= x - c*x/L for every i:
        return FIBER_BRANCHES(S_1,...,S_q)

    Q <- BuildEquivariantQuotient(S, T)
    if Q has a complete kernel-and-lift certificate and
           log(|Domain(Q)|+2) <= x - c*x/L:
        return CERTIFIED_QUOTIENT(Q)

    return UNRESOLVED
\`\`\`

\`ExactFiberPartition\` 要求后继陪集两两不交，且并等于 \`Ext(S)\`。\`BuildEquivariantQuotient\` 必须返回商映射、完整核生成元、代表提升和所有目标扭曲。

## 2. 支持测试的位复杂度

令 \`b=ceil(x/L^2)\`。显式支持模式的数量至多为

\[
\exp(O(b^2+b\log N))
 =\exp\left(O\left(\frac{x^2}{L^2}\right)\right).
\]

单个模式用动态规划、有限域消元或固定模板矩阵运算计算，时间为 \`N^{O(b)}\`。因此整个测试阶段满足

\[
G(x)=\exp\left(O\left(\frac{x^2}{L^2}\right)\right).
\]

该结论只覆盖显式模板族。它不假设所有秩逻辑或所有高阶不变量都可在此预算内计算。

## 3. 条件性熵传输定理

假设存在常数 \`c,C>0\`，使每个未解决状态都满足 \`EntropyTransferStep\` 的两个返回条件之一。假设每个认证商的完整递归也满足同一条件。则总复杂度为

\[
\exp\left(O\left(\frac{x^2}{L}\right)\right)
 =\exp(o(x^2)).
\]

### 证明

设 \`T(x)\` 是最大位时间。由分支数和单层测试成本，

\[
T(x)\le
\exp\left(A\frac{x^2}{L^2}\right)\left(1+T(x-cx/L)\right).
\]

取势函数

\[
H(x)=B\frac{x^2}{\log(x+2)}.
\]

对充分大的 \`x\`，由均值定理

\[
H(x)-H(x-cx/L)
 \ge B'\frac{x^2}{L^2}.
\]

选择 \`B\` 使 \`B'≥2A\`，归纳得到

\[
T(x)\le\exp(H(x)+O(x))
 =\exp\left(O\left(\frac{x^2}{\log x}\right)\right).
\]

因为 \`x=log(N+2)\`，这就是 \`exp(o((log N)^2))\`。完整陪集正确性由每个纤维分支的不交完备性、商的完整核提升以及 \`ExactCosetUnion\` 的归纳得到。证毕。

## 4. 第一分支不能由局部碰撞推出

对任意固定支持宽度 \`b\`，CFI 型图对可以保持所有给定有界支持模式相同。因此 \`P\` 可能只有一个大纤维，无法产生 \`x-cx/L\` 的对数域下降。该结论只针对明确的有界支持证书族，不声称任意秩逻辑都被 CFI 排除。

同样，强正则图的谱、低阶迹、有限邻接代数和有限主子式证书可能完全碰撞。支持测试碰撞本身没有推出仿射、幂零或任何已解核结构。

## 5. 简单坐标商不能实现第二分支

设第二分支试图把 \`m\` 个自然坐标等变压到 \`r<m\` 个坐标，并保留完整顶点置换陪集。等变性会诱导群同态

\[
S_m\longrightarrow S_r.
\]

当 \`m≥5\` 时，若核平凡则 \`m!≤r!\`，与 \`r<m\` 矛盾。若核包含 \`A_m\`，像至多二阶，不能保留完整顶点置换和目标扭曲。因此简单的忠实坐标商不能承担 \`EntropyTransfer\`。

这不是一般 GI 的复杂度下界。它只排除了保持完整等变映射的简单坐标压缩。

## 6. 同步匹配残余说明完整标签会循环

给定任意图 \`X\`，构造同步匹配二部图 \`B_X\`。两侧顶点为 \`L={l_v}\` 和 \`R={r_v}\`，加入匹配边 \`l_vr_v\`，并把每条原边 \`{u,v}\` 编成 \`l_ur_v\` 和 \`l_vr_u\`。

任何保持颜色和匹配的同构都由同一个 \`π\` 作用于两侧，且

\[
B_X\cong B_Y\Longleftrightarrow X\cong Y.
\]

如果商键删除跨边残余，就会错误合并不同 \`X\`。如果商键保留完整跨边关系，则它已经保存一般 GI 实例。若把跨边关系换成一个声称完备的算术电路，还必须给出电路比较、等变变量恢复和完整陪集提升定理。

## 7. 精确缺失命题

要把 \`EntropyTransferStep\` 变成一般算法，至少需要证明以下命题之一。

1. **高支持熵传输。** 任意支持测试碰撞状态都能在 \`exp(o(x^2))\` 时间内产生对数域下降 \`Ω(x/L)\` 的完整商，并返回全部核提升。
2. **全局完备证书。** 存在长度 \`exp(o(x^2))\` 的置换等变证书，能分离所有关系轨道并恢复完整陪集。
3. **非阿贝尔 transfer。** 对 \`S_m\` 自然作用下的任意二元关系，存在同样复杂度的完整陪集批处理器。

第三项包含一般图同构特例。因此当前证明只完成了复杂度归纳和声音性，尚未证明结构性命题。把其中任何一项作为黑盒会重新隐藏原始公开问题。

## 结论

\`EntropyTransfer\` 的复杂度账本可以严格闭合，目标界为

\[
\exp\left(O\left(\frac{(\log n)^2}{\log\log n}\right)\right).
\]

真正缺失的是支持测试碰撞后的高支持、非阿贝尔、完整陪集传输。该缺口已经被压缩成一个精确的数学命题，当前没有被本报告证明。

