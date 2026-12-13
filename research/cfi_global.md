# CFI 全局奇偶核路线

## 结论

本报告给出一个完整的 CFI/二进制云识别和奇偶提升子算法。它对所有满足可验证二进制云证书的输入逐输入正确，且在给定商图同构结果后只需多项式位时间。它不能覆盖任意图，因此目前不能给出一般图的 `exp(o((log n)^2))` 算法。缺口是可形式化的：没有证明任意商图失败的输入都能转化为有限域核约束，也没有证明剩余的非阿贝尔 Johnson/交错作用能由同一个线性系统表示。

这条路线仍然有价值，因为它把 CFI 的全局奇偶障碍变成了明确的线性代数问题，并可作为任意未来递归的一个完整分支。

## 二进制云模型

设基图为 (B=(V_B,E_B))，每个基点的度为 (r\ge3)。对 (v\in V_B)，令 (E(v)) 为与 (v) 相 incident 的基边。输入图的一个云 (F_v) 被编码为

\[
F_v=\{x\in\mathbb F_2^{E(v)}:\sum_{e\ni v}x_e=p_v\},
\]

其中 (p_v\in\mathbb F_2) 是云奇偶。每条基边 (e=uv) 带一个扭转位 \(\lambda_e\)。云 (F_u,F_v) 之间的矩形满足

\[
x\sim y\quad\Longleftrightarrow\quad x_e+y_e=\lambda_e.
\]

因此每个云有 (2^{r-1}) 个点。实际输入不携带上述坐标，坐标必须由图关系恢复并逐项核验。

## 证书识别

下面的子过程只在所有 `require` 都通过时返回证书，否则返回 `FAIL`。它使用点对共同邻居数建立辅助图，取高共同邻居阈值的连通分量作为候选云。随后核验云大小、基图连通性、正则性、围长、每个跨云矩形的一半邻接结构、每个云的完整坐标字以及坐标字的统一奇偶。所有计数使用原始邻接表。

```text
DetectBinaryClouds(G):
    d <- maximum degree of G
    for r <- 3,4,... while r*2^(r-2) <= d + 2:
        H <- graph on V(G)
        for every unordered pair a,b:
            if common_neighbors_G(a,b) > 2^(r-3): add {a,b} to H
        C <- connected components of H
        if every C has size 2^(r-1), C is independent,
           and the quotient B on C is connected r-regular with girth at least 5:
            for each quotient edge e={C,D}:
                choose the smaller-numbered C and its first point a
                N0 <- neighbors of a in D
                require |N0| = |D|/2
                label points of C by the side of the e-rectangle they see
                require both labels occur 2^(r-2) times in C
                verify every edge of the rectangle iff the two labels agree
            for each C:
                order incident quotient edges deterministically
                word[x] <- its binary label on every incident edge
                require words are distinct and all have one parity p[C]
            return [B, clouds=C, words, parities p, twists lambda]
    return FAIL
```

## 线性提升子过程

给两份通过识别的证书 (C,D)，以及基图映射 (phi:B_C\to B_D)，为每个基点 (v) 和每条 (e\ni v) 引入未知位 (z_{v,e})。它表示在云坐标中的局部翻转

\[
x'_{\phi(e)}=x_e+z_{v,e}.
\]

对每条基边 (e=uv)，跨云邻接给出方程

\[
z_{u,e}+z_{v,e}=\lambda_C(e)+\lambda_D(\phi(e)).
\tag{E}
\]

对每个基点 (v)，云奇偶给出方程

\[
\sum_{e\ni v}z_{v,e}=p_C(v)+p_D(\phi(v)).
\tag{P}
\]

所有方程都在 \(\mathbb F_2\) 上。令 (M z=b) 为这些方程的矩阵。

```text
SolveBinaryLift(C,D,phi):
    build M,b from equations (E) and (P)
    [consistent,z0,K] <- GaussianKernel(M,b)
    if not consistent: return []
    r <- map every source point x in cloud v to
         the target point in cloud phi(v) with coordinates x+z0[v,*]
    S <- empty generator list
    for each generator h of the source base automorphism group:
        solve the same system for phi=h and add its lifted map
    for each basis vector q of K:
        add the map that toggles every incidence variable by q
    return [r, ReduceGenerators(S)]
```

`GaussianKernel` 返回一份特解和齐次核基。每个基向量都直接给出物理点置换，因为云字和坐标查找表已经在证书中保存。实际实现不需要枚举 (2^{\dim K}) 个解。

## 正确性

### 引理 1：证书在同构下等变

