# 自然 `Sym(m)` 作用下的高支持关系解析：可闭合分支与硬障碍

## 结论摘要

本报告专门处理

\[
  \Omega_m=\binom{[m]}2,\qquad N=|\Omega_m|=\binom m2,
\]

上的自然 `Sym(m)` 作用。输入关系是任意二元关系

\[
 R\subseteq\Omega_m\times\Omega_m,
\]

而目标是输出完整的关系同构陪集

\[
 \operatorname{Iso}(R,T)=
 \{\pi\in\operatorname{Sym}(m):
   R(S,Q)=T(\pi S,\pi Q)\;\forall S,Q\in\Omega_m\}.
\]

这里给出一个真实的高支持压缩分支和它的完整陪集提升。取一个大小为 `s` 的原子支持 `U`，令

\[
 K_U=\operatorname{Sym}([m]\setminus U)
\]

逐点固定 `U`。若 `R` 对 `K_U` 的同步作用不变，则 `K_U` 在 `\Omega_m` 上只有

\[
 \binom{s}{2}+s+1=O(s^2)
\]

个位置轨道，但二元关系必须使用 `K_U` 在 `\Omega_m^2` 上的对角轨道。后者只有 `O(s^4)` 个类型，关系可以无损地下沉到这张完整的轨道关系表，任何商同构都可以用 `K_U` 的完整核提升成陪集。这个分支在

\[
 s=O(\log m/\log\log m)
\]

时枚举成本为

\[
 \exp\!\left(O\left(\frac{(\log m)^2}{\log\log m}\right)\right)
 =\exp(o((\log m)^2)).
\]

它是一个可证明的严格商，而非把一般 GI 重新命名。

该分支不能覆盖任意关系。对任意无大团、无大独立集的图 `X`，令 `u_X` 是其边集在 `\Omega_m` 上的指示向量，并令

\[
 R_X(S,Q)=u_X(S)u_X(Q).
\]

这是一个对称的秩一二元关系，且

\[
 R_X\cong R_Y\quad\Longleftrightarrow\quad X\cong Y.
\]

若 `R_X` 对 `K_U` 不变，则 `[m]\setminus U` 必须是团或独立集。因此存在图族迫使

\[
 |U|\ge m-O(\log m).
\]

此时支持枚举为 `m^{\Omega(m)}`。这排除了“所有关系都有小对称商”的补全引理。

此外，`\Omega_m` 的 Johnson 关联代数只有三个轨道基元。对上述秩一关系，**所有**只使用这三个基元和关系矩阵的非交换迹词都只依赖 `m`、边数和度平方和。于是两个非同构的同度正则图（例如 Shrikhande 图和 `4\times4` 车图）在整条迹词族上完全碰撞。这排除了仅靠 Johnson 关联代数、谱、行列式或任意长度迹词完成关系解析的路线。

因此当前可保留的结果是一个完整的 `K_U` 不变分支、它的复杂度审计，以及三个明确缺口。

1. 没有证明每个关系存在 `s=o(\log m)` 的 `K_U` 不变支持。
2. 没有证明小非阿贝尔稳定子可以在同等预算内被识别并完整提升。
3. 任何声称由关联代数迹词得到全输入算法的证明都会被秩一正则图提升反例击穿。

本报告不声称解决一般 GI。

---

## 1. 作用、关系和完整陪集

令 `V=[m]`，`\Omega=\binom V2`。置换 `\pi\in S_m` 在 `\Omega` 上的作用写成

\[
 \pi\{i,j\}=\{\pi(i),\pi(j)\}.
\]

对关系矩阵 `A_R\in\{0,1\}^{N\times N}`，同步共轭作用为

\[
 (\pi\cdot A_R)[S,Q]
   =A_R[\pi^{-1}S,\pi^{-1}Q].
\]

关系同构判定要求判断 `A_T=\pi\cdot A_R`，而完整输出还必须给出一个代表 `q` 和源侧核生成元 `K`，使

\[
 \operatorname{Iso}(R,T)=qK
\]

或在分支状态下给出不交陪集并。只输出一个代表不能支持父层的核提升和目标侧扭曲。

一个直接的 GI 嵌入是将 `m` 点图 `X` 的边集写成

\[
 u_X(\{i,j\})=1_{\{i,j\}\in E(X)}.
\]

更强的是对称秩一提升

