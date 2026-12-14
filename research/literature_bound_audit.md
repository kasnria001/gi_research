# 一般图同构的严格次二次对数界文献审计

**审计日期**：2026-12-14

**问题**：是否已经有适用于所有有限简单图的确定性最坏情形
\(\exp(o((\log n)^2))\) 算法，而且可以直接复现到当前仓库。

## 结论

没有找到这样的公开结果。当前可核验的一般图最强直接结果是

\[
 \exp\!\bigl(O((\log n)^2)\bigr)=n^{O(\log n)},
\]

来自 Hajiaghayi–JafariRaviz 的继承分解预印本。它严格改进了修正后的
Luks–Babai 分析中的显式三次对数指数，但没有给出严格的
\(o((\log n)^2)\) 指数。其有界度数版本是
\(\exp(O(\log n\log d))\)。在一般图上取 \(d=n-1\) 后正好回到
\(\exp(O((\log n)^2))\)。因此它不能填补仓库当前的严格次二次对数目标。

## 核验方法

我在 2026-12-14 使用 arXiv API 对 `all:"graph isomorphism"` 及相关
`graph isomorphism problem`、`graph canonization` 查询按提交日期倒序检查，
然后下载并阅读下列原始全文或作者官方页面。结论不依赖搜索摘要。

* Hajiaghayi–JafariRaviz，arXiv:2611.01399v2，2026-11-10。
* Helfgott–Bajpai–Dona，arXiv:1710.04574v1，2017-10-12。
* Babai，arXiv:1512.03547v2，以及作者的 2017-01-09/14 修正页面。
* Luks，JCSS 25 (1982)，DOI 10.1016/0022-0000(82)90009-5。
* Grohe–Neuen–Schweitzer，arXiv:1802.04659，SIAM J. Comput. 2023。

最新的直接一般图条目仍是 2611.01399。2026-12-11 的
arXiv:2612.18900 研究流式空间和随机算法，未给出确定性时间算法。

## 2026 继承分解结果的准确边界

论文的题名是 *Deterministic \(n^{O(\log n)}\) Graph Isomorphism Algorithm
via Inherited Decompositions*，作者 MohammadTaghi Hajiaghayi 和 Mahdi
JafariRaviz，arXiv:2611.01399v2。

论文第 2 页的 Theorem 1.1 对最大度数为 \(d\) 的两图给出

\[
 T(n,d)=\exp(O(\log(n+2)\log(d+2))),
\]

并返回一个同构以及源图完整自同构群的生成元。Corollary 1.2 取
\(d=n-1\)，得到一般图的
\(\exp(O((\log(n+2))^2))\)。Theorem 1.3 对生成元给定的
\(\widehat\Gamma_d\) 群上的字符串同构给出同一度数依赖。

一般字符串层的 Proposition 7.2 明确写出阶段递推

\[
 F(N)\leq \exp(C(\log(N+2))^2)\bigl(1+F(\lceil N^\gamma\rceil)\bigr),
 \qquad 0<\gamma<1.
\tag{HJR-18}
\]

论文随后用任意固定 \(\widehat\gamma\in(\gamma,1)\) 求和，得到

\[
 C(\log(N+2))^2\sum_{j\geq0}\widehat\gamma^{2j}
 =\frac{C}{1-\widehat\gamma^2}(\log(N+2))^2.
\]

这证明了二次对数的大 \(O\) 界。它没有一个随 \(N\) 趋于零的二次项系数，也没有给出
\(\exp(o((\log N)^2))\)。这个递推式作为上界不能被重新记号化为严格小于二次的指数。

度数递归把内层一般过程只放在至多 \(d^2\) 个位置上，并用
\(\log n\log d\) 的势函数。这个事实只在输入有可验证的
\(\log d=o(\log n)\) 承诺时产生严格次二次对数界。一般图允许
\(d=n-1\)，所以该承诺不成立。

### 论文级伪代码

