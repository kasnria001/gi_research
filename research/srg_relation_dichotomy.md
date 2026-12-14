# 强正则图与高谱重数：`RelationResolvingDichotomy` 的可证边界

## 摘要

本报告研究强正则图（SRG）和高重数特征空间上的关系解析二分。目标二分要求对每个当前关系状态，在

1. `Resolve` 分支中给出等变解析族和完整不交同构陪集，或
2. `Quotient` 分支中给出严格变小的关系商、完整核生成元、代表提升和全部目标扭曲。

每个分支都应在

\[
\exp(o((\log n)^2))
\]

的确定性位时间内构造。

这里给出一个完全可验证的有限支持程序。它使用邻接代数证书、2-WL 证书、所有有根诱导模式计数和真正 twin 块商。程序在成功时是完整的，在不满足证书条件时明确返回 `UNRESOLVED`。随后证明三类看似更强的压缩不能补上这个返回值。

* 相同参数的 SRG 具有相同的三维邻接代数和相同的 2-WL 稳定关系。
* Shrikhande 图和 (4\times4) rook 图给出非同构、同参数、同谱和同邻接代数的严格碰撞。
* 高重数特征空间的等变压缩只有两种情况。若只保留范数或有限低阶 Gram 摘要，它在上述碰撞上相同。若保留完整 Gram 矩阵，它通过特征投影仿射恢复原邻接矩阵，因而没有压缩。
* 即使每个内部块都是完全图这种 SRG，带同步匹配的跨矩阵也能线性编码任意图同构。任意完整的跨矩阵陪集程序因此包含一般 GI。

这些是对候选二分和候选压缩路线的严格反例，不是一般 GI 不存在目标算法的复杂度下界。报告不把未解决的二分写成算法。

## 1. 关系状态与目标二分

先给出一个足够具体的输入模型。它也可以嵌入更一般的递归状态。

`State` 包含两个同阶有色简单图

\[
 X=(V,A,\chi_X),\qquad Y=(W,B,\chi_Y),\qquad |V|=|W|=n,
\]

以及当前已消费的颜色关系。完整同构陪集定义为

\[
\operatorname{Iso}(X,Y)=
\{\pi:V\to W:\pi\text{ 双射},\;\chi_X(v)=\chi_Y(\pi(v)),
\;A_{uv}=B_{\pi(u)\pi(v)}\}.
\]

返回的陪集表示为一个代表 (π) 和源侧稳定子生成元 (K\)，即 (πK)。在带有父状态代表 (r) 和源群 (K_0) 的递归状态中，只需把 (A,B) 替换为剩余关系，把候选映射限制到 (rK_0)。以下证书的验证都只使用实际关系位，因此仍然可以嵌入这种状态。

理想的 `RelationResolvingDichotomy` 应对每个状态返回下列之一。

```text
Resolve(Family, complete_disjoint_cosets)
Quotient(QX, QY, kernel_generators, lifts, target_twists)
```

所有 `Resolve` 子陪集应两两不交并覆盖当前候选陪集。`Quotient` 应给出可逐项核验的商关系、核生成元和每个商同构的全部提升。只给出一个商代表或一个必要条件不满足该接口。

## 2. 可验证的部分程序

本节的程序是一个严格的子程序。它不会在缺少证书时猜测二分结果。

### 2.1 SRG 预检和参数证书

对无色图，`SRGParameters` 检查每个顶点度数是否相同，并计算每对相邻点和不相邻点的公共邻点数。返回

\[
 (n,k,\lambda,\mu)
\]

或 `NOT_SRG`。补图的连通性、完全图、等大小团的不交并和标准线图根重构可作为单独的多项式特例。以下只处理通过 SRG 预检的状态。

### 2.2 有根模式测试

令 \(t\ge1\)。AllRootedPatterns(t) 枚举所有至多 \(t\) 个顶点的简单图 \(F\)，选择一个根 \(\rho\)。可以枚举带标签版本而不做同构去重，去重只会减少工作。

对 \(v\in V(X)\)，定义

