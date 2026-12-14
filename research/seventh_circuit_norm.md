# 第七阶段：轨道范数的电路压缩审查

## 目标

本报告尝试把完整对称群轨道范数压缩成一个小算术电路，从而避免显式枚举 `n!` 个顶点置换。输入是两个 `n` 点简单图，要求输出逐输入正确的同构判定和完整同构陪集，目标位复杂度为

\[
\exp\!\left(o((\log n)^2)\right).
\]

结论是轨道范数提供了严格完备对象，但目前没有证明其存在目标大小的可比较电路。稳定子链、矩递推、分块结果式和低支持电路都会分别回到已知障碍。

## 1. 完备轨道范数

令 `A_G` 是图 `G` 的邻接矩阵。为每个有序顶点对引入独立变量 `Y[i,j]`，定义

\[
f_G(Y)=\sum_{i,j} A_G[i,j]Y[i,j].
\]

对 `π∈S_n`，令 `π·Y` 同时置换两个指标。定义

\[
N_G(z,Y)=\prod_{\pi\in S_n}\bigl(z-f_G(\pi\cdot Y)\bigr).
\]

### 定理 1

\[
N_G=N_H
\quad\Longleftrightarrow\quad
G\cong H.
\]

若 `φ:G→H` 是同构，因子由 `π↦φ^{-1}π` 双射。反过来，整数多项式环是唯一分解整环。范数相等时，`G` 的某个线性因子必须等于 `H` 的某个线性因子。比较 `Y[i,j]` 的系数即可得到顶点置换 `σ^{-1}π`，并验证其保持邻接关系。因子重数还保留了完整自同构陪集的大小信息。

该定理给出了完备基准对象。它没有给出可接受的构造复杂度。

## 2. 稳定子链的精确伪代码

设 `S_i` 是固定前 `i` 个位置的稳定子。一个直接的范数递推如下。

```text
OrbitNormChain(f, n):
    if n = 0:
        return z - f

    # T_i sends the last free position to i.
    g <- 1
    for i in {1,...,n}:
        g <- g * (z - ApplyRepresentative(T_i, f))

    # The coefficients of g still carry the action of S_{n-1}.
    return OrbitNormChainUnderStabilizer(g, n-1)

OrbitNormChainUnderStabilizer(g, i):
    if i = 0:
        return g
    h <- 1
    for each coset representative T of S_{i-1} in S_i:
        h <- h * ApplyRepresentative(T, g)
    return OrbitNormChainUnderStabilizer(h, i-1)
```

每一层的乘积等式在形式上是正确的，最终结果等于 `N_G`。但如果 `OrbitNormChainUnderStabilizer` 是普通算术电路，递归叶子与 `S_n` 的元素一一对应，叶子数为 `n!`。如果把稳定子范数作为一个特殊门，则该门已经封装了目标问题，复杂度证明缺少其实现。

## 3. 结果式和幂和展开

形式上有

\[
\log N_G(z,Y)=n!\log z-
\sum_{r\ge1}\frac{1}{r z^r}
\sum_{\pi\in S_n} f_G(\pi\cdot Y)^r.
\]

第 `r` 项是轨道上的 `r` 阶幂和。展开后，每个项对应 `r` 条有向边以及它们的顶点相等模式。由此得到一个显式的截断程序。

```text
TruncatedOrbitMoments(G, D):
    A <- adjacency matrix of G
    M <- empty canonical map
    for r in {1,...,D}:
        for every equality pattern P on r directed edge slots:
            # P identifies endpoint variables and leaves at most 2r vertices.
            value <- CountInjectivePattern(G, P)
            M[(r,P)] <- value
    return M

TruncatedNormGI(G,H,D):
    MG <- TruncatedOrbitMoments(G,D)
    MH <- TruncatedOrbitMoments(H,D)
    if MG != MH:
        return EMPTY
    return CONDITIONAL_LIFT
```

当 `D=O(log n/(loglog n)^2)` 时，模式数量和每个模式的计算都可控制在 `exp(o((log n)^2))`。声音性来自轨道置换不变性。完整性缺失，因为只保留低阶系数。将 `D` 提高到 `Θ(n)` 才能恢复完整范数的所有幂和，而模式数量和支持规模不再满足目标预算。这个程序与低支持同态计数、有限张量闭包和交换矩证书具有相同边界。

