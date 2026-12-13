# 第五阶段：Sylow 链、局部群和精确陪集批处理

## 摘要

本报告尝试用 Sylow 子群、正规子群链、有限域一阶上同调和 Schreier--Sims 生成元链，批量处理一般图同构的剩余陪集问题。路线能给出一个严格的局部算法。只要某个因子上的约束确实是显式的仿射方程，完整陪集可以在多项式时间内返回。对二进制 CFI 云，这个条件退化为已知的奇偶线性系统。

报告也给出失败点的精确定义。Sylow 子群一般不是正规子群。把一个大交错因子替换成 Sylow 局部作用，需要处理指数为 `exp(Theta(n log n))` 的共轭或陪集族。若跳过这些共轭，就会遗漏合法置换。对 `G=Sym(n)`、`x` 为任意图邻接矩阵的特例，未处理部分正是一般图同构。因而 Sylow 链本身没有把目标闭合成 `exp(o((log n)^2))` 算法。

## 1. 精确问题

令 `G <= Sym(Omega)` 由显式生成元给出，`x,y:Omega -> Sigma` 是有限字母表上的两个字符串。目标是返回完整陪集

\[
 C_G(x,y)=\{g\in G:x(g^{-1}\omega)=y(\omega)\text{ 对所有 }\omega\in\Omega\}.
\]

图同构可以用这个接口表示。把两个图放在有色不交并中，允许群是保持两侧颜色的对称群，字符串是邻接关系或其编码。输出必须包含一个代表和源侧自同构群生成元，单独返回一个代表不足以供父递归提升核。

## 2. Sylow 分解接口

对当前群 `H`，先用确定性 Schreier--Sims 得到阶、轨道、稳定子链和一个可计算的组成因子序列。若当前因子是初等阿贝尔群

\[
Q=H/K\cong (\mathbb F_p)^d,
\qquad K\triangleleft H,
\]

选定 Schreier 截面 `s:Q -> H`。任意候选元可以唯一写成 `s(q)k`。若约束在 `q` 上是仿射的，就可以一次线性求解，而不枚举 `p^d` 个商元。

### 2.1 仿射因子证书

`AffineFactorCertificate(H,K,s,x,y)` 只在下列条件逐项通过时返回系数表。

1. `Q` 的坐标基和每个坐标的截面提升已经由 Schreier 表显式给出。
2. 对每个 `omega`，`s(q)^(-1) omega` 可以在当前 `K`-轨道记录中表示为一个固定位置和 `q` 的仿射坐标。
3. `x` 和 `y` 的字母相等条件可以写成有限个方程
   `a_i dot q = b_i`，其中系数来自 `F_p`，而不是一个未枚举的查找表。
4. 所有 `K`-核约束已经递归求解，且核的提升数据被保留。

证书失败时不能把一个必要条件当成完整条件。程序必须转入精确枚举或返回 `UNRESOLVED`。

## 3. 完整候选伪代码

下面的过程对每个已知的正规因子保持完整陪集。`EnumerateQuotient` 是安全但可能昂贵的后备分支。`AffineSolve` 只在证书证明等价性时使用。

