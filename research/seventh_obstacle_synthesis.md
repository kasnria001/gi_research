# 第七阶段：障碍统一与自适应轨道压缩路线

## 摘要

前六阶段的路线看似使用了不同工具，包括 WL、张量、谱、同态计数、LP/SDP、上同调、Sylow 链、范数和重构牌组。它们的失败点可以统一成一个问题。

> 给定一个由生成元表示的置换群 `K`、两个残余关系 `R_0,R_1` 和一个候选陪集 `rK`，在 `exp(o((log n)^2))` 位时间内返回精确的关系稳定陪集，并保留所有核提升和目标扭曲。

这个问题称为 `Compact Complete Orbit Transfer`。它包含 `K=Sym(n)` 作用在顶点对上的一般图同构特例。低支持路线没有完备性，高支持路线没有紧凑性，群扩张路线在非阿贝尔商上退化，路径无关记忆化必须保留完整残余。

本报告给出一个新的自适应轨道压缩框架 `AdaptiveOrbitCoset`。它有完整伪代码、声音性和条件性复杂度证明。框架把所有未知内容集中到一个可精确陈述的 `EntropyTransfer` 引理。该引理目前没有证明，因此本报告没有声称解决一般图同构。

## 1. 统一状态

令 `V` 和 `W` 是两个大小为 `n` 的位置集。状态写为

\[
S=(r,K,R_0,R_1,\Lambda),
\]

其中 `r:V→W` 是当前代表，`K≤Sym(V)` 由生成元给出，`R_i` 是尚未消费的关系表，`Λ` 是已经消费的颜色、固定点和商约束。它表示精确候选集

\[
\operatorname{Ext}(S)=
\{r k:k\in K,\;R_0(v_1,\ldots,v_q)=R_1(rk(v_1),\ldots,rk(v_q))
\text{ for every stored relation entry}\}.
\]

每个父状态都要求后继陪集的不交并等于父状态的候选集。这个条件是完整陪集提升的基本不变量。

## 2. 前六阶段障碍的共性

### 2.1 有限支持障碍

若证书的每个条目在展开后只涉及 `s=o(n)` 个顶点，且证书数量和计算规模由 `n^{O(s)}` 控制，那么它属于有界支持模式族。有限变量逻辑、低支撑张量、有限同态计数、低阶矩、有限 Young 块和显式 Sherali–Adams 都具有这个形式。

CFI 图对可以在基图足够大时保持所有给定有限支持模式相同。这个结论只针对明确的有界支持族，不延伸到任意秩逻辑或未来的全局证书。

### 2.2 完备对象的规模障碍

完整 Reynolds 轨道、完整轨道范数、全量同态向量、全量主子式轨道和完整牌组都能保留轨道信息。它们分别需要全排列、指数级测试结构、全量子图或未解决的牌组拼接。把这些对象写成电路并没有自动给出电路比较或完整陪集恢复算法。

### 2.3 非阿贝尔商障碍

上同调和线性方程可以处理显式阿贝尔、幂零或已识别的 CFI 核。令核平凡、商为自然作用 `Sym(m)`，残余关系为任意图邻接矩阵时，问题精确退化为一般 GI。非正规 Sylow 子群还会产生大规模共轭族，直接局部拼接不能达到目标。

### 2.4 残余保存障碍

路径无关动态规划若删除残余关系，会合并同步匹配二部图的非等价状态。若保留完整残余矩阵，状态键本身包含一般图同构实例。这个现象适用于群胚、记忆化、分治和分割路线。

### 2.5 对称破缺障碍

固定编号的稀疏权重不满足未知同构下的等变性。对权重取完整轨道又需要全群展开。确定性 PIT 只在给出针对性 hitting-set 定理时有效，普通黑盒 PIT 不支付目标预算。

### 2.6 基大小不能替代关系稳定子

`Sym(m)` 作用在二元子集上的基大小为线性量级，而边集轨道等价就是一般 GI。另一方面，`X⊔K_r` 可以包含任意大的对称因子 `Sym(r)`，同时保持 `X≅Y` 的全部困难。环境群基大小和关系稳定子基大小必须分开处理。

### 2.7 根层计费障碍

现有递归允许

\[
F(N)\le \exp(C\log^2(N+2))(1+F(N^\gamma)).
\]

改变 `γ`、势能或普通记忆化只改变后续层，不能删除根层平方对数项。必须先证明一个根层 `exp(o((log N)^2))` 的完整陪集批处理器。

## 3. 新候选框架

### 3.1 支持测试族

取

