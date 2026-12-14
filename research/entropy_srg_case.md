# 强正则图与高谱重数分支

本文记录强正则图（strongly regular graph，简称 SRG）分支中可以严格证明的算法结构、复杂度账本以及尚未证明的最小引理。本文不把未知的等变层级构造当作黑盒算法，因此结论是一个可验证的条件性定理和一个明确的公开缺口。

## 1. 输入、已知结构与边界

图 (X) 是参数为 ((v,k,\lambda,\mu)) 的强正则图，意思是每个顶点度数为 (k)，相邻点有 (\lambda) 个公共邻点，不相邻点有 (\mu) 个公共邻点。补图仍是强正则图。输入校验只需要计算度数和两类公共邻点数，时间为输入长度的多项式。

按 Babai 的术语，(X) 是 trivial 的，如果 (X) 或补图不连通。此时它是等阶团的不交并，图同构由连通分量大小直接决定。(X) 是 graphic 的，如果 (X) 或补图是某个图的线图。强正则的线图根只能是完全图 (K_t) 或等部完全二部图 (K_{t,t})。标准线图识别和 Whitney 根重构可以在多项式时间内完成。完全图和小规模 Whitney 例外单独比较即可。因此 trivial 和 graphic 分支是确定性的多项式时间分支。

对非 trivial、非 graphic 的 SRG，Babai 的厚度定理给出
\[
  \theta(\operatorname{Aut}(X))
  =O\!\left(\frac{(\log v)^2}{\log\log v}\right),
\]
其中厚度是自同构群所包含的最大交错群 (A_t) 的阶数参数。原始论文明确指出，厚度界本身没有立即的算法结论，缺少的是满足相同群约束的组合子结构层级。见 [Babai, *On the Automorphism Groups of Strongly Regular Graphs*](https://people.cs.uchicago.edu/~laci/papers/13augSRG.pdf)，摘要和第 1.1、1.2 节，尤其是对层级缺口的说明。

厚度与 (\hat\Gamma_d) 或 (Γ_d) 条件必须分开。厚度仅限制可出现的交错组成因子，不能排除大型 Lie 型简单群。一个群的厚度小，不自动意味着它属于可以直接使用有界组成因子算法的 (\hat\Gamma_d)。因此以下复杂度推导在使用有界因子字符串子程序时，显式假设层级证书同时给出 (\hat\Gamma_D) 组成因子证书。

## 2. 两个确定性的 SRG 预处理

### 2.1 参数、补图和特殊族

```text
SRGPrecheck(X):
    计算 v、所有度数、相邻点公共邻点数、非相邻点公共邻点数
    若不存在统一的 (v,k,lambda,mu)，返回 NOT_SRG
    对 X 和 complement(X) 分别做连通分量分解
    若一方不连通，返回 TRIVIAL_CERTIFICATE
    对 X 和 complement(X) 做线图识别和根重构
    若一方为 L(K_t) 或 L(K_{t,t})，返回 GRAPHIC_CERTIFICATE
    返回 NONTRIVIAL_NON_GRAPHIC 以及参数
```

这些证书只使用实际邻接位。若一张输入图进入特殊分支而另一张没有相同证书，直接拒绝。两个 trivial 图的分量大小多重集相同当且仅当它们同构。graphic 分支则比较重构的根图及补图，Whitney 的两个小例外在常数规模内处理。

### 2.2 成对个体化的四格分割

给定两个不同顶点 (u,v)，定义 (C_{ab}(u,v)) 为相对于 (u,v) 的邻接模式，其中 (a,b\in\{0,1\})，且 (a) 表示是否邻接 (u)，(b) 表示是否邻接 (v)。删除 (u,v) 后有四个颜色类。

```text
SRGPairPartition(X,u,v):
    if u == v: reject
    C11 <- N(u) intersect N(v)
    C10 <- N(u) \ (C11 union {v})
    C01 <- N(v) \ (C11 union {u})
    C00 <- V(X) \ ({u,v} union C11 union C10 union C01)
    返回四个有颜色的类以及所有类间邻接矩阵
```

若 (u,v) 相邻，则
\[
(|C_{11}|,|C_{10}|,|C_{01}|,|C_{00}|)
=(\lambda,k-1-\lambda,k-1-\lambda,v-2k+\lambda).
\]
若 (u,v) 不相邻，则
\[
(|C_{11}|,|C_{10}|,|C_{01}|,|C_{00}|)
=(\mu,k-\mu,k-\mu,v-2k+\mu).
\]

这个分割是完全等变的。任何把 (u,v) 映到 (u',v') 的同构都保持四个颜色类及其有序类间表。它提供了一个正确的入口，但没有保证最大类显著缩小。特别是 (C_{00}) 可以有线性大小，所以成对个体化本身不能给出目标复杂度。

## 3. 关联方案的硬障碍

SRG 的邻接矩阵 (A) 满足
\[
 A^2=(\lambda-\mu)A+(k-\mu)I+\mu J.
\]
因此由 (I,A,J) 生成的邻接代数维数至多为三。所有只使用这个代数的谱证书、迹证书和低阶邻接多项式，都只依赖于 ((v,k,\lambda,\mu))。

更强地，2-WL 在同参数 SRG 上立即稳定。对任意有序点对 ((x,y))，其初始颜色是对角、邻接或非邻接。一次 2-WL 更新所需的每个颜色三元组计数就是 SRG 的交数。交数只由 ((v,k,\lambda,\mu)) 决定，所以更新后颜色不变。于是同参数 SRG 的 rank-3 关联方案相同，任何只把这个方案压缩成商的算法都无法区分它们。

这解释了为什么必须使用高支持证书或带有完整提升数据的非局部商。它也排除了将“谱重数很高”直接等同于“存在可计算的短商”的做法。

## 4. Shrikhande 图和 (4\times4) rook 图

这是最小的同参数非同构 SRG 对之一。两者参数均为
\[
(v,k,\lambda,\mu)=(16,6,2,2),
\]
谱均为 (6^1,2^6,(-2)^9)，并且上述三维邻接代数完全相同。

rook 图 (R) 的顶点是 (mathbb Z_4^2)，两点相邻当且仅当它们同一行或同一列。它有八个 4-团，分别是四行和四列。任何含三个点的团必须落在同一行或同一列，因此这八个 4-团也是全部的最大 4-团。

Shrikhande 图 (S) 是 (mathbb Z_4^2) 上连接集
\[
 C=\{(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)\}
\]
的 Cayley 图。若一个 4-团包含零点，则其余三个点必须是 (C) 中两两相邻的点。由模 4 相减可见，(C) 的诱导图是一个 6-圈，没有三角形。因此 (S) 没有 4-团。枚举所有顶点作为团中零点即可证明 (S) 和 (R) 不同构。

```text
ShrikhandeRookCertificate(X):
    enumerate all 4-subsets and test the six induced edges
    return number_of_K4(X)
```

直接枚举复杂度为 (O(v^4))，对该固定规模例子是常数。更有意义的是，这个证书说明一个高支持模板可以打破 rank-3 碰撞，但没有给出任意 SRG 上都存在低支持分离模板的证明。对一般参数，必须证明模板搜索、等变分区和完整陪集提升同时满足复杂度界。

## 5. 条件性全局传输算法

下面给出一个严格的条件性算法。条件部分单独命名，避免把公开缺口藏在伪代码中。

记 (x=\log(v+2))，(L=\log(x+2))，并令
\[
 b=\left\lceil\frac{x}{L^2}\right\rceil,
 \qquad
 \tau=C\frac{x^2}{L}.
\]

`SupportTests` 枚举所有显式支持不超过 (b) 的模板。模板可以是有根小图计数、加权共同邻集、有限 Young 块、有限域秩或其他有限 DAG 描述的统计量。每个模板通过动态规划或有限矩阵运算精确计算。模板总数及总时间满足
\[
 G(x)=\exp\!\left(O\!\left(\frac{x^2}{L^2}\right)\right).
\]

```text
SRGCompleteCoset(X,Y,C):
    PX <- SRGPrecheck(X)
    PY <- SRGPrecheck(Y)
    if either result is NOT_SRG: return EMPTY
    if parameters or special certificates disagree: return EMPTY
    if either result is TRIVIAL_CERTIFICATE or GRAPHIC_CERTIFICATE:
        return ExactSpecialCoset(X,Y,C)

    S <- initial colored relation state for (X,Y,C)
    return SRGTransfer(S)

SRGTransfer(S):
    N <- active relation-domain size of S
    if N <= N0:
        enumerate all extensions of the current coset and verify every edge
        return the complete union of accepted cosets

    x <- log(N+2); L <- log(x+2); b <- ceil(x/L^2)
    T <- SupportTests(S,b)
    P <- ExactEquivariantFiberPartition(S,T)
    if P is complete, disjoint, and every child has
           log(|Domain(child)|+2) <= x - c*x/L:
        answer <- EMPTY
        for child in P:
            answer <- ExactCosetUnion(answer, SRGTransfer(child))
        return answer

    Q <- BuildSRGQuotient(S,T)
    if Q returns complete quotient map, complete kernel generators,
       representative lifts, and all target twists, and
           log(|Domain(Q)|+2) <= x - c*x/L:
        answer <- EMPTY
        for certified lift in Q:
            answer <- ExactCosetUnion(answer, SRGTransfer(lift))
        return answer

    return UNRESOLVED
```

`ExactEquivariantFiberPartition` 的前提是输出纤维两两不交且并为当前候选陪集的全部扩展。`BuildSRGQuotient` 必须返回商映射、完整核生成元、每个商同构的提升以及所有目标侧扭曲。只给出商的像而不返回核和提升，不能产生完整自同构群或完整同构陪集。

### 条件性定理

假设对每一个非 trivial、非 graphic 的 SRG 状态，`SRGTransfer` 的两个成功分支之一总能在时间
\[
\exp\!\left(O\!\left(\frac{x^2}{L^2}\right)\right)
\]
内返回完整的不交分支，并且每个递归子状态满足
\[
\log(N_{child}+2)\le x-cx/L.
\]
再假设每个认证商的群作用有显式的 (\hat\Gamma_D) 组成因子证书，其中 (D=(\log N)^{O(1)})，并且这些群的完整陪集运算可用
\[
\exp(O(\log N\log(D+2)))
\]
时间完成。则 SRG 同构和完整同构陪集可在
\[
\exp\!\left(O\!\left(\frac{(\log v)^2}{\log\log v}\right)\right)
=\exp(o((\log v)^2))
\]
的确定性位时间内完成。

#### 证明

令 (T(x)) 是最大递归时间。支持测试和分支汇总给出
\[
 T(x)\le\exp(Ax^2/L^2)\bigl(1+T(x-cx/L)\bigr).
\]
取势函数
\[
 H(x)=B\frac{x^2}{\log(x+2)}.
\]
对充分大的 (x)，均值定理给出
\[
 H(x)-H(x-cx/L)\ge B'\frac{x^2}{L^2}.
\]
令 (B) 足够大，使 (B'\ge 2A)，再把有限的 (N<N_0) 吸收入常数，即得
\[
 T(x)\le exp(H(x)+O(x))
 =\exp\!\left(O\!\left(\frac{x^2}{\log x}\right)\right).
\]
代入 (x=\log(v+2)) 即得目标界。

正确性用候选陪集不变式归纳。状态 (S) 的候选集合定义为所有满足已处理颜色和关系表的物理置换组成的陪集。完整纤维分割保持两两不交并覆盖候选集合。完整商证书的核生成元和代表提升保持相同性质。递归叶逐条检查原始邻接位，所以保留的置换恰好是同构。`ExactCosetUnion` 只合并实际不交的陪集并保留源侧稳定子生成元，最终返回完整陪集而非一个代表。

## 6. 现有定理与目标算法之间的确切缺口

上面的条件性定理需要两个额外结论，而 Babai 的厚度定理只给出第一层结构约束。

### 缺口 A：等变高支持传输

需要证明下列命题。

> **SRG 高支持传输引理。** 对任意非 trivial、非 graphic SRG 以及任何由先前递归产生的有色关系状态，存在确定性的 `SupportTests`、完整等变纤维分割或完整核提升商，使支持成本为 (\exp(O(x^2/L^2)))，且每个子状态的活动对数规模下降 (\Omega(x/L))。

这个引理不能只说“某个高阶不变量最终区分图”。它必须给出分支的全部同构、源稳定子、商核、代表提升和目标扭曲。否则即使判定可行，也不能满足完整陪集要求。

### 缺口 B：厚度到可计算因子层级

即使已构造一个子结构层级，Babai 的界仍只说每个相关自同构群的厚度至多 (\O(x^2/L))。经典 Luks 计费使用原始阶数界 (N^{O(\tau)})，在这里变成
\[
\exp\!\left(O\!\left(\frac{x^3}{L}\right)\right),
\]
并不满足 (\exp(o(x^2)))。要得到上面的目标界，需要层级证书同时保证所有非阿贝尔组成因子属于可处理的 (\hat\Gamma_D)，并能在输入长度内构造相应的群同态、核和提升。

厚度界本身不能推出这个条件。一般而言，存在厚度小而最小忠实置换次数很大的 Lie 型群。因此把厚度数值直接代入 (\hat\Gamma_D) 字符串算法是逻辑错误。

### 缺口 C：不能用未知的自同构群作为输入

`Aut(X)` 的精确生成元、轨道和正规链不能预先调用。计算它们本身包含 SRG 同构问题。任何算法必须从邻接矩阵和有限支持证书构造这些数据，并证明每一步是等变且完整的。

## 7. 为什么简单的全局 quotient 不够

设试图把 (m) 个自然顶点坐标等变压到 (r<m) 个坐标，同时保留完整置换陪集。等变性会诱导群同态 (S_m\to S_r)。当 (m\ge5) 时，若核平凡则 (m!\le r!)，矛盾。若核包含 (A_m)，像至多二阶，无法保留完整的顶点置换和目标扭曲。因此简单的忠实坐标压缩不能承担缺口 A。

同步匹配也不能删除未检查的交叉关系。将任意图 (Z) 复制成左右两侧，加入匹配边并把每条原边编码成两条跨边。保持匹配和颜色的同构仍然等价于 (Z) 的原始同构。删除跨边残余会错误合并不同图，保留残余则等价于保留原始 GI 实例。

这些论证不是复杂度下界，只排除了两类看似能够自动产生高支持 quotient 的简化方案。

## 8. 结论

强正则图分支已经有一个严格可复用的骨架。

1. trivial 和 graphic SRG 可在多项式时间内处理。
2. 非 trivial、非 graphic SRG 的自同构群有 (O((\log n)^2/\log\log n)) 厚度界。
3. 2-WL、谱和 rank-3 关联方案无法打破同参数碰撞。
4. Shrikhande 与 rook 图可以由 4-团证书严格区分，但这个有限证书不推广成任意 SRG 的低支持界。
5. 若证明 SRG 高支持传输引理并补充可计算的 (\hat\Gamma_D) 层级，则递归势函数给出 (\exp(O((\log n)^2/\log\log n))) 的完整陪集算法。
6. 目前公开结果没有证明缺口 A 或 B。Babai 原文把缺少组合层级列为主要挑战。因此本报告不能声称已经得到一般 SRG，更不能声称已经解决一般 GI。

对项目的最小可检验目标是证明缺口 A 的一个明确子情形，例如对所有非 graphic SRG，在至多 (O(\log n/\log\log n)) 个等变锚点之后，支持宽度 (b=\lceil x/L^2\rceil) 的模板必然产生完整的 \Omega(x/L) 对数域下降。即便这个子情形成立，还需要单独验证完整核提升和缺口 B。
