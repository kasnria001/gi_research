# Max 强度路线：交换权重的全局特征多项式证书

## 摘要

本报告尝试把随机个别化改成一个严格置换不变的全局证书。对图的邻接矩阵 `A`，给每个顶点一个独立交换权重 `X_i`，再取

\[
p_G(z,X)=\det(zI-A-\operatorname{diag}(X)).
\]

对系数做交换分布的所有矩，得到一个不依赖顶点编号的证书。有限阶矩可以在

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
\]

的预算内计算，并且对同构图完全声音。完整矩序列在形式上等价于对称群轨道的 Reynolds 平均，因此可以分离轨道，但直接计算需要指数级支持或完整轨道展开。没有证明一个次平方对数阶数的矩完备性定理。

## 1. 交换权重证书

令 `c_j(G,X)` 表示 `p_G(z,X)` 中 `z^{n-j}` 的系数。取一个有限交换权重分布，例如 `X_i` 独立均匀取自 `F_q`。对多重指标 `a=(a_1,...,a_r)` 定义

\[
M_a(G)=\mathbb E\left[\prod_{j=1}^r c_j(G,X)^{a_j}\right].
\]

定义加权矩阶 `wt(a)=sum(j*a[j] for j=1,...,D)`，只保留 `wt(a)≤D` 的指标，并把所有系数写成有限域或整数的规范编码。

```text
ExchangeableMomentCertificate(G, D, q):
    A <- adjacency matrix of G
    # Coefficients of det(z I - A - diag(X)) are symbolic polynomials.
    C <- first D nonconstant coefficients of
         CharacteristicCoefficientDAG(A, X_1,...,X_n)
    Cert <- empty map
    for every nonnegative a=(a_1,...,a_D) satisfying wt(a) <= D:
            Q <- Product_j C[j]^(a[j])
            # Expand only by equality patterns of the variables X_i.
            # The weighted degree bounds the active support by D.
            Cert[a] <- ExchangeableExpectation(Q, q)
    return CanonicalSort(Cert)

ExchangeableMomentGI(G,H,D,q):
    if |V(G)| != |V(H)|: return EMPTY
    if ExchangeableMomentCertificate(G,D,q) !=
       ExchangeableMomentCertificate(H,D,q):
        return EMPTY
    return CONDITIONAL_EXACT_LIFT(G,H)
```

`CharacteristicCoefficientDAG` 使用 Berkowitz 型行列式电路。这里明确只使用前 `D` 个特征多项式系数，并把加权矩阶限制为 `D`。因为 `c_j` 的变量总次数至多为 `j`，每个矩项最多涉及 `s(D)≤D` 个活动顶点。`ExchangeableExpectation` 不枚举顶点标签，只枚举当前展开项中的变量相等模式，再用等价类的大小乘权重。

## 2. 声音性

若 `φ:G→H` 是同构，令 `P_φ` 是对应置换矩阵。交换权重分布满足

\[
P_φ\operatorname{diag}(X)P_φ^{-1}
=\operatorname{diag}(X\circ φ^{-1}).
\]

因此

\[
p_H(z,X\circ φ)=p_G(z,X).
\]

`X` 的联合分布在坐标置换下不变，所有有限阶矩相等。该证书不会把同构图拒绝。若在证书相等后枚举一个完整候选陪集并逐项核验，返回的每个代表仍然是实际同构。

## 3. 次平方对数预算

取低系数和加权低矩阶

\[
D=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

行列式系数 `c_j` 只取 `j≤D`。对满足 `wt(a)≤D` 的项，所有活跃指标显式保留至多 `s(D)=D` 个位置。因而

\[
\log Bell(s(D))=O(D\log D),
\]

而每个支持模式的图计算和有限域运算是 `n^{O(D)}`。保守的显式枚举上界为

\[
\exp\!\left(O(D\log n+D\log D)\right)
=\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

该项是 `exp(o((log n)^2))`。模板必须以 DAG 表示，不能把“所有多项式项”作为未计数黑盒。

## 4. 完整 Reynolds 证书

把 `p_G(z,X)` 看成顶点变量上的多项式。完整轨道平均为

\[
\mathcal R_G(z,X)=\sum_{\pi\in S_n}p_G(z,X_\pi).
\]

更强的轨道多项式是

\[
\mathcal O_G(t,z,X)=\prod_{\pi\in S_n}
\bigl(t-p_G(z,X_\pi)\bigr).
\]

若把边变量一并加入 `p_G`，则完整轨道多项式相等当且仅当两个图处于同一顶点置换轨道。证明是每个轨道项被保留，系数域可用形式化独立变量避免碰撞。它还能恢复完整自同构陪集。

直接伪代码需要遍历 `n!` 个置换。

```text
FullReynoldsOrbit(G):
    P <- determinant circuit with vertex and edge variables
    O <- 0
    for pi in Sym(V(G)):
        O <- O + Substitute(P, pi)
    return O
```

因此完整证书的直接位复杂度至少为 `exp(Theta(n log n))`。有限阶交换矩只是 Reynolds 证书的低阶投影。

## 5. 完备性缺口

要得到目标算法，必须证明以下新命题。

> **低阶交换矩完备性命题。** 存在 `D=o(log n)`，使所有非同构 `n` 点图的交换权重特征多项式矩在加权阶 `wt(a)≤D` 时必然不同，并且相等证书可以返回完整自同构陪集。

目前没有该命题。固定支持的矩展开为有限顶点模式计数。若每个矩项最多使用 `s(D)=o(n)` 个顶点，则 CFI 图族可以选择足够大的基图，使所有这些模式和由它们构造的有限秩标签相同。于是有限阶交换矩会碰撞。该论证只针对有界支持矩族，不声称所有可能的秩逻辑都被 CFI 排除。

强正则图提供另一个压力测试。邻接特征多项式、所有低阶迹和许多主子式矩可以完全相同。若要证明低阶交换矩分离它们，必须给出新的全局恢复定理，而不是使用谱或有限邻接代数维数。

## 6. 条件性算法接口

```text
CompleteExchangeableGI(G,H):
    D <- ceil(log(n+2)/(log log(n+3))^2)
    cG <- ExchangeableMomentCertificate(G,D,q(n))
    cH <- ExchangeableMomentCertificate(H,D,q(n))
    if cG != cH: return EMPTY
    R <- GlobalMomentLift(cG,cH)
    return ExactVerifyAndGenerateCoset(R,G,H)
```

若 `GlobalMomentLift` 能在同一预算内从相等的证书中返回所有候选陪集，并且低阶交换矩完备，则整个程序满足目标。当前这两个命题仍未证明。把 `GlobalMomentLift` 作为黑盒会把原始 GI 难题隐藏在证书恢复步骤中。

## 7. 结论

交换权重路线提供了一个新的、确定性、等变且次平方对数预算的声音证书。它把“随机个别化”精确改写成 Reynolds 不变量问题，同时把完整性缺口定位为低阶矩是否能恢复顶点置换。完整 Reynolds 证书是完备的但需要全排列，低阶证书有预算但受到 CFI 和强正则图的碰撞。因此本报告没有声称得到一般图同构算法。