\[
b=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

`SupportTests(S,b)` 枚举所有显式 DAG 模板，其展开支持不超过 `b` 个位置。模板可以是有根小图同态计数、加权特征系数、有限 Young 投影、有限域秩和显式 LP 局部投影。模板族必须在算法输入中完整列出，不能使用未计数的“所有公式”黑盒。

### 3.2 自适应轨道压缩伪代码

```text
AdaptiveOrbitCoset(S):
    S <- NormalizeState(S)
    if ImmediateInvariantReject(S):
        return EMPTY
    if ExactTerminal(S):
        return ExactVerifyAndGenerateCoset(S)

    T <- SupportTests(S, b)
    P <- EvaluateTestPartition(T, S)

    if P has a separating fiber family:
        children <- ExactCosetFibers(S, P)
        result <- EMPTY_COSSET_UNION
        for C in children:
            child <- AdaptiveOrbitCoset(C)
            result <- ExactCosetUnion(result,
                                      LiftToParent(child, C, S))
        return result

    Q <- QuotientByAllEqualTestSignatures(S, T)
    if Q is smaller and KernelType(Q) is certified affine, abelian,
       nilpotent, or another completely solved class:
        q_answer <- SolveCertifiedQuotient(Q)
        return LiftCertifiedCoset(q_answer, S)

    if EntropyTransferCertificate(S, T) is present:
        children <- TransferResidualToSmallerStates(S, T)
        result <- EMPTY_COSSET_UNION
        for C in children:
            child <- AdaptiveOrbitCoset(C)
            result <- ExactCosetUnion(result,
                                      LiftToParent(child, C, S))
        return result

    return UNRESOLVED
```

`ExactCosetFibers` 必须返回不交完整陪集，`LiftToParent` 必须运输代表、源侧生成元、核和目标扭曲。`UNRESOLVED` 明确表示候选框架尚未成为一般算法。

### 3.3 声音性定理

若 `AdaptiveOrbitCoset` 返回非空陪集，则每个返回代表通过 `ExactVerifyAndGenerateCoset` 或一个已证明的完整陪集提升接口核验了全部原始关系。`ImmediateInvariantReject` 只使用图同构保持的不变量。`ExactCosetFibers` 的后继是父候选集的不交并，归纳地，所有递归返回都属于父状态的精确扩展集合。`ExactCosetUnion` 只合并已经证明穷尽同一父问题的陪集。

因此该程序具有以下声音性。

\[
\text{返回的每个映射都是图同构，且不会丢失已覆盖分支中的任何映射。}
\]

这不是完备性。若所有测试都碰撞且没有已认证的商，程序会返回 `UNRESOLVED`。

## 4. 目标级复杂度的条件性证明

假设存在以下 `EntropyTransfer` 引理。

> 对任意未解决状态 `S`，要么 `SupportTests` 产生一个不交分支族，使每个分支的势能至少下降 `Ω(log n/(log log n))`，且分支总数为 `exp(O(b log n))`，要么在 `exp(o((log n)^2))` 位时间内构造一个严格更小的关系商，并返回完整核提升。

再假设所有认证商属于可在相同预算内求解的类，且递归势能的每次下降至少为一个固定单位。令 `x=log(n+2)`。单层测试费用满足

\[
\log C(x)=O(bx+ b\log b)=
O\left(\frac{x^2}{(\log x)^2}\right)=o(x^2).
\]

若每条递归路径的势能总下降至多 `O(x)` 次，几何收缩和不交分支权重给出

\[
\log T(x)=o(x^2).
\]

这证明 `EntropyTransfer` 一旦成立，`AdaptiveOrbitCoset` 就达到目标复杂度并返回完整陪集。

## 5. 新框架仍缺少的定理

`EntropyTransfer` 不是已知结论。它必须同时处理以下三个压力族。

1. **CFI 族。** 所有支持不超过 `b` 的测试可能相同，但全局奇偶核不同。引理必须提供超出有限支持的全局传输，而不能把 CFI 误判为已解决。
2. **强正则族。** 低阶谱、邻接代数和有限矩标签可能相同。引理必须恢复坐标或给出严格的高阶商。
3. **非阿贝尔自然作用。** `K=Sym(m)` 和残余为任意图邻接关系时，引理就是一般 GI 的完整陪集算法。

因此 `AdaptiveOrbitCoset` 的新内容是把所有缺失步骤合并为一个明确的熵传输命题，并给出可直接接入现有群递归的伪代码。它尚未证明这个命题。

## 6. 为什么常见替代不能绕过统一障碍

- 把 `SupportTests` 扩展到所有支持大小会使模板数量或模式计算达到全轨道规模。
- 把残余替换成一个电路只压缩表示。比较两个电路和从中恢复变量置换仍需要新的确定性算法。
- 把商改成 Sylow 链会遇到非正规共轭，且 `Sym(m)` 的自然商仍然存在。
- 把结果写成 LP/SDP 可行性只给出分数局部证书。强制积分会重新枚举置换。
- 把牌组扩大到完备规模会触及全子图向量或图重构问题。

## 7. 阶段判断

前六阶段的共性可以归结为“紧凑性”和“完备性”不能同时得到。第七阶段提出的 `AdaptiveOrbitCoset` 满足声音性和条件性目标复杂度，并严格公开唯一缺失的 `EntropyTransfer` 引理。该引理覆盖一般 GI 的核心特例，因此当前不能把候选框架提交为已经解决的一般图同构算法。