若输入满足 `DetectBinaryClouds` 的所有检查，则任意输入同构保持共同邻居数、辅助图连通分量、跨云矩形半邻接关系和云内坐标字。因此它把云集合双射到另一份证书的云集合，并在商图上诱导一个基图同构。

证明直接使用这些量都是原图关系的同构不变量。阈值分量、大小和每个矩形的完整核验排除了把两个真实云错误合并或拆开的情况。∎

### 引理 2：线性方程是提升的充要条件

固定一个基图同构 \(\phi\)。存在保持跨云邻接和云奇偶的物理提升，当且仅当 \(Mz=b\) 可解。

必要性方面，任意提升在每个云坐标上必是由基边坐标重标号后再加一个翻转位，记为 \(z_{v,e}\)。跨云相邻条件给出 (E)，目标云的奇偶给出 (P)。

充分性方面，给定方程解 \(z\)，对每个云点逐坐标定义 \(x'_{\phi(e)}=x_e+z_{v,e}\)。坐标字的奇偶由 (P) 保持，跨云相邻由 (E) 保持。每个云内坐标字是一一对应的，因此这些局部映射拼成全图同构。∎

### 引理 3：核生成元完整

`SolveBinaryLift` 返回的核生成元和基图生成元生成固定输入源图的完整提升群。

齐次系统 \(Mz=0\) 的所有解是核基向量的线性组合。每个组合对应核中的一个物理置换，因此核基生成完整核。基图的每个源自同构生成元通过同样的线性系统求得一个提升。任意两份提升之商属于齐次核，所以代表、核和基图提升生成完整源群。∎

### 定理：二进制云子算法正确

若一侧识别成功而另一侧失败，返回空结果是安全的。若两侧都成功，先比较基图。基图不同构时返回空结果。基图同构的每个分支由引理 2 精确提升，所有分支合并后得到全部物理同构陪集。由引理 3 返回完整源自同构群。

## 复杂度

设输入顶点数为 (n)，边数为 (m)。共同邻居计数的直接实现为 (O(n^3)) 位操作，排序和组件计算为多项式。线性系统有 (O(r|V_B|)) 个变量和方程，确定性高斯消元为 (O((r|V_B|)^3)) 个有限域运算，系数位长为常数。回填每个物理点只扫描其 (r) 个坐标，仍为多项式。

若基图同构子过程的成本为 (T(|V_B|))，二进制云分支成本为

\[
\operatorname{poly}(n)+T(|V_B|).
\]

对标准云 \(|V_B|=n/2^{r-1}\le n/4\)，若所有递归节点都通过该识别，整棵递归树的总成本为多项式。

## 为什么没有得到一般图的次二次对数指数

以下推广都失败于可定位的地方。

1. **把所有 2-WL 颜色胞都当作云。** 强正则图可能让所有点对具有相同交数，不能得到大小 (2^{r-1}) 的云。CFI 之外的 Johnson 和交错作用也没有二进制坐标字。
2. **把任意关系矩形线性化。** 一般稳定子商含有非阿贝尔的 `Alt(k)` 或 Johnson 作用。其候选并非 \(\mathbb F_2\) 扭转，线性方程只描述阿贝尔核，遗漏排列部分。
3. **识别失败后继续用相同递推。** `DetectBinaryClouds` 失败的输入仍可能是完全图、强正则图、Johnson 图或一般非传递正则图。把它们送回现有 `F(N)` 只恢复 \(\exp(O(\log^2 N))\)，没有 (o(\log^2 N)) 的改进。
4. **假设每次失败都能产生别的商缩减。** 没有证明。Frucht 图的 1-WL 单胞和 CFI 的局部相同性表明，失败不提供可数的全局分支预算。

因此可证明的条件性结论是：如果能证明每个非二进制云输入都存在一个多项式大小的全局商证书，并且其递归子图阶至少按 (N^{1-o(1)}) 的固定比例下降，则把本子过程接入主递归会给出次二次对数指数。但这个覆盖定理正是未解决的核心命题，不能写入最终算法的正确性证明。

## 未来可验证的混合伪代码

```text
GlobalParityGI(X,Y):
    if colors/refinement rejects: return []
    if both DetectBinaryClouds succeed:
        compare their base graphs recursively
        solve every base-map branch by SolveBinaryLift
        return exact union of lifted cosets
    if one succeeds: return []
    return UnresolvedGeneralGI(X,Y)
```

`UnresolvedGeneralGI` 不能被替换成一个已知的 `exp(o((log n)^2))` 子程序。因此该混合程序是正确的条件性框架和完整的 CFI 分支，不是一般图同构的最终算法。
