# 完整算法的 \(n^{\Omega(\log\log n)}\) 下界审计

## 当前结论（2026-12-07）

**对当前 SolvePointLine 的有序伪代码，已经给出 \(n^{\Omega(\log\log n)}\) 的最坏情况时间下界证明。** 证明不依赖 Bliss 的搜索树：构造一族保持 Lagrangian 子空间仿射块结构的输入，使两个辛换位终端先后安全回退，而 CosetBlockSignatureTransport 必须访问超过预算的递归节点。由于该签名分支在 Bliss 之前执行，其已花费的时间构成完整算法总时间的一部分。

完整证明见 [complete-loglog-lower-bound.md](complete-loglog-lower-bound.md)。

## 1. 下界的范围

该定理针对仓库当前 pointline-subspace-signature 分支中 SolvePointLine 的具体执行顺序：

1. PartialSymplecticComponentTransport
2. FullSymplecticTransvectionTransport
3. CosetBlockSignatureTransport
4. SparseConstraintBasisTransport
5. SparseRelationSmallIndexTransport
6. FaithfulPointLineTransport（Bliss）
7. 旧 CellChain / 列枚举回退

构造证明前两项不能提前返回，且第三项必然消耗至少 \(B_k+1\) 个递归调用，其中
\[
B_k=N^{a_0+2},\quad
N=2^k-1,\quad
a_0=\lceil\log_2(4k+1)\rceil.
\]
因此
\[
T_{\rm full}(n_k)\ge \Omega(B_k)
=n_k^{\Omega(\log\log n_k)}.
\]

后续的 Bliss 即使很快，也不能抵消已经发生的签名搜索成本。这一点修正了旧版审计的逻辑缺口。

## 2. 为什么不是 GI 问题本身的下界

这是一项对**当前算法实现/伪代码**的下界，不是对所有可能图同构算法的下界。它不推出 PointLine GI 不存在多项式算法，也不推出 Bliss 后端本身在该输入族上困难。

若优化版本改变了控制流，例如在签名搜索前先运行忠实关系图 GI，或用群生成元/稳定子链压缩签名分支，那么该下界不自动适用于修改后的算法，必须重新分析。

## 3. 旧结论与新结论

| Claim | Status |
|---|---|
| 子空间—陪集签名子程序的预算上界为 \(N^{O(\log\log N)}\) | 已证明 |
| 旧显式列枚举分支在特定族上有 \(n^{\Omega(\log n)}\) 访问下界 | 已证明，仅针对旧分支 |
| 当前完整有序 SolvePointLine 有 \(n^{\Omega(\log\log n)}\) 最坏情况时间下界 | **已证明，见新证明** |
| PointLine GI 问题本身不存在多项式算法 | 未证明 |
| Bliss 在忠实 PointLine 辅助图输入类上有匹配的渐近下界 | 未证明 |
| 修改后的群压缩/提前回退算法仍有同样下界 | 未证明，需重新分析 |

## 4. 优化任务

下一步不再是寻找当前版本的另一个 Bliss 困难实例，而是**证伪或规避这个算法下界**：

- 用 stabilizer chain / Schreier-Sims 或显式生成元作用压缩，避免逐个枚举 \(\operatorname{GL}(t,2)\) 个部分映射；
- 或把忠实关系图精确 GI 提前到签名搜索之前，避免先支付准多项式预算；
- 设计能识别并批量处理 \(GL(U)\) 作用的签名规范化方法；
- 对修改后的完整算法重新证明 transporter 和完整自同构群生成元的正确性，并给出新的最坏复杂度。

**关键回归族：** 证明中 \(\pi(u,\xi)=(u,\sigma(\xi))\) 的 Lagrangian-fiber-preserving 构造。任何优化都应在该族上不再访问 \(\Omega(B_k)\) 个签名递归节点。