下面是论文第 6、8、9 节以及当前仓库 `docs/inherited-decomposition.md` 的可执行接口摘要。
它复现已知的 \(\exp(O(\log^2 n))\) 基线，不是严格次二次对数算法。

```text
HJR-GI(X, Y):
    if |V(X)| != |V(Y)|: return EMPTY
    D <- max(2, Delta(X), Delta(Y))
    match <- empty component map
    for each source component C and each unmatched target component C':
        try Rooted(C, u, C', v) for roots u in C and v in C'
        keep the complete rooted coset, its representative, and generators
        if no rooted coset survives: return EMPTY
        record one component map and mark C'
    combine component maps and component swaps
    return one isomorphism and the lifted source generators

Rooted(C, u, C', v):
    B, B' <- {u}, {v}
    H <- generators fixing the current rooted ball
    repeat by distance layers:
        create bounded-degree slots for edges leaving B and B'
        color ordered slot pairs by endpoint equality, liveness, and adjacency
        Q <- DegreeString(pair-domain, H, colors_source, colors_target, D)
        if Q = EMPTY: return EMPTY
        project the complete slot coset and its kernel generators to endpoints
        enlarge B and B', and update the rooted representative and H
    return the complete rooted coset

StringIso(state):
    if active_size <= N0: solve by finite enumeration
    if the active action has multiple orbits: run OrbitChain
    expose a primitive quotient of the current whole group
    if the quotient passes the small-order test:
        enumerate every quotient coset and recurse on its exact kernel preimage
    else if several Johnson coordinates are exposed:
        enumerate the actual preimage cosets and recurse on each restriction
    else:
        run the inherited local-certificate and rectangle/row terminal
        recurse on the inherited state, retaining caps and all lifts
    merge only disjoint complete cosets after the original colors are rechecked
```

