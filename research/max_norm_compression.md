# Max 路线：轨道范数与结果式压缩

## 目标

本报告审查一个与局部不变量不同的路线。把图的邻接关系编码为带独立边变量的线性型，再计算对称群轨道范数。轨道范数理论上是完备不变量，问题在于能否在

\[
\exp\!\left(o((\log n)^2)\right)
\]

时间内构造、比较并反演这个范数。

结论是轨道范数确实给出完备证书，但直接展开需要 `n!` 个因子。沿稳定子链写结果式只能得到一个带隐藏范数门的递归表示。把它展开或确定性比较电路会重新引入原始 GI 难点。

## 1. 完备轨道范数

令 `G` 是 `n` 个顶点的简单图。为所有有序顶点对引入独立变量 `Y_{ij}`，并定义

\[
f_G(Y)=\sum_{i,j=1}^n A_G[i,j]Y_{ij}.
\]

对 `π∈S_n`，令 `π·Y` 表示同步置换两个指标。定义

\[
N_G(z,Y)=\prod_{\pi\in S_n}
\left(z-f_G(\pi\cdot Y)\right).
\]

### 定理 1

\[
N_G=N_H
\quad\Longleftrightarrow\quad
G\cong H.
\]

### 证明

若 `φ:G→H` 是图同构，则 `f_H(φ·Y)=f_G(Y)`。置换 `π↦φ^{-1}π` 给出范数因子的双射，所以两个范数相等。

反过来，考虑多项式环

\[
R=\mathbb Z[z,Y_{11},\ldots,Y_{nn}].
\]

每个因子 `z-f_G(π·Y)` 是首项系数为一的线性多项式。`R` 是唯一分解整环，因此两个范数相等时，任意一个 `G` 的线性因子必须与某个 `H` 的线性因子相等。于是存在 `π,σ∈S_n` 使

\[
f_G(π\cdot Y)=f_H(σ\cdot Y).
\]

比较每个 `Y_{ij}` 的系数得到

\[
A_G[i,j]=A_H[(σ^{-1}π)(i),(σ^{-1}π)(j)].
\]

所以 `σ^{-1}π` 是图同构。证毕。

这个证明同时保留自同构重数。若范数相等，因子多重度给出同构轨道的稳定子阶，但它本身还没有返回生成元。

## 2. 直接伪代码和成本

```text
ExactOrbitNorm(G):
    create independent variables Y[i,j] and z
    f <- 0
    for i,j in {1,...,n}:
        if A_G[i,j] = 1:
            f <- f + Y[i,j]

    N <- 1
    for pi in EnumerateSymmetricGroup(n):
        N <- N * (z - SubstituteByPairPermutation(f, pi))
    return N

NormGI(G,H):
    if ExactOrbitNorm(G) != ExactOrbitNorm(H):
        return EMPTY
    return RecoverOneFactorAndItsFullStabilizer()
```

`ExactOrbitNorm` 访问 `n!` 个置换。即使每个因子只用 `O(n^2)` 个系数，直接表示和比较也需要

\[
\exp(\Theta(n\log n))
\]

时间。完整多项式的 `z` 次数本身就是 `n!`。这个成本远高于目标。

## 3. 稳定子链结果式尝试

取 `S_{n-1}` 为固定顶点 `n` 的稳定子。令 `τ_i` 把 `n` 送到 `i`。形式上有

\[
N_{S_n}(z-f)=N_{S_{n-1}}
\left(\prod_{i=1}^n (z-τ_i f)\right).
\]

候选递归如下。

```text
NormChain(f, n):
    if n = 0:
        return z - f
    g <- 1
    for i in {1,...,n}:
        g <- g * (z - ApplyTranspositionToLast(f, i))
    return NormChainUnderStabilizer(g, n-1)
```

这里 `NormChainUnderStabilizer` 必须对 `g` 的所有变量和系数继续求范数。若它是普通算术电路，必须把每个稳定子轨道的变换显式写出。递归树的叶子与 `S_n` 的元素一一对应，节点数至少为 `n!`。若把 `NormChainUnderStabilizer` 作为特殊门，则该门已经封装了原始轨道范数问题，不能计入多项式或次平方对数时间证明。

因此“沿稳定子链只增加 `n` 个因子”没有得到一个普通电路算法。它只是把全排列枚举重新命名。

## 4. 低阶对数范数

形式恒等式给出

\[
\log N_G(z,Y)
=n!\log z-
\sum_{r\ge1}\frac{1}{r z^r}
\sum_{\pi\in S_n}f_G(\pi\cdot Y)^r.
\]

第 `r` 项是轨道上的 `r` 次矩。若只保留加权总阶 `D` 的项，则可按变量相等模式计算，支持大小至多 `D`，复杂度可达到

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
\]

的候选预算。这与 `research/max_global_certificate.md` 的交换矩证书相同。它是声音的，但没有完备性定理。CFI 和强正则图构成有界支持矩的压力测试。

要恢复完整范数，需要 `r` 达到与轨道多项式次数同阶的范围，或者证明高阶矩由低阶矩决定。对任意图没有这种已知递推。把所有高阶矩压缩成一个黑盒会隐藏 `n!` 个轨道因子。

## 5. 电路表示不等于可比较表示

即使未来发现一个小型算术电路 `C_G` 表示 `N_G`，仍需决定 `C_G=C_H`。对一般算术电路，这是确定性多项式身份测试问题。随机评价给出概率算法，确定性 hitting set 需要新的结构定理。

对本报告的范数电路，可能的特殊性包括

- 乘法门按对称群稳定子链排列。
- 每个叶子是邻接系数的置换。
- 变量同时携带两个顶点指标。

目前没有证明这些性质足以构造大小为 `exp(o((\log n)^2))` 的确定性 hitting set。若直接用所有置换评价点，成本仍为 `n!`。若用低阶评价点，则回到有限支持矩证书。

## 6. 完整陪集恢复

范数相等只给出两个轨道相同。要接入上层递归，必须返回

\[
\{\varphi:G\to H\}=\varphi_0\operatorname{Aut}(G)
\]

的代表和生成元。一个可行的理想接口如下。

```text
NormCoset(G,H):
    CG <- CompactNormCircuit(G)
    CH <- CompactNormCircuit(H)
    if DeterministicCircuitIdentity(CG, CH) = FALSE:
        return EMPTY
    pi <- ExtractMatchingLinearFactor(CG, CH)
    K  <- ExtractFullStabilizer(CG, pi)
    verify every generator of K on A_G
    return [pi, K]
```

`ExtractMatchingLinearFactor` 和 `ExtractFullStabilizer` 不能从范数的未标记系数直接用多项式时间实现。因子可能有 `|Aut(G)|` 重复，任意规范因子选择必须等变。把这两个过程作为黑盒会把完整图同构问题放回接口内部。

## 7. 条件性定理

若存在一个算法，它对每个图在

\[
\exp\!\left(o((\log n)^2)\right)
\]

时间内构造范数电路，并对这类电路完成确定性身份测试和完整线性因子、稳定子恢复，则 `NormCoset` 给出目标复杂度的一般图同构算法。定理的证明由定理 1、确定性电路比较和完整陪集恢复组成。

这些附加性质正是目前缺失的高支持非阿贝尔轨道压缩定理。稳定子链、低阶矩和普通电路压缩均未证明它们。

## 结论

轨道范数给出一个真正完备的基准对象，并把问题精确转化为三个可检查接口。直接范数需要 `n!`，稳定子链隐藏同样的范数门，低阶矩不完备，电路比较需要特殊确定性 PIT，因子恢复还需要完整陪集规范化。该路线没有给出一般图同构算法。