\[
 c_F^X(v)=
 \#\{f:V(F)\hookrightarrow V(X):f(\rho)=v,
 \,A_X[f(i),f(j)]=A_F[i,j]\text{ 对所有 }i,j\}.
\]

这是根固定的诱导嵌入数。定义

\[
 \sigma_t^X(v)=(\chi_X(v),(c_F^X(v))_{F\in\mathcal F_t}).
\]

任何图同构都会把 \(\sigma_t^X(v)\) 送到 \(\sigma_t^Y(\pi(v))\)。这一步没有使用特征向量或谱坐标。

### 2.3 真 twin 商

开放 twin 是两个不同颜色相同、非相邻且开放邻域相同的顶点。闭 twin 是相邻且闭邻域相同的顶点。`TwinPartition` 只在下列条件全部通过时返回分割。

* 开 twin 或闭 twin 关系形成等价关系。
* 每个块的内部图是完全图或空图。
* 同一块内所有顶点对块外的每个顶点具有相同关系和颜色。

对一个返回的块 \(C\)，任意 \(\operatorname{Sym}(C)\) 都是自同构。核为

\[
 K_{\mathrm{twin}}=\prod_C\operatorname{Sym}(C),
\]

其生成元可以取每个块的一个枢轴与其他顶点的换位。

### 2.4 完整伪代码

设

\[
 x=\log(n+2),\qquad L=\log(x+2),
 \qquad t=\left\lceil x/L^2\right\rceil .
\]

```text
CertifiedSRGRelationStep(X, Y):
    if |V(X)| != |V(Y)| or color-multisets differ:
        return EMPTY with size/color certificate

    PX <- SRGParameters(X)
    PY <- SRGParameters(Y)
    if exactly one is NOT_SRG:
        return OUT_OF_SCOPE
    if PX != PY:
        return EMPTY with parameter certificate

    ALG <- AdjacencyAlgebraCertificate(X, Y)
    # For an SRG this is the span of I, A, J and its multiplication table.
    # A mismatch is a sound rejection. Equality is only a collision record.
    if ALG.mismatch:
        return EMPTY with algebra certificate

    WLC <- TwoWLCertificate(X, Y)
    if WLC.mismatch:
        return EMPTY with WL certificate

    t <- ceil(log(n + 2) / log(log(n + 3) + 2)^2)
    SX <- RootedPatternSignatures(X, t)
    SY <- RootedPatternSignatures(Y, t)
    if multiset(SX) != multiset(SY):
        return EMPTY with rooted-pattern certificate

    if every signature occurs once in SX and once in SY:
        pi <- map the equal signatures from X to Y
        if ColorAndAdjacencyCheck(X, Y, pi):
            return Resolve([(pi, trivial source stabilizer)])
        else:
            return EMPTY with final edge certificate

    TX <- TwinPartition(X)
    TY <- TwinPartition(Y)
    if TX == NONE or TY == NONE or
       TX has no non-singleton block or TY has no non-singleton block:
        return UNRESOLVED with ALG, WLC and signature collision records

    QX <- BuildColoredTwinQuotient(X, TX)
    QY <- BuildColoredTwinQuotient(Y, TY)
    if the sorted block-size/type multisets differ:
        return EMPTY with quotient-color certificate

    SXQ <- RootedPatternSignatures(QX, t)
    SYQ <- RootedPatternSignatures(QY, t)
    if multiset(SXQ) != multiset(SYQ):
        return EMPTY with quotient-pattern certificate
    if some quotient signature is repeated:
        return UNRESOLVED with quotient collision record

    rho <- map equal quotient signatures
    if not ColorAndAdjacencyCheck(QX, QY, rho):
        return EMPTY with quotient-edge certificate
    if corresponding blocks have different sizes or twin types:
        return EMPTY with block certificate

    pi <- choose one order-preserving bijection inside each block
    K <- product of transposition generators inside source twin blocks
    return Quotient(QX, QY, K, representative pi, all target twists induced by K)

```

下面给出主程序调用的四个有限对象例程。它们不包含群同构黑盒。

