# 第五阶段：重构牌组与局部到全局路线

## 目标

本路线尝试利用顶点删除牌组、边删除牌组以及小诱导子图的重叠关系，把一般图同构降为

\[
\exp\!\left(o((\log n)^2)\right)
\]

个较小的精确子问题。所有程序都要求返回完整同构陪集，不能只返回一个代表。

## 1. `k`-诱导牌组证书

令 `k` 是待选的局部规模。对每个 `k`-子集 `S`，计算诱导图 `G[S]` 的规范代码，并统计代码出现次数。

```text
KDeckCertificate(G, k):
    B <- empty map from small-graph codes to multiplicities
    for S in all k-subsets of V(G):
        Q <- InducedSubgraph(G, S)
        code <- BruteForceCanonicalCode(Q)
        B[code] <- B[code] + 1
    return SortedMultiplicityTable(B)

KDeckDecision(G, H, k):
    if |V(G)| != |V(H)|:
        return NO
    return KDeckCertificate(G,k) = KDeckCertificate(H,k)
```

取

\[
k=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil
\]

时，牌数为 `n^k`，小图规范代码可用 `k!` 枚举计算，故时间是

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right).
\]

算法是声音的拒绝证书。同构会把 `k`-子集双射到 `k`-子集，并保持每张牌的无标号同构类型。

## 2. 完备性失败

`KDeckCertificate` 不是一般图的完备不变量。一个非同构 CFI 对可以选得足够大，使两图在 `C^k` 中等价。对于任意至多 `k` 个顶点的固定图 `F`，存在一个至多 `k` 个变量的计数逻辑句子精确计算 `F` 的诱导拷贝数。于是该 CFI 对拥有相同的所有小诱导图计数，因而拥有相同的 `k`-牌组，而图仍然不同构。

这排除了把 `k=o(n)` 的小牌组直接当作完备规范形。特别是目标预算要求 `k=o(\log n)`，它处在已知有限变量障碍的范围内。

## 3. 重叠牌组和 Johnson 复原

可以在所有 `k`-子集之间加入相交大小标签，构造一个有 `\binom nk` 个位置的彩色 Johnson 结构。

```text
JohnsonDeck(G, k):
    for every k-subset S of V(G):
        create position p_S
        color p_S by CanonicalCode(G[S])
    for every S,T:
        color (p_S,p_T) by |S intersect T|
    return the colored Johnson structure
```

若一个结构同构已知，且 `1 <= k < n/2`，Johnson 结构的自同构定理可把该同构提升为底层顶点置换。问题在于寻找这个带颜色结构的同构。任意颜色函数 `c:binom([n],k)->Gamma` 都是一个 `k`-均匀彩色超图，寻找其 `S_n`-轨道等价仍是一般超图同构问题。`k=2` 时它已经包含普通图同构。

```text
JohnsonDeckCoset(G, H, k):
    X <- JohnsonDeck(G,k)
    Y <- JohnsonDeck(H,k)
    C <- ExactColoredJohnsonCoset(X,Y)
    if C = EMPTY:
        return EMPTY
    return LiftJohnsonCoset(C)
```

`ExactColoredJohnsonCoset` 是原始未解决问题的重命名。直接把结构展开成普通图会产生 `n^k` 个顶点，调用一般 GI 例程后复杂度按展开规模计算，远大于目标。利用已知 Johnson 自同构群则得到一个任意彩色 `k`-子集关系的轨道问题，它不能自动变成多项式算法。

## 4. 边删除牌组

对每条边删除一个或多个边，得到边牌组。其声音性同样直接。

```text
EdgeDeckCertificate(G, r):
    B <- empty map
    for R in all r-subsets of E(G):
        code <- BruteForceCanonicalCode(G with edges R deleted)
        B[code] <- B[code] + 1
    return SortedMultiplicityTable(B)
```

边牌组的完备性没有可用的一般定理。对 `r=o(\log n)`，每张牌只改变很少的局部关系，CFI 的全局奇偶约束可以保持到所有有界支持牌组统计中。对大 `r`，牌组数至少为 `\binom{|E|}{r}`，超出目标预算。

## 5. 顶点删除重构与公开猜想依赖

顶点删除牌组为

\[
\mathcal D(G)=\{G-v:v\in V(G)\}.
\]

若已知所有牌的完整无标号类型并且 `G` 的阶数至少为三，要求由牌组唯一恢复图就是图重构猜想的核心内容。该猜想在一般情形仍未解决。把它直接用作 `KDeckDecision` 的完备性证明会把未证明猜想当作算法定理。

```text
VertexDeckDecision(G, H):
    DG <- multiset of canonical codes of all G-v
    DH <- multiset of canonical codes of all H-w
    return DG = DH
```

这个程序只给必要条件。若某个未来定理证明牌组完备，还需要给出牌之间的顶点对应、核和完整自同构群的提升。单纯比较多重集不能返回原图的完整陪集。

## 6. 复杂度与映射一致性

局部牌组方法有两种互补失败模式。

1. 取 `k=o(\log n)` 时可以支付目标预算，但 CFI 对让有界支持牌组相同而全局图不同。
2. 取 `k=Theta(\log n)` 或更大以逃避该局部障碍时，牌数达到 `\exp(Theta((\log n)^2))` 或更高，失去严格次平方对数界。

即便牌组统计完备，局部牌之间的同构映射也必须在重叠上同步。将每张牌的候选映射视作变量会产生一个全局 CSP。其约束图可以编码任意图的同步匹配问题。若直接枚举所有牌映射，代价至少为当前一般 GI 的候选数量。若只保留局部颜色，又会回到 CFI 的局部等价。

## 7. 可以保留的条件性定理

若存在一个算法 `DeckStitch`，它对 `k=o(\log n)` 的全部牌组在

\[
\exp\!\left(o((\log n)^2)\right)
\]

位时间内返回完整一致的顶点陪集，并且其输出的每个子问题规模严格缩小，则 `KDeckCertificate` 与 `DeckStitch` 的递归闭包给出同样复杂度的 GI 算法。`DeckStitch` 同时必须区分 CFI 全局奇偶类，因而它包含前面报告中的完整残余批处理器。

这个条件性接口没有被牌组统计本身实现。它只是把“局部牌如何同步成全局置换”精确化。

## 结论

重构牌组提供了目标预算下的声音局部证书和完整的失败分析。小牌组被有限变量 CFI 对击穿，大牌组触及平方对数或指数成本，顶点删除牌组还连接到未解决的图重构猜想。当前路线没有得到一般图的逐输入 `exp(o((\log n)^2))` 算法。
