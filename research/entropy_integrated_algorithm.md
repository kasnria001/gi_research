# EntropyTransfer 集成算法审查

## 目标

本报告尝试把已经证明的受限分支集成为一个逐输入算法。候选分支包括森林、低度数、已识别 CFI 仿射核、简单谱分离、低秩跨矩阵和自适应轨道传输。

报告给出完整的分支调度伪代码、每个分支的声音性条件和复杂度计费，并证明当前缺失的是输入无关的覆盖定理。没有把一个分支成功条件误写成一般图同构算法。

## 1. 状态和返回语义

状态写成

\[
S=(G,H,r,K,\Lambda),
\]

其中 `rK` 是当前候选映射陪集，`K` 用源侧生成元表示，`Λ` 保存颜色、钉点、已消费关系和商约束。每个子程序必须返回以下两种结果之一。

```text
EMPTY
EXACT_COSET(representative, source_generators, lift_data)
```

`EXACT_COSET` 的语义是所有满足当前原始关系和 `Λ` 的映射恰好构成返回的左陪集。一个代表或必要条件证书不能直接被父状态使用。

## 2. 集成调度伪代码

```text
IntegratedGI(G, H):
    S <- NormalizeColorsPinsAndOrders(G, H)
    if S = REJECT:
        return EMPTY

    C <- ComponentCoset(S)
    if C is EXACT_COSET:
        return C

    if IsForestPair(S):
        C <- ForestCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if CertifiedTwinOrQuotient(S):
        C <- TwinQuotientCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if CertifiedBoundedDegree(S):
        C <- BoundedDegreeCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if DetectAndVerifyCFIClouds(S):
        C <- AbelianCloudCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if CertifiedSimpleSeparatedSpectrum(S):
        C <- SimpleSpectrumCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if CertifiedLowRankCrossBlocks(S):
        C <- LowRankCrossCoset(S)
        if C is EXACT_COSET or EMPTY:
            return C

    if CertifiedCanonicalSeparator(S):
        children <- AllSeparatorCosets(S)
        answer <- EMPTY_COSET_UNION
        for child in children:
            C <- IntegratedGI(child.source, child.target)
            answer <- ExactCosetUnion(answer,
                                      LiftToParent(C, child, S))
        return answer

    return AdaptiveOrbitCoset(S)
```

`Certified...` 过程必须只返回真或假。假表示当前结构没有被认证，不能表示该结构不存在。一个成功的分支必须覆盖同一父状态的全部候选映射，或者明确返回 `EMPTY`。

## 3. 分支正确性

### 森林和商分支

森林 AHU 算法按照根中心和子树代码返回完整自同构生成元。孪生、分量和已认证商分支通过实际纤维映射把父陪集划分为不交子陪集，再使用 `ExactCosetUnion` 合并。每个输出映射都重新检查原始边和非边。

### 低度数分支

给定最大度数 `d` 的真实证书，Luks 型有界度过程返回完整陪集。位复杂度为

\[
\operatorname{poly}(L)\exp(O(\log n\log(d+2))).
\]

当 `d` 是固定常数时为多项式。当 `d` 随 `n` 增大时，该项不能被称为多项式。

### CFI 仿射分支

只有 `DetectAndVerifyCFIClouds` 验证云、跨云关系、总奇偶和生成树/圈基后，才允许调用 `AbelianCloudCoset`。线性方程的解集是一个仿射陪集，齐次核和提升表给出完整自同构生成元。未识别的 CFI-like 状态必须继续走后续分支。

### 简单谱分离分支

若两个输入都有隔离的简单特征值，并且绝对特征向量行签名两两不同，签名匹配给出唯一顶点置换。最后的邻接检查是充分必要条件。重复特征空间、重复签名或数值分离证书失败时，分支返回 `UNRESOLVED`。

### 低秩跨矩阵分支

若每个跨矩阵有秩至多 `r`，并且行列群在 `r` 维因子上的完整轨道问题已解决，则分解 `X=UV^T`，枚举至多 `r` 个锚点并求解线性约束。`r=O(\log n/(\log\log n)^2)` 时，枚举费用为

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

一般图跨矩阵可以有秩 `Theta(n)`，所以这个条件不能被自动假定。

## 4. 条件性复杂度

令

\[
b=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

假设 `AdaptiveOrbitCoset` 对每个未解决状态满足以下熵传输条件。

1. 它在 `exp(o((log n)^2))` 位时间内构造有限个后继。
2. 后继陪集两两不交并且并集等于父状态的完整扩展集合。
3. 每条后继路径使势能下降至少 `b`，或者把关系域替换为严格更小的域。
4. 所有认证仿射、低度数、低秩和分隔子问题都返回完整陪集。

若每层的分支总数不超过 `exp(O(b log n))`，则一层对数成本为

\[
O(b\log n+b\log b)
=O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right).
\]

势能下降和几何收缩给出

\[
\log T(n)=O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)
=o((\log n)^2).
\]

这是一条严格的条件性定理。它把复杂度计费与完整陪集语义分开，避免用生成元压缩掩盖群阶或目标扭曲。

## 5. 覆盖性缺口

要把 `IntegratedGI` 变成一般算法，需要证明以下输入无关命题。

> **Coverage Theorem.** 每个状态 `S` 要么满足一个已证明分支的认证条件，要么 `AdaptiveOrbitCoset` 能构造满足第 4 节条件的熵传输后继。

当前没有该定理。同步匹配二部图族同时满足以下事实。

- 两个内部颜色块可以具有最简单的同步匹配结构。
- 全部困难信息位于跨块关系。
- 该族与任意普通图同构等价。
- 跨矩阵通常具有满秩，局部行签名和固定阶模式可以碰撞。

因此 `Coverage Theorem` 的证明不能只使用低秩、谱、有限支持、分块或已识别 CFI 云。对 `K=Sym(m)` 的自然作用和任意邻接残余，它已经是一般 GI 的完整 transfer 定理。

## 6. 可保留结论

`IntegratedGI` 是一个声音的集成框架。它在森林、固定度数、已验证 CFI 仿射、简单谱分离和低秩跨块承诺分支上返回精确结果，并在满足 `Coverage Theorem` 时拥有 `exp(o((log n)^2))` 复杂度。

它当前仍可能返回 `UNRESOLVED`。把 `UNRESOLVED` 改成 `EMPTY` 会产生错误拒绝，把它改成暴力搜索会产生超出目标的复杂度。这个二分清楚地标出了一般图算法的剩余核心。