~~~text
AdjacencyAlgebraCertificate(G, H):
    compute I, J, A_G, A_H over the integers
    for each side form the products of I, A, J
    reduce every product in the ordered basis (I, A, J-I-A)
    return the two canonical multiplication tables and equality flag

RootedPatternSignatures(G, t):
    P <- empty list
    for s from 1 to min(t, |V(G)|):
        for every symmetric zero-diagonal bit matrix F on [s]:
            for root rho in [s]:
                append (s, F, rho) to P
    for v in V(G):
        sig[v] <- empty list
        for (s, F, rho) in P:
            count <- 0
            for every injective tuple z of length s-1 from V(G) \ {v}:
                f[rho] <- v; fill the other f[i] with z
                if A_G[f[i],f[j]] == F[i,j] for all i,j:
                    count <- count + 1
            append count to sig[v]
    return sig

TwinPartition(G):
    for u != v:
        open_twin[u,v] <- (colors equal, A[u,v] = 0,
                           A[u,w] = A[v,w] for every w not in {u,v})
        closed_twin[u,v] <- (colors equal, A[u,v] = 1,
                             A[u,w] = A[v,w] for every w not in {u,v})
    relation <- equality together with all open_twin and closed_twin pairs
    if relation is not an equivalence relation:
        return NONE
    for every class C of relation:
        if A restricted to C is neither complete nor empty:
            return NONE
        if some u,v in C have different relations to a vertex outside C:
            return NONE
    return the classes with their size and complete/empty type

BuildColoredTwinQuotient(G, T):
    create one quotient vertex q_C for every block C in T
    label q_C by (|C|, type(C), block color)
    for distinct blocks C,D set A_Q[q_C,q_D] <- A_G[u,v]
        using any u in C and v in D
    return Q

ColorAndAdjacencyCheck(G, H, pi):
    for every vertex v:
        if colors differ under pi: return false
    for every ordered pair u,v:
        if A_G[u,v] != A_H[pi(u),pi(v)]: return false
    return true
~~~


`TwoWLCertificate` below is deliberately a certificate routine rather than a promise.

```text
TwoWLCertificate(X, Y):
    color ordered pairs (u,v) by diagonal, edge, nonedge and input colors
    repeat until no pair color changes:
        new_color(u,v) <- hash(old_color(u,v),
             multiset over z of (old_color(u,z), old_color(z,v)))
        canonically relabel the finite color table on each side together
    compare stable color-count tables and return mismatch or equality
```

For an SRG, the first update is already stable after the diagonal, edge and nonedge colors are identified with their intersection numbers. The generic pseudocode is included to make the soundness condition explicit.

### 2.5 伪代码中每个成功分支的正确性

**模式解析分支。** 若 \(\phi:X\to Y\) 是同构，则对每个 \(F\) 复合 \(f\mapsto\phi\circ f\) 给出根固定诱导嵌入的双射，因此

\[
\sigma_t^X(v)=\sigma_t^Y(\phi(v)).
\]

若签名在两侧都各出现一次，\(\phi\) 必须等于程序构造的 \(\pi\)。最终逐边检查恰好验证 \(\pi\) 是同构。任何 \(X\) 的自同构固定每个唯一签名，因而源稳定子是平凡群。返回的陪集完整且只有一个元素。

**真 twin 商分支。** Twin 等价关系和块颜色在同构下保持。块外关系的完全相同性、块内完全或空的条件保证每个块内任意置换都可独立提升为源自同构。商签名唯一时，任何同构都必须使用程序给出的块映射 \(\rho\)。若商逐边检查通过，任意块内双射都是有效提升。反之，任何有效同构限制到商得到 \(\rho\)，与程序代表相差一个 \(K_{\mathrm{twin}}\) 元素。因此返回的 \(\pi K_{\mathrm{twin}}\) 恰为完整陪集。

**拒绝分支。** 参数、颜色、代数乘法表、WL 稳定计数、根模式计数或最终实际关系任一处不相等，都被每个真实同构保持。因此每个拒绝均为声音拒绝。

