# 固定点逻辑、可定义分解与关系解析路线

## 结论摘要

本文把有限模型论路线写成一个可执行的、逐输入的证书算法。算法使用显式的公式族，支持计数、膨胀固定点和有限域秩原子。它可以在两种条件下安全返回结果。公式标签不同时返回非同构，或者找到可验证的可定义商、完整纤维提升及递归结果，或者找到关系解析组并枚举其像。所有返回的正结果都保留完整同构陪集和源自同构群生成元。

这一框架的复杂度可以严格审计。若公式的最大变量数、固定点嵌套深度和解析组长度分别为常数，且商每次缩小到固定比例，位时间是多项式。若解析组长度取
\[
 t(n)=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil,
\]
则显式枚举分支的成本为
\[
 \exp\!\left(O\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

完备性需要一个新的分解命题。固定点逻辑在无序结构上没有已知的全局规范化定理。CFI 图族排除了固定变量计数类型的完备性，强正则图排除了依赖低阶相干配置、谱和邻接代数的完备性。有限域秩可以恢复部分 CFI 奇偶约束，但它没有自动恢复顶点置换或完整纤维提升。把最后的未解析状态交给自然 `Sym(m)` 作用下的任意二元关系解析，恰好得到一般图同构问题。因此该路线给出严格的条件性算法和等价的开放命题。

## 1. 结构与逻辑模型

输入为两个带有限颜色的有限关系结构。图的特殊情形只有一个对称、反自反的二元关系 `E`。算法始终在原始顶点域上验证关系，避免把逻辑类型误当成实际置换。

### 1.1 显式公式族

设 `Phi_n` 是输入规模 `n` 时由算法明确生成的有限公式族。每个公式用 DAG 存储，公式的大小计入时间和空间。允许的构造包括

- 原子关系、等式、有限颜色谓词和布尔运算。
- 存在量词和计数量词。计数值用 `O(log n)` 位整数保存。
- 膨胀固定点 `IFP[R,z] psi`。每次迭代把新元组加入关系 `R`。
- 有限域秩原子。其矩阵的行列索引由至多 `v` 个变量给出，矩阵项由较低层公式定义。

固定点算子不携带输入顶点顺序。一个有序结构上的 PTIME 捕获定理不能直接用于这里，因为给图附加的任意顺序不保持图同构。若算法使用参数元组，必须枚举所有参数像，或者给出可验证的等变证明。

令

- `v` 为所有公式的最大变量数。
- `f` 为固定点嵌套深度。
- `a` 为固定点关系和秩矩阵索引的最大元组长度。
- `s` 为公式数量。
- `L` 为公式 DAG 大小总和。

这些参数都必须包含在运行时间证明中。把“所有固定点公式”或“所有秩公式”作为一个未计数黑盒会隐藏指数开销。

### 1.2 公式求值器

下面的求值过程只使用有限域高斯消元和有限关系迭代，因此是可执行的。`Env` 保存自由变量和固定点关系的当前解释。

```text
Eval(A, formula, Env):
    match formula with
    | Atom(R, tuple):
        return A.R[Env[tuple]]
    | Equal(x, y):
        return Env[x] == Env[y]
    | Not(phi):
        return not Eval(A, phi, Env)
    | And(phi, psi):
        return Eval(A, phi, Env) and Eval(A, psi, Env)
    | Exists(x, phi):
        for u in A.vertices:
            if Eval(A, phi, Env[x <- u]): return true
        return false
    | CountAtLeast(x, phi, q):
        count <- 0
        for u in A.vertices:
            count <- count + Eval(A, phi, Env[x <- u])
            if count >= q: return true
        return false
    | IFP(R, z, phi):
        S <- empty relation of arity |z|
        repeat:
            Old <- S
            Added <- empty relation
            for tuple t in A.vertices^|z|:
                if Eval(A, phi, Env[R <- S, z <- t]):
                    Added <- Added union {t}
            S <- S union Added
        until S == Old
        return S[Env[z]]
    | RankAtLeast(p, row, col, theta, q):
        Rows <- A.vertices^|row|
        Cols <- A.vertices^|col|
        M <- zero matrix over F_p with Rows x Cols
        for i in Rows:
            for j in Cols:
                M[i,j] <- Eval(A, theta, Env[row <- i, col <- j]) mod p
        return RankOverFp(M) >= q
```

`RankOverFp` is ordinary deterministic Gaussian elimination with the pivot rule “first nonzero row, then first nonzero column”. The pivot rule affects only the computation of the rank, which is invariant under row and column permutations. All relation tables are memoized by subformula and assignment. The finite fixed point terminates after at most `|A|^|z|` strict additions.

For each arity `r`, define the formula color

```text
FormulaColor(A, tuple t of arity r):
    return (atomic_type(A,t),
            Eval(A, phi, t) for every phi in Phi_n of arity r)
```

The graph-level signature is the sorted multiset of all formula colors for all arities. An isomorphism maps tuple assignments bijectively and preserves every component, so unequal signatures are a sound rejection certificate.

## 2. 可定义分解的可执行框架

一个二元公式 `e(x,y)` 在结构 `A` 上产生关系 `E_A`. `VerifyCongruence` 检查 `E_A` 是否为等价关系，以及颜色和每个关系是否对等价类恒定。若 `E_A` 是同余关系，商结构 `A/E_A` 的顶点是等价类，商关系由代表元计算并在所有代表组合上复核。复核失败时，公式只被丢弃。

完整纤维证书 `LiftCert` 包含以下显式数据

1. 每个纤维的内部颜色关系和源侧稳定子生成元。
2. 每个纤维之间的关系表，以及商同构的每个允许扭曲。
3. 一个验证程序可以在多项式时间检查的覆盖、不交和提升条件。

生成元被保留为置换列表或 Schreier 边。算法从不枚举稳定子群的全部元素。没有完整纤维证书时，商只能作为必要条件，不能用于返回同构。

`FindStep` 按固定的公式编号顺序搜索分支。公式编号来自 `Phi_n`，不依赖输入顶点顺序。

```text
FindStep(A, B, Phi_n, rho, t):
    # Step 1. Try explicit parameter-free congruences.
    for e in Phi_n.equivalence_formulas:
        EA <- EvaluateRelation(A, e)
        EB <- EvaluateRelation(B, e)
        if not IsEquivalence(EA) or not IsEquivalence(EB):
            if ExactlyOneIsValid(EA, EB):
                return REJECT
            continue
        if not IsCongruence(A, EA) or not IsCongruence(B, EB):
            continue
        if SortedClassSizes(EA) != SortedClassSizes(EB):
            return REJECT
        QA <- Quotient(A, EA)
        QB <- Quotient(B, EB)
        if |QA| >= rho*|A| or |QB| >= rho*|B|:
            continue
        cert <- VerifyCompleteLiftCertificate(A, B, EA, EB, QA, QB,
                                              Phi_n.lift_templates)
        if cert == VALID:
            return QUOTIENT(QA, QB, cert)

    # Step 2. Try an explicit relation-resolving tuple.
    for ordered tuple U in A.vertices^t:
        if not IsResolvingTuple(A, U, Phi_n.tests):
            continue
        return RESOLVING_BASE(U, Phi_n.tests)

    return UNRESOLVED
```

条件性版本可以在 `FindStep` 的末尾加入一个经证书验证的 `RELATION_STATE` 返回值。该值携带活动域、两份关系表、自然 `Sym(m)` 作用和 `RR` 完整性证书。当前已知逻辑操作没有这样的全输入提取器，所以基础程序保留 `UNRESOLVED`。

`ExactlyOneIsValid` means that one side satisfies the formula axioms and the other side does not. An isomorphism preserves the axioms, so this is a sound rejection. If both sides satisfy them but the quotient signatures differ, the recursive call rejects. If no branch is certified, `FindStep` returns `UNRESOLVED`.

The complete driver is as follows.

```text
DefinableGI(G, H, FormulaGenerator, rho, t):
    if |V(G)| != |V(H)|:
        return NO
    Phi <- FormulaGenerator(max(|V(G)|, |V(H)|))
    if FormulaSignature(G, Phi) != FormulaSignature(H, Phi):
        return NO

    if |V(G)| <= SmallThreshold:
        return ExactBruteForceCoset(G, H)

    step <- FindStep(G, H, Phi, rho, t)

    if step.kind == REJECT:
        return NO

    if step.kind == QUOTIENT:
        result <- DefinableGI(step.QA, step.QB, FormulaGenerator, rho, t)
        if result == NO:
            return NO
        if result == UNRESOLVED:
            return UNRESOLVED
        return LiftCompleteCoset(step.cert, result)

    if step.kind == RESOLVING_BASE:
        return ResolvingBaseCoset(G, H, step.U, step.tests)

    if step.kind == RELATION_STATE:
        return SolveRR(step.state)

    return UNRESOLVED
```

`ResolvingBaseCoset` 枚举 `H` 中所有长度为 `t` 的有序元组。它先比较原子类型和所有测试签名，再逐项检查原始邻接矩阵。若 `U` 的测试签名在 `G` 中两两分离，任意同构都把 `U` 映到枚举中的一个元组。故存活映射的并集是完整同构陪集。每个存活元组至多给出一个物理置换，固定 `U` 的源侧稳定子是平凡群，因此该分支不调用未展开的稳定子群例程。若并集为空则返回 `NO`，否则返回所有存活单点陪集。

### 2.1 可证明的声音性

公式求值对结构同构是等变的。等变性按公式结构归纳。原子和等式由同构保持，量词和计数的取值集合被顶点双射运输，固定点的每一轮关系也被同构运输。秩矩阵在行列同时置换后变为
\[
 M_H=P_{row}M_GP_{col}^{-1},
\]
所以秩标签相同。

因此不同公式签名蕴含不同构。若 `VerifyCompleteLiftCertificate` 通过，它已检查每个父候选恰好进入一个后继纤维，且每个后继映射提升到原图并保持所有关系。递归归纳给出完整陪集。没有证书的 `UNRESOLVED` 分支不参与正负判定。

### 2.2 固定点求值的位复杂度

设 `N=|V(A)|`, `N<=2n`. 每个秩矩阵最多有 `N^a` 行和 `N^a` 列，消元耗时至多
\[
 N^{3a}\,\operatorname{polylog}(N,p)
\]
个位操作。一次公式在所有最多 `v` 个变量赋值上的求值，加上固定点的至多 `N^a` 次迭代，给出一个保守上界
\[
 E_\Phi(N)
 \leq
 \operatorname{poly}(L,\log N)\,s\,N^{(4+3f)v+2}.
 \tag{1}
\]
常数 `4` 覆盖所有赋值和一次秩消元，`3f` 覆盖固定点嵌套，指数取大值以避免不同公式的 arity 分裂。关系表空间为
\[
 O\bigl(sN^v\bigr)
\]
个 `O(log N)` 位字。

解析组分支枚举 `N^t` 个元组，每个元组的最终全图检查耗时 `O(N^2)`. 若商分支的完整提升由多项式长度证书给出，且每次商满足 `|Q|<=rho|A|`（固定 `rho<1`），递推满足
\[
 T(N)\leq E_\Phi(N)+N^{t+2}\operatorname{poly}(L)+T(\rho N).
 \tag{2}
\]
所以
\[
 T(N)=N^{O((4+3f)v+t+1)}\operatorname{poly}(L).
 \tag{3}
\]
当 `v,f,t` 为常数、`sL=N^{O(1)}` 时，式 (3) 是严格的确定性多项式位时间。取
\[
 t=\left\lceil\frac{\log(N+2)}{(\log\log(N+3))^2}\right\rceil
\]
时，解析组枚举因子为
\[
 N^t=\exp\!\left(O\left(\frac{(\log N)^2}{(\log\log N)^2}\right)\right).
\]
这些复杂度结论只覆盖已经证实的分支。把 `FindStep` 的失败改成任意关系求解器，必须把该求解器的位时间另加到式 (2) 中。

## 3. 固定点逻辑可以提供什么

膨胀固定点能在无序图上计算许多等变关系。例如连通分量、可达闭包、由已有关系生成的最小闭包和有限深度的传播约束都可以写成固定点。计数可以比较纤维大小、局部关系数和有限模式出现次数。对于固定变量数，所有这些操作的直接关系表计算都在多项式时间内。

FPC 在带有外部线性序的有限结构上捕获 PTIME 的经典结论，不会产生无序图的规范标号。外部顺序的任意选择可以在同一个无序图上给出多个不同结果。逐一处理所有顺序会产生至少阶乘级候选。若只选输入编码中的第一顶点，结果就不再是同构等变的，完整陪集语义也无法维持。

一个可定义商必须同时满足两个要求。关系公式在同构下等变，商上的所有关系和纤维提升都要有完备证书。仅有等价关系和商图不够，因为一个商同构可以带有不同的内部扭曲。丢弃扭曲会合并本来不同的物理置换。

## 4. CFI 反例审查

### 4.1 有界变量和固定点公式

CFI 构造从同一个底图产生两个不同扭转的图。扭转的全局奇偶不同导致非同构，而任意固定变量数的计数逻辑在底图足够大时无法区分它们。Cai、Fürer 和 Immerman 证明了在 `n` 点图上区分某些图对需要 `Omega(n)` 个计数变量，并给出了与 WL 维数的对应。

对本报告的算法，若 `Phi_n` 的变量数有固定上界，`FormulaSignature` 在这些 CFI 对上可以完全相同。已知 FPC 本身也不能定义 CFI 奇偶查询，因此增加固定点嵌套不会自动增加可用的无序选择能力。任何参数元组长度小于 CFI 所需宽度的解析测试仍会留下未分离的云点。若公式能识别出局部云，两个图的商和局部纤维仍然可以相同，剩余差异落在全局奇偶提升中。

这给出一个可严格验证的失败模式。`FindStep` 可能识别局部商，但 `VerifyCompleteLiftCertificate` 必须解出全局扭转方程。若没有这样的证书，状态只能返回 `UNRESOLVED`。

### 4.2 秩逻辑的范围

在二元 CFI 云模型中，云选择和边扭转可写成 `F_2` 线性系统。秩算子可以在已知坐标和已知云分解的前提下计算核维数、可解性以及一些奇偶标签。它没有给出核空间中的等变基，也没有给出从秩相同到顶点置换存在的推理。

普通 CFI 对并不构成“所有秩逻辑都失败”的证明。不同特征、广义 CFI 和非线性残余会产生不同的可见性。安全的结论是，加入有限域秩后，`VerifyCompleteLiftCertificate` 仍然需要一个覆盖所有输入的提取定理。当前没有这样的定理。把所有 `p<=n^c` 的秩都加入，只把素数集合扩大到多项式规模，不能恢复矩阵的行列排列或物理顶点置换。

## 5. 强正则图反例审查

取 Shrikhande 图 `Sh` 与 `4 x 4` 车图 `R`. 两者都是参数
\[
(v,k,lambda,mu)=(16,6,2,2)
\]
的强正则图。它们不同构。`R` 的每一行构成四点团，而 `Sh` 的最大团大小为三。

2-WL 在这两个图上只产生等号、边和非边三类点对颜色。对任意点对 `(u,v)`，下一轮中每种关系组合的计数由 `(v,k,lambda,mu)` 唯一确定。相邻点对的共同邻点数是 `lambda`，非相邻点对的共同邻点数是 `mu`，其余计数由 `k` 和 `v` 补足。故两图的 2-WL 稳定相干配置相同。

它们的邻接谱也相同。强正则参数决定特征值 `6,2,-2` 及其重数，且 `I,A,J` 生成的邻接代数均为三维。任何只使用这三维代数、2-WL 关系和由它们得到的低阶秩标签的路线都会碰撞这对图。

该例对任意 FPC 公式的失败结论需要加以限定。一个含四个变量的公式可以测试四点团并区分这一具体对。例子的作用是排除“低阶相干配置加谱即完备”的命题。更高维强正则族和 CFI 族仍要求对公式宽度和全局提升作独立证明。两图都是原始的秩三图，标准模块分解没有可用的非平凡模块商，因而可定义分解会直接遇到关系解析分支。

## 6. 关系解析命题及等价性

定义自然关系解析问题 `RR`。输入是一个 `m` 点集合 `Omega`、两个对称反自反关系 `R_X,R_Y`，以及自然作用
\[
 Gamma=Sym(Omega).
\]
输出必须是完整集合
\[
\operatorname{Iso}(R_X,R_Y)
 =\{pi\in Gamma: (u,v)\in R_X
 \Longleftrightarrow (pi(u),pi(v))\in R_Y\},
\]
其表示可以是空集，或者一个代表和完整源侧稳定子生成元。

### 命题 6.1

对称关系解析 `RR` 与一般有限简单图同构在多项式时间下相互归约。给定图 `X,Y`，令 `Omega=V(X)=V(Y)`，令 `R_X=E(X)` 和 `R_Y=E(Y)`. 则 `RR` 的输出恰好是 `Iso(X,Y)`。反向归约把一个对称反自反关系直接看作简单图，编码大小保持线性。

因此，如果可定义分解算法在所有无序图上都能把 `UNRESOLVED` 替换成一个多项式时间 `RR` 求解器，就得到一般图同构的多项式算法。如果 `RR` 的时间为
\[
 \exp\!\left(o((\log m)^2)\right),
\]
则会得到同阶的全输入算法。这个结论没有使用任何复杂度假设，只是关系状态到图的恒等编码。

### 命题 6.2

设 `DefinableResolution` 是如下断言。对每个公式签名未拒绝的图对，算法在目标预算内返回以下三者之一

1. 一个严格缩小的可定义同余商、完整纤维核和全部提升。
2. 一个长度至多 `t(n)` 的等变解析组，其测试能恢复所有剩余顶点像。
3. 一个自然 `Sym(m)` 关系状态及其完整 `RR` 证书。

若 `DefinableResolution` 成立，并且 `RR` 具有时间 `U(m)`，则 `DefinableGI` 的时间满足
\[
 T(n)\leq n^{O((4+3f)v+t+1)}+\sum_i U(m_i),
\]
其中每个 `m_i` 是递归或关系分支的活动域大小。若所有商满足固定比例下降，递归项只有对数深度。

反过来，一个只允许公式表、可定义商和完整提升的全输入完备算法，若在某些状态没有前两类证书，就必须实现第三类关系解析。自然 `Sym(m)` 作用下的任意二元关系已经包含所有图邻接矩阵，所以这一步的完备性强度至少等于 `RR`。这就是路线与待解决关系解析命题的精确边界。

## 7. 必须防止的复杂度和正确性陷阱

- 把 FPC 写成“枚举所有公式”会漏掉公式数量和 DAG 大小。本文只允许显式的 `Phi_n`.
- 把商的一个代表当成完整同构会遗漏核和扭曲。正结果必须输出完整陪集或可验证的生成元表示。
- 用输入顶点编号选参数元组会破坏同构等变性。参数元组必须全部枚举，或者来自无参数公式。
- 只验证商图同构不保证原图同构。每个纤维和每个跨纤维关系都要通过 `LiftCert` 的逐项复核。
- 平均意义上的颜色分裂不能代替最坏分支下降。递推需要固定比例商、显式势函数，或者逐分支完整计费。
- 2-WL、低阶秩、邻接谱和固定大小子图统计都属于有限支持信息。CFI 可把全局扭转放在这些统计之外。

## 8. 当前可成立的条件性定理

若存在一族显式公式 `Phi_n`、常数 `rho<1`，以及一个可验证的 `DefinableResolution` 证明，使得每个输入都返回拒绝、`rho`-缩小商加完整提升、长度 `t(n)` 的解析组，或自然关系状态的 `RR` 证书，则上述伪代码给出逐输入正确算法，其位时间为
\[
 n^{O((4+3f)v+t+1)}+\sum_i U(m_i).
\]
当 `v,f,t` 为常数且 `U(m)=m^{O(1)}` 时，这是确定性多项式时间。当 `t(n)=O(\log n/(\log\log n)^2)` 且 `U(m)=\exp(o((\log m)^2))` 时，分支预算仍为次二次对数指数。

`DefinableResolution` 目前是未证明命题。CFI 表明固定宽度的公式表不能直接提供它，强正则图表明低阶相干配置和谱也不能提供它。秩逻辑可以完成明确的线性云分支，但尚未提供一般关系的完整等变提升。故本文应作为条件性路线和开放命题的严格规格，不能把 `UNRESOLVED` 改成任意答案。

## 参考文献

1. J. Cai, M. Fürer, N. Immerman, “An optimal lower bound on the number of variables for graph identification”, *Combinatorica* 12(4), 389–410, 1992. DOI 10.1007/BF01305232. 论文证明了计数一阶逻辑的线性变量下界，并给出与 Weisfeiler–Leman 维数的对应。
2. N. Immerman, “Relational queries computable in polynomial time”, *Information and Control* 68, 86–104, 1986. 该文给出有序有限结构上的固定点逻辑捕获结果之一。
3. M. Y. Vardi, “The complexity of relational query languages”, *STOC*, 1982. 该文建立了固定点和数据库查询复杂度之间的经典联系。
4. A. Dawar, M. Grohe, B. Holm, B. Laubner, “Logics with rank operators”, *LICS*, 2009. 该文给出固定点秩逻辑的定义和线性方程表达能力。秩逻辑的具体完备性不能由 CFI 计数下界推出。
5. M. Grohe, *Descriptive Complexity, Canonisation, and Definable Graph Structure Theory*, Cambridge University Press, 2017. 该书综述 FPC、WL、可定义规范化和 CFI 障碍。
6. C. Godsil, G. Royle, *Algebraic Graph Theory*, Springer, 2001. 强正则图参数、谱和邻接代数的标准参考。