\[
 A_X^{(1)}=u_Xu_X^{\mathsf T},
 \qquad
 R_X(S,Q)=u_X(S)u_X(Q).
\]

当 `E(X)\ne\varnothing` 时，两个非负 `0/1` 向量的外积相等蕴含向量相等。因此

\[
 A_X^{(1)}=\pi\cdot A_Y^{(1)}
 \quad\Longleftrightarrow\quad
 u_X=\pi\cdot u_Y
 \quad\Longleftrightarrow\quad X\cong Y.
\]

空图单独由边数处理。于是即使二元关系被限制为对称秩一关系，自然作用下也已经包含一般 GI。

---

## 2. 一个可以闭合的高支持商分支

### 2.1 `K_U` 的轨道

取 `U\subseteq V`，`|U|=s`，并令

\[
 W=V\setminus U,
 \qquad K_U=\operatorname{Sym}(W)
\]

逐点固定 `U`。当 `|W|\ge4` 时，`K_U` 在 `\Omega` 上的轨道恰为以下三类。

1. `C_{ij}=\{\{i,j\}\}`，其中 `i,j\in U`。共有 `\binom{s}{2}` 个。
2. `L_i=\{\{i,w\}:w\in W\}`，其中 `i\in U`。共有 `s` 个。
3. `D=\binom W2`。共有一个。

`|W|<4` 时轨道数只会更小，直接按有限例外表处理即可，以下复杂度讨论只需考虑 `|W|\ge4`。

记这些轨道单元的集合为 `\mathcal C_U`。其大小为

\[
 q_s=|\mathcal C_U|=\binom{s}{2}+s+1.
\]

### 2.2 精确不变性检查

令 `\Gamma_U` 是 `K_U` 的相邻换位生成元，例如把 `W` 按输入编号排序后取相邻换位。定义

\[
 \operatorname{KInvariant}(R,U)
 \Longleftrightarrow
 A_R[\sigma S,\sigma Q]=A_R[S,Q]
 \quad\forall \sigma\in\Gamma_U,\;S,Q\in\Omega.
\]

由于 `\Gamma_U` 生成 `K_U`，这个有限检查等价于对整个 `K_U` 的同步不变性。它不能用一个随机哈希替代。直接使用完整矩阵检查需要

\[
 O(|\Gamma_U|N^2)=m^{O(1)}
\]

次位操作。

这里有一个必须保留的二元关系细节。`K_U` 对 `\Omega` 的单点轨道 `C,D` 之积 `C\times D` 一般还会分裂成多个对角轨道。例如两个 `W` 交叉边是否共享同一个 `W` 原子，在单点轨道中看不出来。因而不能把 `R(S,Q)` 直接写成只依赖 `C,D` 的商矩阵。

正确对象是

\[
 \mathcal P_U=\Omega^2/K_U,
\]

即 `K_U` 在有序位置对 `(S,Q)` 上的轨道集合。一个轨道类型记录 `S,Q` 中出现的 `U` 原子标签，以及至多四个 `W` 槽位之间的相等分拆。相等分拆最多有 `B_4=15` 种，因此

\[
 p_s=|\mathcal P_U|
 \le 15\sum_{a,b\le2}\binom{s}{a}\binom{s}{b}
 =O(s^4).
\]

任意延拓 `q_\theta` 对 `W` 的具体编号都只会同时重命名这些槽位，因此它把 `\mathcal P_U` 到 `\mathcal P_{U'}` 的映射完全由 `\theta` 决定，与延拓选择无关。

若不变性成立，定义完整轨道关系表

\[
 \widehat R_U(\tau)=R(S,Q),
 \qquad (S,Q)\in\tau\in\mathcal P_U.
\]

定义良好性正是 `K_U` 的同步不变性。商对象还要记录每个 `\tau` 的大小，或一个可计算的轨道代表和大小，以支持精确的运输。`\widehat R_U` 保留了 `R` 的每一位信息，因为每个有序位置对恰好属于一个 `\tau`，它不是低阶统计，也不是把 `C\times D` 内部的相对位置丢掉。

### 2.3 完整陪集提升定理

设 `U,U'\subseteq V` 大小均为 `s`，`R,T` 分别对 `K_U,K_{U'}` 不变。设 `\theta:U\to U'` 是双射，`q_\theta` 是任意把 `\theta` 延拓到 `V` 的置换。则 `q_\theta K_U q_\theta^{-1}=K_{U'}`，并且

