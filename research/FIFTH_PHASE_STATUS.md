# 第五阶段结果

## 目标

本阶段继续寻找对每个输入成立的确定性算法，目标是

\[
\exp\!\left(o((\log n)^2)\right)
\]

并要求返回完整同构陪集和自同构群生成元。

## Max 强度路线

### 交换矩与全局权重

`research/max_global_certificate.md` 给出 `ExchangeableMomentCertificate`。经过独立审计，证书改为加权矩阶 `wt(a)=∑j a_j≤D`，从而显式支持至多 `D` 个顶点。只计算前 `D` 个特征多项式系数，因此可达到

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

声音性有完整证明。完整 Reynolds 轨道证书确实完备，但直接需要 `n!` 项。低阶矩的完备性没有证明，且强正则图和有界支持 CFI 对会产生碰撞。

### 同态计数

`research/max_homomorphism.md` 给出 `HomSketch` 和 `PinnedHomSketch`。有限版 Lovász 计数在取全体测试图时完备，但全体测试图的数量和完整陪集拼接超出目标。截断到小测试图后保持目标预算，却失去完备性。

### 上同调和 Sylow 局部链

`research/max_cfi_module.md` 与 `research/max_sylow_route.md` 给出 `AbelianLift`、`NilpotentLift`、`SylowBatchCoset` 和 `AffineFactorCertificate`。它们能在已识别的阿贝尔或幂零核上用线性代数返回完整陪集。对平凡核和非阿贝尔商

\[
K=1,\qquad Q=\operatorname{Sym}(m),
\]

问题直接退化为一般图同构。Sylow 子群的非正规共轭也会产生 `\exp(\Theta(m\log m))` 的直接分支。

### 重构牌组

`research/max_reconstruction.md` 给出小诱导子图、边删除和顶点删除牌组的完整伪代码。小牌组受 CFI 局部等价击穿，大牌组恢复到 `\exp(\Theta((\log n)^2))` 规模，顶点删除牌组还涉及未解决的图重构问题。`DeckStitch` 需要一个新的完整陪集拼接定理。

### LP、SDP 与关联方案

`research/max_polyhedral.md` 给出部分双射 LP、Sherali–Adams 精化和不可行性拒绝的完整程序。分数可行点在 CFI、强正则和 Johnson 结构中仍然存在。若强制所有局部变量积分，分支数退化到指数级。

## 统一缺口

这些路线都遇到同一个二选一接口。

1. 构造大小为 `exp(o((log n)^2))` 的完备置换不变量，并能恢复完整同构陪集。
2. 证明非阿贝尔商上的任意残余可以通过一个次平方对数的 transfer 定理批量求解。

目前没有证明任何一个接口。特别是报告只把 CFI 用于有界支持或特定证书族的碰撞证明，没有把它夸大为任意秩逻辑的下界。

## 阶段结论

第五阶段增加了多个可执行的声音算法和完整但过大的基准算法，精确定位了非阿贝尔商和高支持完整性缺口。尚未得到一般图同构的逐输入 `\exp(o((\log n)^2))` 算法或多项式算法。
