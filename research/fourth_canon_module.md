# 第四阶段模块规范形路线

## 目标

本报告审查一种比单个邻接算子更强的代数路线。输入图的邻接矩阵为 `A`，在有限域 `F_p` 上同时生成矩阵乘法、转置和 Hadamard 乘法闭包，得到一个置换等变的矩阵代数。希望通过模块分解、中心化代数和联合特征空间恢复顶点置换，并把剩余群作用压缩到 `exp(o((log n)^2))`。

报告给出一个完整可执行的分离分支。它在顶点签名唯一时是多项式时间。随后证明中心化代数和固定阶张量闭包不能保证一般完备性。缺失的部分正是一个新的全局规范化定理。

## 1. 置换等变矩阵闭包

令 `M_n(F_p)` 为 `n` 阶矩阵空间。定义如下闭包

\[
R(A)=\langle I,A,A^T,J\rangle_{\cdot,+,\circ,{}^T},
\]

其中 `\cdot` 是矩阵乘法，`\circ` 是逐项乘法，`J` 是全一矩阵。为了避免公式中隐藏无限过程，算法只在有限维空间中加入新矩阵。任何严格增维最多发生 `n^2` 次。

若 `B=PAP^{-1}`，则

\[
R(B)=P R(A)P^{-1}.
\]

因此闭包的维数、乘法表、转置表和 Hadamard 表都是图同构不变量。这个构造强于单纯的邻接代数，但它仍然是一个置换等变对象。

## 2. 完整候选伪代码

```text
ModuleClosure(A, p):
    S <- [I, A, transpose(A), J]
    U <- empty exact F_p-linear basis of M_n(F_p)
    for X in S:
        InsertBasis(U, X)

    repeat:
        old_dim <- dimension(U)
        current <- Copy(U)
        for X in current:
            InsertBasis(U, transpose(X))
            for Y in current:
                InsertBasis(U, X * Y)
                InsertBasis(U, X Hadamard Y)
        if dimension(U) = old_dim:
            break
    return U

ModuleCertificate(A, p):
    U <- ModuleClosure(A, p)
    choose the deterministic field basis X_1,...,X_d returned by U
    mult <- multiplication table of U in this basis
    had  <- Hadamard table of U in this basis
    tr   <- transpose table of U in this basis

    for vertex v in {1,...,n}:
        sig[v] <- (X_1[v,v],...,X_d[v,v],
                   X_1 e_v,...,X_d e_v encoded in U e_v)
    return (d, mult, had, tr, sorted(sig))

ModuleSeparatedGI(G,H):
    if |V(G)| != |V(H)|:
        return NO
    choose an explicit prime p > 2n^3
    C_G <- ModuleCertificate(A_G,p)
    C_H <- ModuleCertificate(A_H,p)
    if algebra tables or sorted signatures differ:
        return NO
    if all signatures in both inputs are pairwise distinct:
        map each equal signature in G to the equal signature in H
        verify every adjacency bit under this map
        if verification succeeds: return ISOMORPHISM
        return NO
    return UNRESOLVED
```

`sig[v]` 可以只保留所有矩阵作用在 `e_v` 后的坐标向量的坐标化线性编码。为了保持位复杂度多项式，编码使用固定的基和 `n` 个坐标，不把所有模块同态枚举出来。

## 3. 闭包终止和声音性

矩阵空间维数至多 `n^2`。每次循环若未终止，维数至少增加一，所以循环轮数至多 `n^2`。一轮最多处理 `d^2` 对矩阵，每次矩阵乘法和逐项乘法可用 `O(n^3)` 或 `O(n^2)` 个域运算完成。朴素总运算次数为 `n^{O(1)}`。

在 `p>2n^3` 下，输入矩阵和中间矩阵元素均有 `O(log p)` 位。闭包过程在有限域上进行，不需要代数数。故 `ModuleCertificate` 的确定性位复杂度为 `poly(n)`。

若 `B=PAP^{-1}`，则对闭包中的每个 `X` 都有对应矩阵 `PXP^{-1}`。对角值和作用向量因此按同一个顶点置换重排。若所有签名唯一，签名匹配给出唯一候选置换，最后的邻接检查给出充分性。维数、代数表或签名多重集不同时，同构等变性给出拒绝。

这证明了 `ModuleSeparatedGI` 在其返回 `NO` 或 `ISOMORPHISM` 的分支上正确。重复签名分支只能返回 `UNRESOLVED`。