## 4. 分块结果式的尝试

可以把顶点集合切成 `U∪W`，把 `f_G` 写成内部项和跨块项。对 `S_U×S_W` 的双陪集逐层做结果式，得到

```text
BlockNorm(G, U, W):
    compute the complete norm of the U-internal part
    compute the complete norm of the W-internal part
    for every surviving pair of internal factors:
        compute the norm of the cross-block linear form
    multiply all compatible factors
```

固定分块的正确性可以由陪集分解证明。复杂度瓶颈是跨块线性形式的双陪集范数。同步匹配二部图编码把任意图 `X` 变成两个颜色类 `L,R`，同步边强制同一置换作用，残余跨边保存 `X` 的全部邻接位。因此一个目标级的 `BlockNorm` 会直接给出一般 GI 的目标级算法。分块并没有消除二元残余。

## 5. 诱导表示和行列式压缩

轨道范数可以形式化为群代数中的范数。设 `V=F[S_n]`，令 `M_f` 是左乘 `z-f` 的线性算子，则

\[
\det(M_f)=\prod_{\pi\in S_n}(z-f(\pi\cdot Y))
\]

在适当的分解域中成立。该行列式的矩阵维数为 `n!`。把 `F[S_n]` 分解为 Young 模块只改变基，所有不可约块的总平方维仍为 `n!`。只保留分拆大小至多 `D` 的块会得到目标预算内的候选证书，但它只保留低支持信息。取全部分拆时块数量为 `p(n)=exp(Theta(sqrt n))`，大于目标。

因此“把全排列范数写成表示论行列式”没有降低最坏维数。需要新的块完备性定理才能继续。

## 6. 算术电路与确定性 PIT

假设存在一个大小为 `S=exp(o((log n)^2))` 的电路 `C_G(z,Y)` 表示 `N_G`。仍需比较 `C_G` 和 `C_H` 是否表示同一个多项式。普通算术电路恒等性测试没有已知的确定性多项式算法。随机评价可给 Monte Carlo 检验，但不满足逐输入确定性要求。

对轨道范数电路，可能利用的结构是稳定子链、同步双指标和置换闭包。当前没有证明这些结构给出大小为 `exp(o((log n)^2))` 的确定性 hitting set。用所有置换评价点会恢复 `n!`，用低阶评价点会恢复第 3 节的截断矩。

即使恒等性测试可做，完整陪集还需要从未标记范数中等变地提取一个线性因子和完整稳定子生成元。因子重复时任意编号选择都会破坏置换等变性。把 `ExtractFactor` 和 `ExtractStabilizer` 作为黑盒会把原始 GI 放回接口。

## 7. 轨道范数路线的统一条件性接口

```text
CompressedNormGI(G,H):
    CG <- CompactOrbitNormCircuit(G)
    CH <- CompactOrbitNormCircuit(H)
    if DeterministicStructuredPIT(CG, CH) = FALSE:
        return EMPTY
    C <- ExtractCompleteLinearFactorCoset(CG, CH)
    if C is not a complete coset:
        return FAIL
    verify every representative and generator on the original graphs
    return C
```

要把该接口变成目标算法，必须同时证明以下三项。

1. `CompactOrbitNormCircuit` 在目标时间内构造且保持完整轨道信息。
2. `DeterministicStructuredPIT` 在同等预算内对该电路族完备。
3. `ExtractCompleteLinearFactorCoset` 返回完整代表和源自同构群生成元。

目前只有完整但 `n!` 规模的范数满足第一项的完备性。低阶压缩满足预算却失去完备性。第二项和第三项也没有一般证明。

## 8. 结论

轨道范数路线提供了一个严格、完备、可验证的基准对象，也提供了目标级复杂度的低阶声音近似。稳定子链、分块结果式、诱导表示和算术电路都没有同时消除 `n!`、高支持信息、确定性 PIT 和完整陪集恢复四个成本。该路线没有得到一般图同构的逐输入 `exp(o((log n)^2))` 算法。