`UNRESOLVED` 不表示不同构。它只是精确记录当前证书族没有产生完整分支或严格商。

### 2.6 位复杂度

输入邻接矩阵有 \(\Theta(n^2)\) 位。朴素 SRG 预检和 2-WL 更新至多使用 \(O(n^3)\) 次小整数累加，位复杂度为多项式。邻接代数只需要 \(I,A,J\) 的乘积表，亦为多项式。

至多 (t) 个顶点的带根模式数量满足

\[
 |\mathcal F_t|\le \sum_{s\le t}s2^{\binom{s}{2}}
 =2^{O(t^2)}.
\]

固定 \(F\) 和根 \(v\) 时枚举至多 \(n^{s-1}\) 个其余顶点并逐项检查 \(O(s^2)\) 个关系位。因此两个图的模式计算位时间为

\[
 2^{O(t^2)}n^{O(t)}\operatorname{poly}(n,t)
 =\exp\!\left(O\!\left(\frac{x^2}{L^2}\right)\right).
\]

签名中的每个计数只需 \(O(t\log n)\) 位。排序和 twin 检查被该上界吸收。块内换位生成元总数不超过 \(n\)。所以该程序所有**成功**分支都满足

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{\log^2\log n}\right)\right)
 =\exp(o((\log n)^2)).
\]

关键限制是程序可能返回 `UNRESOLVED`。复杂度分析不能把这个状态当作成功分支。

## 3. 秩三邻接代数和 2-WL 的严格碰撞

### 3.1 邻接代数没有比参数更多的信息

SRG 邻接矩阵满足

\[
 A^2=(\lambda-\mu)A+(k-\mu)I+\mu J,
 \qquad AJ=kJ.
\]

因此由 (I,A,J) 生成的代数至多三维，基可以取

\[
 I,\quad A,\quad J-I-A.
\]

乘法表完全由 \((n,k,\lambda,\mu)\) 决定。所有只使用此代数的迹、低阶邻接多项式和特征值重数也完全由这四个参数决定。

### 3.2 2-WL 在 SRG 上立即稳定

2-WL 的有序点对初色只有三类。对给定有序点对 \((u,v)\)，更新所需的三元组计数是共同邻点数、共同非邻点数和度数的线性组合。相邻点使用 \(\lambda\)，不相邻点使用 \(\mu\)，对角点使用 \(k\) 和 \(n\)。因此同参数 SRG 的 2-WL 更新表完全相同，三类颜色已经稳定。

这说明把 2-WL 稳定分割压成关系商不会产生参数以外的信息。它也说明 2-WL 的“稳定”不能被误读为“已经解析了顶点”。

### 3.3 Shrikhande–rook 反例

令 \(R\) 为 \(\mathbb Z_4^2\) 上的 rook 图。同一行或同一列的两个点相邻。令 \(S\) 为同一顶点集上的 Shrikhande Cayley 图，连接集取

\[
 C=\{(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)\}.
\]

两图都有参数

\[
 (n,k,\lambda,\mu)=(16,6,2,2),
\]

谱为 \(6^1,2^6,(-2)^9\)，所以 3.1 和 3.2 的全部证书相同。

它们不同构的证书可以完全由实际邻接位核验。\(R\) 有四行和四列共八个 4-团。对 \(S\)，包含零点的其他团点必须来自 \(C\)，而 \(C\) 的诱导图是一个 6-圈，没有三角形。因此 \(S\) 没有 4-团。逐点平移后 \(S\) 没有任何 4-团，故两图不同构。

两图都没有非平凡 true-twin 或 false-twin 块。因而 2-WL 的三类关系不能直接给出本报告第 2.3 节那样的独立对称核。

这给出一个严格反例。任何只允许邻接代数、谱重数和 2-WL 稳定关系输出 Resolve 或 Quotient 的全输入二分，在 \(R,S\) 上都既不能正确接受同构，也不能从这些证书生成区分两图的完整商。4-点模式可以区分这个特定例子，但这正说明需要新的高支持关系证书，而不是说明秩三摘要已经足够。