## 4. 中心化代数没有自动恢复顶点

可以把闭包替换为中心化代数

\[
C(A)=\{X\in M_n(F_p): XA=AX\}
\]

或其双中心化代数。线性方程组可在多项式时间求解。若 `A` 有简单谱，谱投影通常能提供一维联合模块。一般情况下，一个特征空间维数可以很大，中心化代数只知道该空间作为抽象模块的维数，并没有一个置换等变的基。

更严重的是，强正则图的邻接代数和 Hadamard 闭包都可能只产生

\[
\operatorname{span}\{I,A,J-I-A\}.
\]

Shrikhande 图与 `4\times4` 车图都具有参数 `(16,6,2,2)`，所以它们共享相同的三维关系代数结构、相同的谱和相同的低阶乘法表，虽然两图不同构。闭包的维数和抽象代数表不能区分它们。

CFI 图族给出更一般的警告。固定阶矩阵闭包、固定阶张量闭包和有限变量关系闭包只访问有界支持的关系。对每个固定支持宽度，都存在非同构而具有相同闭包证书的 CFI 对。把支持宽度提高到实例规模会使状态数量达到 `n^{Omega(n)}`。

## 5. 固定阶模块塔的可执行版本

为了明确复杂度，可以构造 `k` 阶模块塔。它在 `V^k` 上对闭包矩阵做相同操作，再通过所有坐标投影和相等关系回传颜色。

```text
BoundedModuleTower(A,k,p):
    initialize the atomic type of every ordered k-tuple
    repeat until stable:
        for every coordinate replacement and tuple identification:
            append the induced type multiset
        for every closure matrix of the current module:
            append ranks of all explicitly indexed submatrices over F_p
        canonically relabel equal descriptor tuples
    return the stable color of every ordered k-tuple
```

该过程至多有 `n^k` 个元组，稳定化可在 `n^k` 轮内完成。直接高斯消元和排序给出

\[
\exp(O(k\log n+k^2))
\]

的确定性位时间。取 `k=\lceil\log n/\log\log n\rceil` 时预算为 `exp(o((\log n)^2))`。

`BoundedModuleTower` 的声音性由同构对元组的逐坐标作用和矩阵置换等价给出。它仍没有完备性证明。它是一个明确的次平方对数候选证书族，而不是一般 GI 算法。

## 6. 为什么规范基选择会重新引入 GI

一个自然提议是从 `C(A)` 或 `R(A)` 中选出一组“规范”最小特征向量，并用它们给顶点排序。这个步骤必须满足

\[
\mathcal B(PAP^{-1})=P\mathcal B(A)P^{-1}
\]

对所有置换 `P`。按输入顶点编号做行约化不满足该等变式。对所有 `P` 取行约化结果的轨道会产生至多 `n!` 个候选基。

更抽象地，若一个中心化代数含有维数至少二的不可约模块，选择其中一个有序基等价于打破该模块的内部对称。对称群作用下没有自然的基选择。只输出模块的同构类型会忘记矩阵到原始顶点坐标的嵌入，而恢复该嵌入正是原始图同构问题。

因此“先抽象代数规范化，再恢复顶点”中恢复步骤不能写成多项式黑盒。若它可以在 `exp(o((\log n)^2))` 位时间完成并返回完整陪集，就已经给出了本项目缺失的核心定理。

## 7. 可发表的条件性定理

设 `CompleteModuleCertificate_k` 满足以下命题。对每个 `n` 点图，它在 `exp(o((\log n)^2))` 位时间内构造有限个模块闭包张量，且

\[
G\not\cong H \Longrightarrow
CompleteModuleCertificate_k(G)\ne CompleteModuleCertificate_k(H).
\]

若同时能从同一证书返回源图完整自同构群生成元，那么 `ModuleCertificateGI` 可在同一复杂度内决定一般 GI。证明只用证书的声音性、完备性和完整陪集提升。

当前报告没有证明该条件。强正则和 CFI 对显示普通闭包族不满足完备性。

## 8. 结论

矩阵代数、中心化代数和模块塔提供了新的可实现局部算法。单层闭包分离分支是多项式，`k=log n/loglog n` 的有限塔拥有次平方对数预算。规范基选择和高维模块恢复仍缺少全局等变定理。该缺口没有被线性代数计算隐藏，也不能由固定阶中心化代数自动解决。
