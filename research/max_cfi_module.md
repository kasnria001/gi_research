# 第五阶段：CFI、群扩张与非阿贝尔商的统一审查

## 目标

本报告尝试把 CFI 的线性奇偶核、一般群作用和 Johnson/交错残余放进同一个群扩张与非阿贝尔上同调框架。重点是判断这个框架能否在逐输入条件下达到

\[
\exp\!\left(o((\log n)^2)\right)
\]

的最坏位复杂度。

结论是，阿贝尔核可以完整地用仿射线性系统处理，有限幂零核可以沿中心列逐层处理。这给出一个严格的新分支和完整陪集提升定理。非阿贝尔交错商仍然保留一般图同构的核心难点。这个结论比“CFI 可以线性化”更精确，因为它明确指出线性化只作用于群扩张的核。

## 1. 群扩张模型

设当前残余约束由一个忠实置换群 `E` 作用在有限位置集 `Ω` 上。给定一个正规子群 `K` 和商群 `Q`，写成

\[
1\longrightarrow K\longrightarrow E\stackrel{\rho}{\longrightarrow}Q\longrightarrow1.
\]

源和目标两侧分别有 `E_X,E_Y`，以及一个候选商作用识别

\[
\varphi:Q_X\to Q_Y.
\]

选择集合截面 `s_X:Q_X→E_X` 和 `s_Y:Q_Y→E_Y`。当 `K` 是 `\mathbb F_p`-向量空间时，任意固定商代表的两个提升之差可写成一个向量 `z∈K`。约束的保持条件在 `z` 上是仿射线性的。

这正是二进制 CFI 云的抽象形式。云翻转变量是 `K` 的坐标，跨云边条件是线性方程，云奇偶条件是额外的线性方程。

## 2. 阿贝尔核的完整伪代码

下面的接口不把线性系统当作黑盒。`ConstraintRows` 返回每个已检查关系在核坐标上的系数行和右端项。系数由置换作用、截面乘法和当前残余表逐项计算。

```text
AbelianLift(E_X, E_Y, K_X, K_Y, phi, source_target_constraints):
    choose explicit F_p-bases of K_X and K_Y
    identify K_X with K_Y through the transported Q-module structure
    choose deterministic set-theoretic sections s_X and s_Y

    # quotient representative is fixed by phi
    M <- empty matrix over F_p
    b <- empty vector over F_p
    for each constraint c in source_target_constraints:
        (row, rhs) <- ConstraintRows(c, s_X, s_Y, phi)
        append row to M
        append rhs to b

    (ok, z0, basisK) <- GaussianAffineSolve(M, b)
    if not ok:
        return EMPTY

    representative <- ComposeKernelWithSections(z0, s_X, s_Y, phi)
    generators <- []
    for q_generator in generators_of_Q_X:
        choose a lifted quotient generator in E_X
        solve the transported affine system for one compatible lift
        if no lift exists:
            return EMPTY
        append the lifted generator to generators
    for v in basisK:
        append KernelPermutation(v) to generators
    return [representative, ReduceGenerators(generators)]
```

`ConstraintRows` is finite and explicit. For a relation-table constraint it scans each affected position, computes the kernel action on that position, and writes one row. In the regular representation, a row has at most the support of the corresponding relation constraint. No enumeration of `|K|` is used.

### 2.1 允许不唯一截面

不同截面会把 `z` 替换为一个可计算的仿射坐标变换。线性系统的可解性和核维数不变，返回的物理陪集也不变。实现中可以用字典序高斯消元选择截面和自由变量顺序，从而得到确定性位算法。

## 3. 正确性定理

### 定理 3.1

假设 `K_X,K_Y` 是已知的有限阿贝尔正规子群，商映射 `φ` 已固定，且 `ConstraintRows` 对所有父约束给出精确的核坐标方程。`AbelianLift` 返回空集，当且仅当不存在保持全部约束的提升。非空时返回一个代表和源侧完整自同构群生成元，生成全部可行提升陪集。

### 证明

固定商代表后，任意两个提升之商属于 `K`。因为 `K` 阿贝尔，核作用在约束坐标上的差异是模块作用加上一个常量项。因此每条约束都等价于一行仿射方程，全部约束等价于 `Mz=b`。

若系统无解，不存在可行提升。若系统有特解 `z_0`，任意解为

\[
z=z_0+u,\qquad u\in\ker M.
\]

高斯消元返回 `ker M` 的一组基。每个基向量都给出一个物理核置换，且这些置换生成整个齐次核。商群的每个源自同构生成元若可提升，任意两个提升之商都落在齐次核中。因此商生成元的提升加上核基生成元生成全部源自同构群。代表乘以这个群正好等于全部可行提升。证毕。

### 3.2 复杂度