## 4. 高重数特征空间不能提供等变坐标

设 SRG 的三个特征值为 (k,r,s)，其中 (r,s) 的重数可能是线性规模。相应的谱投影为

\[
 E_0=J/n,
\qquad
 E_r=\frac{A-sI-(k-s)E_0}{r-s},
\qquad
 E_s=I-E_0-E_r.
\]

这些投影都属于三维邻接代数。

### 4.1 基选择不是等变操作

取 \(Q_r\) 使 \(Q_rQ_r^\mathsf T=E_r\)。对同一个特征空间的另一正交基，\(Q_r\) 可替换成 \(Q_rU\)，其中任意 \(U\in O(\operatorname{rank}E_r)\)。未知图同构在 \(E_r\) 上也可实现这样的正交变换。于是 \(Q_r\) 的列坐标不是图同构下的坐标。

按顶点编号做行约简、符号固定或选取最大坐标，会把输入编号引入证书。除非同时搜索所有允许的 (U)，否则该步骤不是等变的。搜索 (U) 的约束正是子空间轨道问题。

### 4.2 保留范数或小摘要会碰撞

对任意顶点 (v)，

\[
 \|Q_r[v,*]\|^2=(E_r)_{vv}=\operatorname{rank}(E_r)/n,
\]

在 SRG 中对所有顶点相同。两个顶点 (u,v) 的内积

\[
 (E_r)_{uv}
\]

只依赖于 \(u=v\)、\(u\sim v\) 或 \(u\not\sim v\)。对同参数 SRG，这三个值相同。因此谱重数、行范数和有限的“谱签名”在 \(R,S\) 上完全碰撞。

### 4.3 保留完整 Gram 就没有压缩

若子空间算法保留所有行间内积，则它保留完整 (E_r)。由上式可反解

\[
 A=(r-s)E_r+(k-s)E_0+sI.
\]

所以在未知顶点置换下比较完整 Gram 矩阵，等价于比较原始邻接矩阵。保留 (E_r,E_s) 的完整 Gram 只把 GI 改写成子空间轨道匹配，没有减少关系域。

由此得到一个逐项可核验的二分。

* 若只保留谱重数、行范数或由谱投影按有限关系类型汇总的低阶 Gram 统计，Shrikhande–rook 是严格碰撞。
* 若保留完整 Gram，算法必须解决原始邻接关系的置换轨道，不能从“高谱重数”推出严格商。

这不是一般子空间方法的不可行性定理。它说明任何声称通过等变谱坐标自动完成关系解析的证明，必须显式处理 \(O(f)\times O(g)\) 的连续轨道和完整离散提升。

## 5. 交叉矩阵的严格 GI 嵌入

高谱重数的内部块也不能保证跨关系容易。给定任意简单图 (Z)，构造一个有色二部关系状态 (B_Z)。

* 左块 \(L=\{\ell_1,\ldots,\ell_m\}\) 和右块 \(R=\{r_1,\ldots,r_m\}\) 使用不同顶点颜色。
* 每个块内部取完全图 (K_m)。完全图是 SRG，且 (-1) 特征值重数为 (m-1)。
* 跨关系有两个颜色。同步关系含有恰好 (\ell_i r_i)，数据关系含有 (\ell_i r_j) 当且仅当 (\{i,j\}\in E(Z))。

