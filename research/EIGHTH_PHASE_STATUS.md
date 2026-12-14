# 第八阶段：专攻 EntropyTransfer

## 新的目标

在前七阶段的统一框架中，只剩一个核心命题。对任意当前残余状态，算法必须在

\[
\exp(o((\log n)^2))
\]

时间内返回以下之一。

1. 一个完整的不交陪集分支族，并使每个分支的势能下降。
2. 一个严格更小的关系商，并返回全部核提升和目标扭曲。

这个命题被记为 `EntropyTransfer`。

## 已证明的条件性递推

`research/entropy_transfer_proof.md` 给出 `EntropyTransferStep`。若每层支持测试的分支数为

\[
\exp\!\left(O\!\left(\frac{x^2}{\log^2 x}\right)\right),
\qquad x=\log(n+2),
\]

且每次成功传输使 `x` 下降 `Ω(x/log x)`，则

\[
T(x)\leq
\exp\!\left(O\!\left(\frac{x^2}{\log^2 x}\right)\right)
T\!\left(x-Ω\!\left(\frac{x}{\log x}\right)\right)
\]

推出

\[
T(x)=\exp\!\left(O\!\left(\frac{x^2}{\log x}\right)\right)
 =\exp(o(x^2)).
\]

复杂度推导已经完成。缺失内容是对所有输入证明结构性二分。

## 新增反方审计

`research/entropy_counterexamples.md` 证明以下候选二分均不充分。

- 有界支持测试可能在 CFI 对上完全碰撞。
- 删除残余关系会错误合并同步匹配二部图。
- `Sym(m)` 在二元子集上的大基轨道已经包含一般 GI。
- `X\sqcup K_r` 允许任意困难图与任意大的对称因子共存。
- 谱、低阶矩和关联代数摘要在强正则图和扩张器上可能碰撞。

## 集成算法

`research/entropy_integrated_algorithm.md` 把森林、低度数、CFI 仿射、简单谱、低秩跨矩阵和 `AdaptiveOrbitCoset` 合并为一个完整陪集框架。每个已认证分支都有声音性和位复杂度证明。未满足覆盖定理时，程序必须返回 `UNRESOLVED`，否则会把错误拒绝或暴力枚举隐藏进算法。

## 目前最小缺口

需要一个高支持、等变、确定性、可比较并能返回完整陪集的 `RelationResolvingDichotomy`。它必须处理自然 `Sym(m)` 作用下的任意邻接关系。这个特例等价于一般图同构，因此当前阶段还没有得到目标算法。