若核维数为 `r`，约束行数和每行显式长度分别为 `m_c,s_c`，高斯消元需要

\[
O(m_c r^2+r^3)
\]

个有限域运算，乘以多项式位长。关系扫描和物理映射回填也是输入规模的多项式。这个分支对 `|K|=p^r` 不作指数枚举。

## 4. 幂零核的中心列提升

若 `K` 不是阿贝尔但有已知中心列

\[
1=K_{c+1}\triangleleft K_c\triangleleft\cdots\triangleleft K_0=K,
\qquad K_i/K_{i+1}\text{ abelian},
\]

可以从下到上重复 `AbelianLift`。第 `i` 层的右端项包含已经求出的低层坐标，但仍是该层商模块上的仿射常量。每层返回一份完整陪集并保留核生成元。

```text
NilpotentLift(E_X, E_Y, central_series, quotient_map, constraints):
    current_constraints <- constraints
    answer <- quotient_map
    for i from c down to 0:
        layer <- central_series[i] / central_series[i+1]
        C <- AbelianLift(layer actions, current_constraints)
        if C = EMPTY:
            return EMPTY
        answer <- LiftRepresentativeAndGenerators(answer, C)
        current_constraints <- SubstituteSolvedLayer(current_constraints, C)
    return answer
```

归纳证明和阿贝尔层证明相同。每次层提升精确保留低层已经满足的约束，新的自由核由该层齐次解空间给出。若中心列长度和每层维数总和为多项式，整个计算仍为多项式位时间。

这覆盖了二进制 CFI 云、许多有限 `p`-群扭转以及可显式给出中心列的群扩张。

## 5. 非阿贝尔商的严格边界

令

\[
Q=\operatorname{Alt}(m)\quad\text{或}\quad \operatorname{Sym}(m)
\]

自然作用在 `m` 个原子上，残余约束是一个任意二元关系 `R⊆[m]^2`。取核 `K=1`，则群扩张退化为

\[
1\to1\to Q\to Q\to1.
\]

此时所有上同调群和所有核线性方程都为空，`AbelianLift` 的全部工作是验证一个已经给定的商置换。可是

\[
R_X\cong_Q R_Y
\quad\Longleftrightarrow\quad
X\cong Y.
\]

对 `Sym(m)` 这是原始图同构。对 `Alt(m)` 只需把一个 `Sym(m)` 同构按奇偶分成至多两类，因此判定难度相同。这给出一个精确的退化实例。任何声称“把全部 CFI 奇偶都放入同调后即可解决一般 GI”的证明，必须另外解决这个平凡核、非阿贝尔商的特例。

## 6. Johnson 作用与二元残余

若 `Q=Alt(m)` 作用在

\[
\Omega_t=\binom{[m]}t,
\]

一元残余 `x(S)` 是 `t`-均匀超图，可以使用均衡关联编码。一般字符串递归出现的残余是

\[
A(S,T),\qquad S,T\in\Omega_t.
\]

这自然是两个 `t`-集的二元关系，视为有颜色的 `2t`-元关系后，均衡编码的辅助坐标数约为 `m^t`，与 `|\Omega_t|` 同阶。它没有给出严格的活动域缩减。

有限域模块可以处理 `A` 在阿贝尔核上的扭转，但不能把 `Alt(m)` 的排列部分线性化。即便记录全部有限域秩，也只得到商作用上的不变量。要恢复实际原子置换，仍需一个非阿贝尔完整陪集程序。

## 7. 复杂度条件性定理

设当前递归节点的群扩张满足以下条件。

1. 所有非阿贝尔商因子的元素总枚举成本为 `\exp(o((\log N)^2))`。
2. 所有阿贝尔或幂零核具有显式中心列和模块作用。
3. 商代表分支数、约束行数和层数均为 `\exp(o((\log N)^2))`。
4. 每个成功商分支的后继活动域对数规模至少缩小固定比例。

那么 `NilpotentLift` 与现有递归组合后，在该节点返回完整陪集，且节点成本为 `\exp(o((\log N)^2))`。证明是阿贝尔层的高斯消元复杂度、商分支求和和几何收缩的直接组合。

一般图没有第 1 条。`Q=Sym(m),K=1` 已经是一个反例参数族，说明这个条件性定理没有自动推广到一般输入。

## 8. 结论

群扩张与上同调路线得到两个严格结果。

- CFI 型阿贝尔奇偶核可以在不枚举核元素的情况下完整求解并返回完整陪集。
- 非阿贝尔交错商无法通过核上同调消除。平凡核、自然 `Sym(m)` 商直接包含一般图同构。

因此新的缺失定理不是“更强的线性系统”，而是对非阿贝尔商残余的全局批处理或完备规范化。没有这个定理，不能把该路线提交为用户要求的逐输入 `\exp(o((\log n)^2))` 算法。