设 (φ:B_Z\to B_{Z'}) 是保持颜色的关系同构。同步关系的每条边必须映到同步关系，因此存在同一个置换 (π\in\operatorname{Sym}(m)) 使得

\[
 \phi(\ell_i)=\ell_{\pi(i)},
 \qquad
 \phi(r_i)=r_{\pi(i)}.
\]

数据关系保持等价于

\[
 \{i,j\}\in E(Z)
 \Longleftrightarrow
 \{\pi(i),\pi(j)\}\in E(Z').
\]

因此

\[
 B_Z\cong B_{Z'}\quad\Longleftrightarrow\quad Z\cong Z'.
\]

这里两个内部块甚至是完全图，所有内部谱信息都已知。困难信息完整地位于跨矩阵。若只允许无色简单图，可以用固定大小的边颜色 gadget 替换同步和数据关系，规模仍为 \(O(m)\)，并且同样保留上述双射。

所以一个接受任意跨矩阵、任意内部完整陪集，并在目标时间内返回完整跨陪集的 `CrossMatrixCoset`，将直接给出一般 GI 的同复杂度算法。这个归约是严格的等价性，不是复杂度下界。它表明交叉矩阵步骤本身必须成为新的全局定理，不能被内部 SRG 的谱重数自动消掉。

## 6. 对候选二分的精确否定

以下候选命题是自然但错误的。

> **候选 A。** 若 SRG 的邻接代数和 2-WL 稳定关系相同，则把高重数特征空间压成有限个谱轨道后，必有解析基或严格关系商。

Shrikhande–rook 否定了“有限谱轨道足以解析”的部分。第 4 节说明完整子空间 Gram 又恢复原关系，因此候选 A 没有中间的已证压缩步骤。

> **候选 B。** 内部块都是 SRG 或具有高谱重数时，跨矩阵可以用行范数、奇异值、固定大小子式或有限模式计数替代。

同步匹配归约否定了全输入版本。它的内部块是 (K_m)，而跨关系轨道已经等价于任意图同构。固定支持的模式和固定大小子式只能作声音拒绝测试，不能提供完整陪集。

> **候选 C。** SRG 的低阶关系稳定后，剩余顶点可以按 WL 单元独立置换，得到严格商。

2-WL 在同参数 SRG 上只产生对角、边和非边三类有序关系。若把非单例关系单元独立置换，便会允许不保持原图的置换。同步跨矩阵是这一错误的最小版本。真正可提升的独立置换只有已核验的 twin 块，其核在 2.3 中显式给出。

这些否定不排除使用高支持非局部证书，也不排除未来的新型算法。它们只证明当前四类摘要不能完成逐输入二分。

## 7. 最小不可回避障碍和可提交结论

要把本报告的 `UNRESOLVED` 删除，至少需要一个新的定理满足下列接口。

### 障碍一：等变高支持解析

对所有非 trivial、非 graphic SRG 以及递归产生的有色关系状态，需要在目标时间内构造一族高支持但可比较的测试，使其纤维给出完整不交陪集，或证明所有未分离纤维组成可提升的非阿贝尔商。Shrikhande–rook 表明邻接代数和 2-WL 不足。测试必须证明支撑计数、等变性和完整提升同时成立。

### 障碍二：连续子空间轨道到离散陪集

对重数 \(f=\Theta(n)\) 的特征空间，需要给出不依赖编号的 \(O(f)\) 轨道处理，并返回实际顶点置换的全部离散提升。只给正交基、范数、奇异值或一个子空间代表都不够。保留完整 Gram 又回到原始邻接关系。

### 障碍三：任意跨矩阵的完整传输

即使两个 SRG 内部块已经完全求解，跨矩阵仍可能是同步匹配编码的任意图。任何成功的跨矩阵程序必须说明它在哪里利用了额外结构。对任意跨矩阵的无条件程序已经包含一般 GI。

因此目前能提交的最强结论是下列条件性报告。

> **可证部分定理。** `CertifiedSRGRelationStep` 的每个 `EMPTY`、`Resolve` 和 `Quotient` 输出都声音且完整，成功时间为 
> 
> \(\exp(O((\log n)^2/\log^2\log n))\)。
> 
> **边界。** 该程序对未产生唯一有根模式纤维且没有可核验 twin 商的状态返回 `UNRESOLVED`。邻接代数、2-WL、谱重数、基无关低阶子空间摘要和一般跨矩阵压缩都没有证明能消除这个状态。

这个结论没有声称解决一般图同构，也没有把谱签名当作顶点坐标。它把需要新突破的最小接口具体化为可审计的高支持等变解析或完整非阿贝尔商提升定理。

