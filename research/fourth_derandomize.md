# 第四阶段：等变去随机化与随机权重审查

## 目标

本路线尝试用确定性、置换等变的权重族替换随机个别化和随机多项式身份测试。设
\[
k=\left\lceil\frac{\log(n+2)}{\log\log(n+3)}\right\rceil .
\]
希望候选族大小为
\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{\log\log n}\right)\right).
\]

本报告只保留有证明的声音性，并明确完备性缺口。

## 1. 权重证书

对图 G 的邻接矩阵 \(A_G\) 和权重向量 \(w\)，定义
\[
M_G(w,z)=zI-A_G-\operatorname{diag}(w).
\]
若 \(\pi:G\to H\) 是同构，且 \(w_H=\pi w_G\)，则
\[
M_H(w_H,z)=P_\pi M_G(w_G,z)P_\pi^{-1}.
\]
因此特征多项式、迹序列和由它们构造的证书保持不变。

一个稀疏权重族的候选程序如下。

    SparseWeightFamily(n,k,q):
        W <- empty list
        for r in 0,...,k:
            for I in all r-subsets of {1,...,n}:
                for a in all maps I -> {1,...,q-1}:
                    w <- zero vector
                    set w[i] <- a[i] for i in I
                    append w to W
        return W

    WeightedSketch(G,W):
        C <- empty multiset
        for w in W:
            append CharacteristicPolynomial(A_G + Diag(w)) to C
            append TraceSequence(A_G + Diag(w),1,...,n) to C
        return SortedMultiset(C)

    CandidateGI(G,H):
        if |V(G)| != |V(H)|: return False
        W <- SparseWeightFamily(n,k,n^c+1)
        return WeightedSketch(G,W) = WeightedSketch(H,W)

这个程序只有在 W 对所有顶点置换闭合，或者证书同步计算完整置换轨道时才可能保持跨图声音性。固定的编号族会被未知同构搬到族外。

完整轨道版本可以写成

    EquivariantSketch(G,W,Gamma):
        C <- empty multiset
        for w in W:
            for u in OrbitUnderGroup(Gamma,w):
                append CharacteristicPolynomial(A_G + Diag(u)) to C
        return SortedMultiset(C)

    EquivariantGI(G,H):
        build common colors and certified groups Gamma_G,Gamma_H
        W <- SparseWeightFamily(n,k,n^c+1)
        compare EquivariantSketch on the two sides
        verify every surviving representative and return its full coset

## 2. 声音性

若 G 与 H 同构，且 W 与轨道操作在同构作用下等变，则两个完整轨道多重集相同。对每个 \(u\)，同构把 \(u\) 映到 \(\pi u\)，并且
\[
A_H+\operatorname{Diag}(\pi u)
=P_\pi(A_G+\operatorname{Diag}(u))P_\pi^{-1}.
\]
相似矩阵有相同特征多项式和迹序列。轨道多重集在 \(u\mapsto\pi u\) 下双射，故排序代码相同。这个证明只给出声音性，没有给出非同构图的分离性。

## 3. 数量预算

若 \(q=n^c+1\)，则
\[
|W|=\sum_{r\le k}\binom nr(q-1)^r
\le (k+1)(nq)^k
=\exp\!\left(O\!\left(\frac{(\log n)^2}{\log\log n}\right)\right).
\]
每个权重和特征多项式的位长均为多项式级别。因此若每个轨道能在多项式时间内合并，数量预算满足目标。

该估计没有隐藏群成员测试、完整轨道展开和陪集提升。若 Gamma 为 \(S_n\)，一个具有 r 个异常坐标的权重有
\[
\binom nr(q-1)^r
\]
个轨道元素。未知完整自同构群本身也是图自同构问题的核心。

## 4. 确定性 PIT 缺口

设轨道差多项式的变量数为 n，总次数为 \(D=O(n)\)。次数不超过 D 的多项式空间维数为
\[
\binom{n+D}{n}=\exp(\Theta(n)).
\]
所以一般黑盒 PIT 不可能仅凭一个大小为 \(\exp(o(n))\) 的任意评价集，证明所有非零低次数多项式都被命中。这个计数不是 GI 的复杂度下界，因为 GI 多项式是特殊的。它说明必须证明一个专门针对轨道差多项式的 hitting-set 定理。

一个可用的完整定理至少应说明，任意非同构图对都有一个稀疏权重轨道，使上述特征或迹证书不同，并能在同样预算内返回完整自同构陪集。目前没有该定理。

## 5. CFI、强正则图与个别化

CFI 图对固定变量宽度和低支持张量不变量保持等价。每个稀疏权重只改变至多 k 个坐标。若证书的计算只依赖于这些坐标附近的有界宽度关系，则 CFI 对仍可能碰撞。

强正则图可以共享特征多项式、低阶迹以及低维邻接代数。有限个加权谱标签没有已知完备性定理。

稀疏权重也等价于至多 k 个顶点的个别化。若某个输入的自同构群有大小至多 k 的基，枚举所有基的数量为
\[
\sum_{r\le k}\binom nr
=\exp\!\left(O\!\left(\frac{(\log n)^2}{\log\log n}\right)\right),
\]
在固定基后的稳定子可多项式处理的附加条件下，这给出同样复杂度的条件性算法。一般图没有已知的小基保证。大基图可能有特殊结构，但把“高基则可压缩”证明为完整群作用定理正是未解决部分。

## 6. 结论

稀疏权重族提供了目标级别的分支数量和一个严格的声音性证明。它没有闭合一般图同构，仍缺少两个核心结果。

1. 针对轨道差多项式的显式确定性 hitting set。
2. 在不知道完整自同构群时计算置换等变的完整轨道证书、核和陪集提升。

因此本路线不能提交为逐输入的 \(\exp(o((\log n)^2))\) 算法。

## 7. 稀疏行列式的精确含义

多项式的多线性展开给出一个更具体的审计。令
\(B=zI-A_G\)，则

\\[
\det(B-\operatorname{diag}(w))
 =
 \sum_{S\subseteq V(G)}(-1)^{|S|}
 \left(\prod_{i\in S}w_i\right)
 \det(B[V(G)\setminus S]).
\\]

因此所有支持大小不超过 `k` 的权重评价，至多能插值出删除不超过 `k` 个顶点后的特征多项式集合。它比单次谱标签丰富，但仍是一个有限删除谱 deck。参数相同的非同构强正则图是该 deck 完备性的直接警告。要把这个族升级为一般图证书，仍需证明低阶删除谱 deck 对所有图分离，当前没有这样的定理。