```text
SylowBatchCoset(H, K, section, x, y):
    # K normal in H and Q = H/K is represented by explicit generators
    if not IsNormal(K, H):
        return UNRESOLVED

    Q <- QuotientPresentation(H, K, section)
    if Q is elementary abelian of prime p:
        cert <- AffineFactorCertificate(H, K, section, x, y)
        if cert.success:
            L <- BuildAffineSystem(cert)
            [consistent, q0, basis] <- GaussianKernel(L)
            if not consistent:
                return EMPTY
            answers <- EMPTY_COSSET_UNION
            for q in AffineSpan(q0, basis):
                # This loop is symbolic in the intended branch.  It is
                # replaced by a quotient-coset record, not by enumeration.
                child_x <- PullBackTarget(section(q), x, y)
                C <- ExactKernelCoset(K, child_x, y)
                add LiftAndCompose(section(q), C) to answers
            return SymbolicAffineCoset(answers, basis)

    if IsSmallQuotient(Q):
        answers <- EMPTY_COSSET_UNION
        for q in EnumerateQuotient(Q):
            h <- section(q)
            C <- ExactKernelCoset(K, h.x, y)
            add LiftAndCompose(h, C) to answers
        return ReduceCoset(answers)

    # A Sylow branch is only a local subroutine.  It is exact only after
    # every conjugate factor and its transfer maps have been covered.
    p <- ChoosePrimeDividing(|Q|)
    P <- ConstructSylowSubgroup(Q, p)
    N <- Normalizer(Q, P)
    if N = Q:
        return SylowNormalizerBatch(Q, P, section, x, y)
    return UNRESOLVED

SylowNormalizerBatch(Q, P, section, x, y):
    # This branch is valid only if the normalizer action is itself supplied
    # with a complete affine or small-quotient certificate.
    cert <- AffineFactorCertificate(Q, P, section, x, y)
    if cert.success:
        return SolveCertifiedNormalizer(cert)
    if IsSmallQuotient(Q/P):
        return EnumerateAndLift(Q/P, P, section, x, y)
    return UNRESOLVED
```

`AffineSpan` in the pseudocode is a symbolic coset object. It must not be expanded into all `p^{dim(kernel)}` vectors. `ExactKernelCoset` recursively returns a representative and complete kernel generators. `ReduceCoset` merges branches only after their union is known to cover the same parent coset.

For a complete decision procedure one may replace every `UNRESOLVED` with `EnumerateAllGroup(H,x,y)`. That makes the procedure exact but destroys the desired bound. The unresolved branch is therefore explicit and cannot be hidden as an oracle.

## 4. 仿射分支的正确性

### 引理 4.1

假设 `AffineFactorCertificate` 的四个条件成立，且 `ExactKernelCoset` 返回完整核陪集。`SylowBatchCoset` 的仿射分支返回的候选集合恰好是 `C_H(x,y)`。

### 证明

因为 `K` 正规，任意 `h\in H` 唯一写成 `s(q)k`。证书条件 2 和 3 说明，对每个 `omega`，等式

\[
x(h^{-1}\omega)=y(\omega)
\]

等价于证书系统中的某一组仿射方程与核内字符串约束。高斯消元返回所有满足商方程的仿射陪集 `q_0+U`，没有删去任何解。对每个符号商元，`ExactKernelCoset` 返回所有满足剩余核约束的 `k`，并通过截面提升回到 `H`。因此合并结果包含且只包含 `C_H(x,y)`。核基和商方向的提升生成元给出完整源侧稳定子。证毕。

### 引理 4.2

若 `AffineFactorCertificate` 失败，直接执行 `EnumerateQuotient` 并递归核子问题仍然保持正确性。

### 证明

这是正规商的陪集分解。每个 `h\in H` 属于且只属于一个 `s(q)K`。对所有 `q` 检查完整核陪集，合并后得到全部解。该证明不使用仿射假设，但运行时间包含 `|Q|`。证毕。

## 5. 位复杂度

设 `m=|Omega|`，生成元总长度为 `L`。Schreier--Sims、轨道、成员测试、正规性验证和有限域高斯消元在显式置换表示下都使用 `poly(L,m)` 位操作。若所有因子都满足仿射证书，线性系统的规模至多为 `poly(m,L)`，总时间为

\[
poly(L,m)
\]

乘以递归层数。若只允许 `k=O(log m/loglog m)` 个非平凡仿射层，仍为

\[
\exp\!\left(O\!\left(\frac{(\log m)^2}{\log\log m}\right)\right).
\]

若某个商因子不能仿射化，精确后备分支的成本为

\[
|Q|\cdot T_K(m,L)\cdot poly(m,L),
\]

其中 `T_K` 是核子问题成本。对 `Q=Alt(r)` 或 `Sym(r)`，没有一个输入无关的多项式上界。若直接枚举一个 Sylow `p` 子群的全部共轭或所有 `Q/P` 陪集，则至少可能支付

\[
\frac{|Q|}{|P|}.
\]

当 `Q=Sym(r)`、`p=2` 时，`|P|=2^{v_2(r!)}` 且 `v_2(r!)<r`，所以