The pseudocode requires the paper's permutation-group routines, exact coset lifting,
and the classification-dependent primitive-group facts. It is therefore a faithful
interface description rather than a short replacement for those routines. The source
repository [GraphIsomorphismLog2](https://github.com/mahdi-jfri/GraphIsomorphismLog2)
contains the authors' Lean formalization of Theorem 1.1 and Corollary 1.2. Its README
says that the comparator check has not yet been run and that replaying the CFSG kernel
check is substantial. Even if independently checked, that formalization proves the same
quadratic-logarithmic bound and does not imply a little-o bound.

## Babai、Helfgott 和 Luks 的后续链条

### Luks

Luks 的 *Isomorphism of graphs of bounded valence can be tested in polynomial time*,
JCSS 25 (1982), 42–65，DOI
<https://doi.org/10.1016/0022-0000(82)90009-5>，对固定最大度数给出多项式算法。
其颜色自同构问题要求组成因子受固定对称群控制。令度数随输入增长时，
该参数不再是常数，不能直接推出一般图多项式算法。

### Babai 的修正

Babai 的 *Graph Isomorphism in Quasipolynomial Time*，STOC 2016，DOI
<https://doi.org/10.1145/2897518.2897542>，以及 arXiv:1512.03547v2，
给出确定性准多项式的 GI、字符串同构和陪集交算法。2017 年 1 月发现
Split-or-Johnson 的时间分析问题后，作者在
<https://people.cs.uchicago.edu/~laci/update.html> 和
<https://people.cs.uchicago.edu/~laci/17groups/upcc-fix.pdf> 发布替换递归并恢复准多项式声明。
这条修正链条没有公开 \(\exp(o((\log n)^2))\) 界。

### Helfgott–Bajpai–Dona

*Graph isomorphisms in quasi-polynomial time*，arXiv:1710.04574v1，
<https://arxiv.org/abs/1710.04574>，给出修正算法的详细证明。其 Appendix A.2
定义带层级参数的递推并在最后得到

\[
 F(n,r)\leq \exp(O((\log n)^3)).
\]

这仍是三次对数显式界。HJR v2 在引言中也把这个值作为修正 Luks–Babai
分析的定量基准，并说明自己的继承分解只将其改进到二次对数。

### 有界度后续

Grohe、Neuen、Schweitzer 的 *A Faster Isomorphism Test for Graphs of Small
Degree*，arXiv:1802.04659，SIAM J. Comput. 2023，给出
\(n^{O((\log d)^c)}\) 的有界度算法。它只在固定或受限 \(d\) 时产生多项式时间，
不能作为任意图的严格次二次对数结果。HJR 的 \(n^{O(\log d)}\) 是该参数方向的
更强公开界，但一般化仍为二次对数。

## 2026 年其它容易误读的条目

| 来源 | 实际范围 | 为什么不能填补本目标 |
| --- | --- | --- |
| arXiv:2612.18900，流式 GI | 随机单遍算法和确定性空间下界 | 研究空间而非一般确定性时间 |
| arXiv:2608.14486，VC 维受限 tournament | \(n^{O(d\log d)}\)，有界 VC 维 | 输入有结构承诺，且是 tournament 子类 |
| arXiv:2611.18391，根外平面图 | 根外平面图的线性或近线性规范标号 | 只覆盖外平面图 |
| arXiv:2604.13953，群同构与码等价 | 若干特殊群族的并行算法 | 不是一般图同构算法 |
| arXiv:2606.26244，GCT 与 GI | 支持度、WL 和 cycle-index 障碍的刻画 | 没有给出完整轨道分离或算法 |
| arXiv:2601.03787，曲率候选对应 | 实验型谱几何方法 | 摘要明确承认不保证所有同构输入成功 |
| arXiv:2601.17583，离散移动框架 | 规范标号的理论形式化 | 摘要明确说明不提出新的计算算法 |

这些来源都没有公开任意有限简单图的确定性
\(\exp(o((\log n)^2))\) 算法。

## 对当前仓库目标的判定

当前仓库的 `GeneralString` 入口和 `docs/complexity.md` 已经与 HJR v2 的
一般过程一致，给出的复杂度是

\[
 (L+2)^{O(1)}\exp(O(\log^2(n+2))).
\]

`DegreeString` 的度数参数版本给出
\(\exp(O(\log(n+2)\log(d+2)))\)，但把 `d` 替换成 `n` 只得到原来的二次对数界。
仓库的 `RelationResolvingDichotomy`、大交错因子和 Johnson 残余仍然是未闭合的
严格次二次对数缺口。测试通过、Lean 文件存在或把递归名称改成 `DegreeString` 都不能
改变这个结论。

**可提交的最强边界报告**：一般图目前有可核验的确定性
\(\exp(O((\log n)^2))\) 基线，固定最大度数及其它受限图类有多项式算法，
但没有可直接复现的确定性 \(\exp(o((\log n)^2))\) 一般图结果。删除仓库中的
`UNRESOLVED` 需要一个新的完整关系解析或等价的总分支预算定理。

## 主要来源

1. Hajiaghayi, M. T. and JafariRaviz, M., *Deterministic \(n^{O(\log n)}\)
   Graph Isomorphism Algorithm via Inherited Decompositions*, arXiv:2611.01399v2,
   <https://arxiv.org/abs/2611.01399>.
2. Helfgott, H. A., Bajpai, J. and Dona, D., *Graph isomorphisms in
   quasi-polynomial time*, arXiv:1710.04574v1,
   <https://arxiv.org/abs/1710.04574>.
3. Babai, L., *Graph Isomorphism in Quasipolynomial Time*, arXiv:1512.03547v2,
   <https://arxiv.org/abs/1512.03547>, plus the January 2017 correction page above.
4. Luks, E. M., *Isomorphism of graphs of bounded valence can be tested in
   polynomial time*, JCSS 25 (1982), 42–65,
   <https://doi.org/10.1016/0022-0000(82)90009-5>.
5. Grohe, M., Neuen, D. and Schweitzer, P., *A Faster Isomorphism Test for
   Graphs of Small Degree*, arXiv:1802.04659,
   <https://arxiv.org/abs/1802.04659>.