\[
 \widehat R_U(\tau)
 =\widehat T_{U'}(q_\theta\tau)
 \quad\forall\tau\in\mathcal P_U
 \tag{Q}
\]

当且仅当

\[
 q_\theta K_U
 =K_{U'}q_\theta K_U
 \subseteq \operatorname{Iso}(R,T).
 \tag{L}
\]

这里的双陪集写法保留父层所需的两侧核，虽然在本特例中左核是共轭的右核，二者集合相同。

**证明。** 若 (Q) 成立，则 `q_\theta` 把 `R` 的每个对角轨道块送到 `T` 的同值对角轨道块，故 `q_\theta\cdot R=T`。任意 `k\in K_U` 有 `R(kS,kQ)=R(S,Q)`，所以 `q_\theta k` 也给出同构。任意 `k'\in K_{U'}` 由 `k'=q_\theta kq_\theta^{-1}` 写成左侧共轭，故 `k'q_\theta k` 也给出同构。

反过来，若 `q_\theta k` 是同构，则它把 `K_U` 对角轨道送到 `K_{U'}` 对角轨道，且每个轨道块上的关系值保持，所以 (Q) 成立。证毕。

这一定理的关键是商关系仍然是一个**完整轨道关系表**。只保留单点轨道块的边数、`C\times D` 的总边数或谱会失去 (L)。

### 2.4 环境作用的基大小下界

这条商分支不能把环境作用的普通基误认为关系相关的小基。若 `B\subseteq\Omega` 是 `S_m` 在二元子集上的普通基，令 `U_B` 为 `B` 中所有二元组的原子并。若 `|V\setminus U_B|\ge2`，交换这两个未出现的原子会逐点固定 `B`，却不是恒等置换。因此

\[
 |U_B|\ge m-1,
 \qquad
 |B|\ge\left\lceil\frac{m-1}{2}\right\rceil.
\]

这是环境 `S_m` 作用的线性基下界。关系 `R` 的稳定子可能有更小的基，但求出这个关系相关稳定子已经是关系解析问题本身，不能把上述下界直接替换成 `o(\log m)` 的免费证书。

---

## 3. 完整伪代码和复杂度审计

下面的子程序只在支持覆盖证书成立时返回精确陪集。若没有小支持，它返回 `UNRESOLVED`，不会把一般 GI 藏在一个黑盒中。

```text
InvariantSupportCoset(R, T, m, s):
    SR <- empty list of supports U of size s
    ST <- empty list of supports U' of size s

    for every U subset of [m] with |U| = s:
        KU <- pointwise stabilizer Sym([m] \ U)
        if KInvariant(R, U, KU):
            orbitalsU <- JohnsonPairOrbitals(U)
            QR[U] <- QuotientOrbitalRelation(R, orbitalsU)
            append U to SR

    for every U' subset of [m] with |U'| = s:
        KU' <- pointwise stabilizer Sym([m] \ U')
        if KInvariant(T, U', KU'):
            orbitalsU' <- JohnsonPairOrbitals(U')
            QT[U'] <- QuotientOrbitalRelation(T, orbitalsU')
            append U' to ST

    if SR is empty:
        return UNRESOLVED
    if ST is empty:
        return EMPTY_COSET

    Answers <- empty exact coset union
    for U in SR:
        for U' in ST:
            for every bijection theta: U -> U':
                q <- canonical extension of theta to [m]
                if QuotientOrbitalEqualUnderTheta(QR[U], QT[U'], theta):
                    KU  <- pointwise stabilizer Sym([m] \ U)
                    KU' <- pointwise stabilizer Sym([m] \ U')
                    add the exact coset (KU' * q * KU) to Answers

    return ExactCosetUnion(Answers)
```

`JohnsonOrbitCells` 只产生 `q_s=O(s^2)` 个位置单元，但 `JohnsonPairOrbitals` 产生的是完整的 `p_s=O(s^4)` 个有序位置对轨道。`KInvariant` 使用 `m-s-1` 个换位生成元和完整 `N\times N` 关系表。`QuotientOrbitalRelation` 扫描一次关系表，把每个位置对归入一个 `\tau\in\mathcal P_U`，并填入至多 `p_s=O(s^4)` 个商位。

支持和双射枚举数满足

\[
 \binom ms^2s!\le m^{2s}.
\]

若 `s=O(\log m/\log\log m)`，则

\[
 m^{2s}
 =\exp\!\left(O\left(\frac{(\log m)^2}{\log\log m}\right)\right).
\]

每个候选的关系检查和商构造是 `m^{O(1)}` 位时间。缓存 `QR[U]`、`QT[U']` 后总位复杂度为

\[
 \exp\!\left(O\left(\frac{(\log m)^2}{\log\log m}\right)\right),
\]

加上输入关系的读取成本 `N^2=m^{O(1)}`。输出每个核只需 `m-s-1` 个换位生成元和一个目标扭曲。不同 `theta` 产生的陪集可能相同，`ExactCosetUnion` 必须按精确陪集相交测试合并，不能用有碰撞风险的哈希键。

若候选数为 `Q\le m^{2s}`，朴素的两两陪集相交与合并至多增加 `Q^2m^{O(1)}`，仍是
`\exp(O((\log m)^2/\log\log m))`。因此这里没有把一个潜在的 `Q!` 或群阶枚举藏进“合并”步骤。

**完备性条件。** 若 `R` 至少有一个大小为 `s` 的 `K_U` 不变支持，则任何 `R\to T` 的同构把该支持送到 `T` 的同样支持。因此 `SR,ST` 的全部枚举给出完整 `Iso(R,T)`。若 `SR` 为空，程序不能返回 `EMPTY`，因为关系可能仍然可同构。该点是程序返回 `UNRESOLVED` 的必要原因。

---

## 4. 小支持商不能覆盖一般关系

### 4.1 秩一图提升的等价性

对 `m` 点图 `X`，令 `u_X` 是边指示向量，`R_X=u_Xu_X^{\mathsf T}`。若 `X,Y` 非空，则

\[
 R_X=\pi\cdot R_Y
 \quad\Longleftrightarrow\quad
 X\cong Y.
\]

所以对二元关系的完整算法即使只处理对称秩一关系，也必须处理一般 GI。

### 4.2 `K_U` 不变性迫使大团或大独立集

假设 `R_X` 对 `K_U` 不变且 `E(X)\ne\varnothing`。取任意 `Q` 使 `u_X(Q)=1`。对所有 `k\in K_U`，有

\[
 u_X(kS)u_X(kQ)=R_X(kS,kQ)=R_X(S,Q)=u_X(S).
\]

因为 `u_X(kQ)` 也必须为一，得到

\[
 u_X(kS)=u_X(S)\qquad\forall S\in\Omega.
\tag{*}
\]

也就是说，边集向量本身在 `K_U` 下不变。特别地，所有完全落在 `W=V\setminus U` 的二元组属于同一个轨道 `D`，所以 `X[W]` 必须是完全图或空图。对每个 `i\in U`，所有边 `\{i,w\}` 的状态也必须对 `w\in W` 相同。

### 4.3 无大团、无大独立集图族

对随机图 `G(m,1/2)`，固定一个大小为 `t` 的集合成为团或独立集的概率为

\[
 2\cdot2^{-\binom t2}.
\]

当 `t=\lceil 3\log_2 m\rceil` 时，乘以 `\binom mt` 后趋于零。因此存在图 `X_m` 满足

\[
 \omega(X_m),\alpha(X_m)<3\log_2 m.
\]

对该图的秩一关系 `R_{X_m}`，若 `|U|<m-3\log_2m`，则 `W` 含有至少 `3\log_2m` 个顶点，既不是团也不是独立集，和 (*) 矛盾。因此任何 `K_U` 不变支持都满足

\[
 |U|\ge m-O(\log m).
\]

相应的支持枚举至少需要

\[
 m^{\Omega(m)}=\exp(\Omega(m\log m))
\]

次尝试，远超 `\exp(o((\log m)^2))`。这是一个明确的失败引理，而不是“还没有找到证明”。

### 4.4 信息量版本的障碍

任意 `R\subseteq\Omega^2` 的数量为 `2^{N^2}`。模去 `S_m` 的轨道大小至多 `m!`，所以关系轨道数至少为

\[
 2^{N^2}/m!=2^{\Theta(m^4)}.
\]

若一个等变完整压缩把每个关系送到带 `b=\operatorname{polylog}(m)` 位标签的 `M` 顶点普通图，并且图同构等价于原关系轨道，则输出总数至多

\[
 2^{O(M^2+Mb)}.
\]

必须有

\[
 M^2+Mb\ge N^2-O(m\log m),
\]

从而

\[
 M=\Omega\!\left(\frac{N}{\operatorname{polylog}(m)^{1/2}}\right).
\]

因此对任意二元关系，简单图式的等变压缩不能把 `N=\Theta(m^2)` 降到 `N^\alpha`，其中 `\alpha<1` 为固定常数。标签若携带 `\Theta(m^4)` 位关系本身，则这只是改名而非压缩。

---

## 5. Johnson 关联代数与非交换迹词的完整碰撞

### 5.1 中心化代数

令 `V_2=\mathbb Q^\Omega`。`S_m` 在二元子集上的置换模分解为

\[
 V_2\cong [m]\oplus[m-1,1]\oplus[m-2,2]
\]

（`m\ge4`），每个不可约分量重数一。故

\[
 \mathcal C=\operatorname{End}_{S_m}(V_2)
\]

是三维交换代数。取基

\[
 C_0=I,\qquad
 C_1[S,Q]=1_{|S\cap Q|=1},\qquad
 C_2[S,Q]=1_{|S\cap Q|=0}.
\]

这正是 `J(m,2)` 的 Bose--Mesner 代数，且 `C_i` 都满足

\[
 \rho(\pi)C_i\rho(\pi)^{-1}=C_i.
\]

### 5.2 所有迹词只看三个二次矩

令 `R=uu^{\mathsf T}`，并定义

\[
 \eta_i(u)=u^{\mathsf T}C_i u,\qquad i=0,1,2.
\]

由于 `C_i` 的乘积仍在 `\mathcal C` 中，且

\[
 RCR=(u^{\mathsf T}Cu)R=\eta(C)R,
\qquad
 R^2=\eta_0R,
\]

任意由 `C_0,C_1,C_2,R` 构成的循环迹词都可反复化约为 `m` 只、结构常数和 `\eta_0,\eta_1,\eta_2` 的多项式。更明确地，含至少一个 `R` 的词循环移位后反复使用 `RCR=\eta(C)R`，最后只留下一个 `R` 和一个 `C\in\mathcal C`，其迹为

\[
 \operatorname{tr}(CR)=u^{\mathsf T}Cu.
\]

没有 `R` 的词只由 Johnson 代数的结构常数决定。因此不论词长是多少，迹词族都不会看到 `u` 在具体二元子集上的位置。

同样，任何形如 `C+zR` 的特征多项式由矩阵行列式引理写成

\[
 \det(\lambda I-C-zR)
 =\det(\lambda I-C)
  \bigl(1-z\,u^{\mathsf T}(\lambda I-C)^{-1}u\bigr),
\]

而 `C` 的逆的有理函数仍在三维代数中，所以它也只依赖三个 `\eta_i`。由迹幂得到的任意“谱式非交换不变量”同样碰撞。

更一般地，关联代数中的任意一个基词在化约后要么仍属于 `\mathcal C`，要么是一个标量乘以

\[
 C_a R C_b=(C_a u)(u^{\mathsf T}C_b),
 \qquad C_a,C_b\in\mathcal C.
\]

对后一类使用一次秩一行列式引理，所需的有理函数是

\[
 u^{\mathsf T}C_b(\lambda I-C)^{-1}C_a u,
\]

它仍是 `\eta_0,\eta_1,\eta_2` 的线性组合。故任意单词矩阵的特征多项式也不会恢复 `u` 的坐标位置。

### 5.3 正则图反例

若 `X` 是 `k`-正则图，`u=u_X`，则

\[
 \eta_0=|E(X)|=\frac{mk}{2},
\]

\[
 \eta_1=\sum_{v\in V}d(v)(d(v)-1)=mk(k-1),
\]

\[
 \eta_2=|E(X)|^2-\eta_0-\eta_1.
\]

所以任意两个 `m` 点 `k`-正则图的全部 Johnson 关联代数迹词都相同，即使它们不同构。作为具体压力测试，可取 Shrikhande 图和 `4\times4` 车图。二者都是参数 `(16,6,2,2)` 的非同构强正则图，前者团数为三，后者含行列四团。它们的 `R_X=u_Xu_X^{\mathsf T}` 在上述所有迹词、特征多项式和中心化代数投影上完全碰撞。

这不是固定低阶矩的失败，而是任意词长的失败。若想从 `R` 恢复 `u`，必须读取相对于某个非中心化坐标系的矩阵信息，或者构造一个新的完整等变互连器。前者直接面对原始 GI，后者正是未证明的非交换强完全化定理。

---

## 6. 双陪集递归的安全接口

高支持分支若不满足全对称核，可尝试只找部分原子映射 `\theta:U\to U'`，令

\[
 H=\operatorname{Stab}_{S_m}(U,\theta),
 \qquad
 H'=\operatorname{Stab}_{S_m}(U',\theta^{-1}),
\]

并对 `H' q H` 做关系解析。安全的接口必须明确返回完整陪集并，而不能把 `H' q H` 当成单个候选置换。

```text
SafeRelationBicosets(R, T, support_budget s):
    for every partial bijection theta: U -> U', |U|=|U'|<=s:
        q <- canonical extension(theta)
        H  <- exact stabilizer of theta on the source
        H' <- exact stabilizer of theta on the target

        F <- CertifiedRelationFilter(R, T, q, H, H')
        if F = EXACT_EMPTY:
            continue
        if F = EXACT_BICOSET_UNION:
            emit all returned H' * q_i * H with kernel generators
        else:
            return UNRESOLVED
    return ExactCosetUnion(all emitted bicosets)
```

若 `CertifiedRelationFilter` 只使用支撑至多 `s` 的等变测试，则候选数至多 `m^{2s}`，测试展开成本必须显式乘入。该接口的正确性是直接的陪集划分。缺口是如何在所有关系上构造 `CertifiedRelationFilter`，并保证它要么给出不交的势能下降，要么产生严格小的完整商。把 `CertifiedRelationFilter` 实现为“求原关系同构”会循环回问题本身。

### 6.1 直接等变压缩的群论限制

若编码真的把 `m` 个原子等变地送到 `r` 个坐标，并且每个 `\pi\in S_m` 都通过只依赖于 `\pi` 的坐标置换 `\sigma_\pi\in S_r` 作用，同时要求完整陪集可回传，则得到群同态

\[
 S_m\longrightarrow S_r.
\]

当 `m\ge5` 时，`S_m` 的正规子群只有 `1,A_m,S_m`。完整回传要求同态忠实，否则至少把 `A_m` 的不同原子置换折叠。忠实性再给出

\[
 m!=|S_m|\le r!,
\qquad r\ge m.
\]

因此“保留全部陪集的自然坐标压缩”不能直接把原子域降到更小。非忠实编码可以用于只判定的摘要，但需要另一个恢复偶置换和完整关系的定理，当前没有该定理。

---

## 7. 可接受的条件性递推与确切缺口

设某个关系状态的原子规模参数为 `x=\log(m+2)`。若一个新定理保证每层满足以下二者之一，则高支持分支可以接入目标递推。

1. 找到 `s=O(x/\log x)` 的 `K_U` 不变支持，并执行上述完整商提升。
2. 找到不交的双陪集分支族，分支数为
   \[
   \exp(O(x^2/\log^2x)),
   \]
   且每个成功分支令 `x` 下降 `\Omega(x/\log x)`。

在第二种条件下，已有势能求和给出

\[
 T(x)\le
 \exp(O(x^2/\log^2x))
 T(x-\Omega(x/\log x))
 =\exp(O(x^2/\log x)).
\]

当前无法证明条件 1 对所有关系成立。第 4 节给出的秩一正则图提升更强地说明，任意只依赖全补集对称性的支持引理必然失败。第 5 节说明关联代数迹词无法替代条件 1。剩下的真实缺口是一个能识别关系相关的非阿贝尔稳定子、返回完整双陪集并在失败时输出严格商的 `RelationResolvingDichotomy`。

## 最终判断

本报告新增的是一个可实现、可验证、可完整提升的 `K_U` 商分支，以及三个严格负结果。

- 任意二元关系不能通过一般的低维普通图对象获得固定幂次的等变压缩，信息量至少为 `\Theta(m^4)` 位。
- 对称秩一关系已经编码一般 GI，并可强迫所有小支持 `K_U` 商消失。
- Johnson 关联代数加任意长度非交换迹词在正则秩一提升上完全不完备。

所以当前报告支持 `InvariantSupportCoset` 作为 `AdaptiveOrbitCoset` 的一个真实分支，同时把“高支持压缩即可解决自然 `Sym(m)` 关系”明确标记为未闭合命题。没有在此处声称一般 GI 或 `\exp(o((\log n)^2))` 算法已经得到。