\[
\frac{|Q|}{|P|}
  > \frac{r!}{2^r}
  =\exp(\Theta(r\log r)).
\]

这远大于 `\exp(o((\log n)^2))`，除非 `r` 被一个很小的函数限制。用生成元代替元素列表只压缩表示，不能删除未处理的共轭作用。

## 6. 上同调解释

当核 `K` 是一个已知的初等阿贝尔模块 `V` 时，两个截面提升的差是一个一阶 1-cocycle。跨边或云约束给出

\[
z(gh)=z(g)+g\cdot z(h),
\]

以及若干线性观测 `ell_i(z)=b_i`。解空间是一个仿射子空间，齐次解是 `Z^1(G,V)` 的子空间，规范变化对应 coboundary `B^1(G,V)`。这正是二进制 CFI 分支可以在多项式时间求解的原因。

但是一般图的残余不是一个已知模块上的线性 cocycle。`Alt(r)` 在自然置换坐标上作用，关系 `A(S,T)` 产生任意布尔观测。把它强行写成 `F_p` 线性方程会丢失排列约束。若允许一维坐标的指示变量，约束中出现乘积和互异性条件，系统的支持规模回到原始图同构问题。

## 7. 压力测试

### CFI 图

在云分解已由共同邻居证书恢复时，`p=2` 的 `AffineFactorCertificate` 成功，方程正是边扭转和云奇偶的线性系统，因而本路线给出多项式完整陪集。若云分解失败，不能假定存在坐标模块。把全部二元关系局部化为 `F_2` 方程缺少证明，程序必须返回 `UNRESOLVED` 或进入指数后备。

### 强正则图

Shrikhande 图和 `4x4` 车图共享参数 `(16,6,2,2)`、谱和低阶邻接代数。它们的 Sylow 局部阶、轨道长度和低阶转移计数不产生一个强制的仿射坐标。仿射证书因而不能被“谱标签相同”替换。若程序只保留这些标签，会错误接受非同构对。

### Johnson 作用

在 `Omega_t=binom([r],t)` 上，Sylow 子群的轨道通常不是仿射空间，二元残余 `A(S,T)` 也不是一阶 cocycle。即便 `p=2`，Sylow 轨道大小和交集模式不能恢复一个全局 `F_2` 坐标。对 `t=1`、`Q=Sym(r)`，问题直接退化为任意 `r` 点图同构。

### 大自同构图与刚性图

完全图和空图说明巨大群本身不构成困难，仿射证书可能在颜色常量分支中立刻合并。Frucht 图则说明 1-WL 单胞不能提供坐标；其自同构群虽小，寻找跨图映射仍不能由局部 Sylow 标签自动完成。算法必须覆盖两类情况。

## 8. 可证明的条件性定理

若存在一个输入无关的覆盖定理，保证每个一般图残余都能在至多 `O(log n/loglog n)` 层正规因子中满足 `AffineFactorCertificate`，或每个非仿射因子都能由一个总大小 `exp(o((log n)^2))` 的完整批处理器处理，则将 `SylowBatchCoset` 接入主递归可得到目标复杂度。

证明只需把每个仿射层的高斯消元计入多项式因子，把非仿射批处理器的对数成本记为 `o((log n)^2)`，再用现有严格收缩势函数求和。当前没有这个覆盖定理。对 `Sym(r)` 的自然作用，它已经包含一般 GI 特例，因此该命题不能由普通 Sylow 理论直接推出。

## 9. 结论

Sylow 和局部群路线给出了一个可执行的完整陪集接口，以及一个能严格处理 CFI 线性核的多项式分支。其最重要的新增结论是，真正的瓶颈不是求 Sylow 子群本身，而是把非正规的局部子群信息拼成整个 `Alt(r)` 或 `Sym(r)` 作用的完整陪集。若不处理所有共轭或证明新的全局 transfer 定理，复杂度至少包含 `exp(Theta(r log r))` 的可能成本。

因此本路线推进了障碍的精确化，但尚未得到一般图 `exp(o((log n)^2))` 算法，也没有把条件性接口写成无条件定理。
