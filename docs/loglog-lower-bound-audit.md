# 完整算法的 \(n^{\Omega(\log\log n)}\) 下界审计

本文件把“当前完整算法是否有 $n^{\Omega(\log\log n)}$ 最坏时间下界”与旧分支下界、子程序预算及一般 GI 下界严格区分。结论是：**目前既没有证明，也没有证伪该下界。** 目前可以证明的只有某些被完整算法绕过的旧分支下界，以及新子程序的预算上界。

## 1. 先固定所讨论的算法

当前 PointLine 伪代码的相关控制流为：

~~~text
SolvePointLine(P,Q,...):
    recover PointLine coordinates and full unary/binary tables
    build prescribed cases and pending paired bases
    try PartialSymplecticComponentTransport
    try FullSymplecticTransvectionTransport
    try CosetBlockSignatureTransport with budget N^(a0+2)
    try SparseConstraintBasisTransport
    try SparseRelationSmallIndexTransport
    try FaithfulPointLineTransport
        construct the faithful auxiliary graph
        call colored_graph_transport (Bliss)
        return exact transporter and source automorphism generators
    if the faithful path is NOT_APPLICABLE:
        try CellChain if its certified bound applies
        otherwise enumerate quotient columns and solve shear equations
~~~

Here $N=2^k-1$ and the physical PointLine graph has $n=\Theta(N^2)=\Theta(4^k)$ vertices. This control flow, including the exact fallback behavior and all input preconditions, is the algorithm whose worst case must be analyzed. A lower bound for a branch that is not reached on a family is not a lower bound for this algorithm.

## 2. What the current proofs actually establish

### 2.1 The subspace-coset signature path

Let
\[
a_0=\lceil\log_2(4k+1)\rceil,\qquad B=N^{a_0+2}.
\]
Each search node constructs and compares all block signatures in at most $O(N^3\log N)$ time. The global node counter aborts immediately after $B$ nodes and discards every partial result. Hence
\[
T_{\rm sig}(N)=O(N^{a_0+5}\log N)
=N^{O(\log\log N)}.
\]
Since $\log n=\Theta(k)$ and $\log\log n=\Theta(\log k)$, this is
\[
n^{O(\log\log n)}.
\]
This is an **upper bound on this capped subroutine**, not a lower bound on the full algorithm. When the budget is exceeded, control proceeds to later branches.

### 2.2 The old explicit-column branch

For the Lagrangian-conjugate family, the old column loop can be forced to visit
\[
|GL(k,2)|=2^{k^2+O(1)}
=n^{\Theta(\log n)}
\]
ordered bases. But the current driver invokes the faithful GI fallback before this loop. Thus this argument only lower-bounds the legacy branch when it is selected; it does not lower-bound the full current algorithm.

### 2.3 The current Bliss fallback

The faithful graph has $O(n)$ vertices and edges. Bliss is an exact individualization-refinement implementation and has an exponential worst-case search tree on general colored graphs. The known IR hard-family theorem is for a broad graph class. It does not automatically imply a lower bound on this restricted family of faithful PointLine encodings.

A measured $k=8$ run, or any finite collection of successful runs, cannot establish or refute an asymptotic worst-case lower bound.

## 3. Why the desired lower bound does not follow from the signature budget

The signature search is deliberately capped at $B$. An adversarial input can force it to consume $B$ nodes, but that only proves
\[
T_{\rm sig}(n)=\Omega(B)
\]
for that invocation if such an input family is constructed. It does not prove
\[
T_{\rm full}(n)=\Omega(B),
\]
because later fallback branches may solve the same input cheaply. Even if the signature branch reaches its cap, the faithful GI fallback may return quickly.

To obtain a full-algorithm lower bound from this branch, one must prove both:

1. a family $P_k$ forces the signature search to reach $B_k$ nodes (or another super-polynomial cost); and
2. every later branch on $P_k$ also incurs at least the desired cost, or the exact algorithm specification places no faster fallback before the answer.

Condition 2 is currently missing.

## 4. A valid route to a lower-bound proof

The strongest plausible target is a hard family for the *actual Bliss invocation*, not merely for the old basis search.

One needs an explicit sequence of PointLine instances $P_k$ satisfying:

- valid physical PointLine reconstruction and all driver preconditions;
- all earlier polynomial terminals either reject safely or return NOT_APPLICABLE;
- the faithful auxiliary graphs $F(P_k)$ belong to a proven hard family for the exact Bliss splitting/refinement implementation used by the repository;
- the encoding preserves the hard parameter with $|V(F(P_k))|=\Theta(n_k)$;
- the Bliss search-tree lower bound is proved for the actual deterministic color ordering, splitting heuristic, and automorphism handling used by python-igraph.

Then, if the Bliss search tree has at least
\[
2^{\Omega((\log n_k)^2)}
\]
nodes, it follows that
\[
T(P_k)\ge
2^{\Omega((\log n_k)^2)}
=n_k^{\Omega(\log n_k)},
\]
which is stronger than the requested $n_k^{\Omega(\log\log n_k)}$.

A weaker construction with at least
\[
2^{\Omega(\log n_k\log\log n_k)}
\]
search nodes would prove exactly the requested scale. The hard-family theorem must match the backend, not just the general graph-isomorphism problem.

## 5. A valid route to refutation

To refute the lower-bound claim for this algorithm, it is not enough to observe that the signature path has a quasi-polynomial cap or that Bliss performs well on tested inputs. One would need a proven global upper bound
\[
T_{\rm full}(n)=n^{o(\log\log n)}
\]
for every valid input. A polynomial upper bound would suffice, but would require a polynomial GI algorithm for the restricted faithful PointLine auxiliary graphs or a different complete polynomial fallback.

No such upper bound is currently known in this repository.

## 6. Complexity improvements that do not overclaim

The current pseudocode has one clear optimization target: avoid constructing and sending the faithful graph to Bliss when a cheaper invariant or canonical substructure already determines the answer. However, any such shortcut must be a *complete* transporter for its accepted class; otherwise it must return NOT_APPLICABLE and preserve the exact fallback.

The following improvements are safe to pursue:

1. **Incremental faithful-graph construction.** Build node/edge color histograms and degree signatures first. Reject immediately on mismatch; materialize the full graph only if the cheap invariants agree.
2. **Component-free exact path.** If no complete true-transvection component is certified, skip component projection bookkeeping and encode only addresses, full binary records, and addition records. This is still an exact relational encoding.
3. **Generator lifting without group enumeration.** Consume Bliss generators directly, lift each address permutation, and verify the complete PointLine table. Never enumerate the full automorphism group.
4. **Deterministic backend cost accounting.** Record the number of individualization nodes, refinement rounds, maximum cell size, and generator count. This is evidence for experiments, not a proof of asymptotic lower bounds.
5. **Keep the cap explicit.** The signature budget must abort atomically: discard all partial maps and generators before entering the next exact branch.

## 7. 一个可证明的准多项式兜底（尚待接入主驱动）

PointLine 的任意同构都由一个 $GL(k,2)$ 线性映射给出。直接枚举其基像，并逐项检查完整 unary/binary 表，可以得到精确 transporter 和完整自群生成元。其费用为
\[
|GL(k,2)|\operatorname{poly}(N)
=2^{k^2+O(1)}\operatorname{poly}(N)
=n^{O(\log n)}.
\]
用流式 coset accumulator 可避免存储所有映射：第一个映射作代表，后续映射右乘代表逆得到源自同构；用精确群成员测试增量约化生成元。

因此，可以设计一个确定性上界受控的版本：先运行结构化快路径；对 Bliss 使用可计数的搜索预算；若预算耗尽则原子回滚并调用完整 $GL(k,2)$ 枚举。总时间至多为 Bliss 预算加 $n^{O(\log n)}$。但当前 python-igraph Bliss API 尚未暴露可证明的 IR 节点预算，且上述线性兜底尚未接入 driver，所以这只是已证明正确的后续设计，不应写成当前代码已实现的保证。

这项兜底也不能证伪 $n^{\Omega(\log\log n)}$：$n^{O(\log n)}$ 上界与 $n^{\Omega(\log\log n)}$ 下界完全兼容。

## 8. Current theorem ledger

| Claim | Status |
|---|---|
| The capped block-signature subroutine costs at most $N^{O(\log\log N)}$ | Proved by its explicit node budget |
| The old column-enumeration branch has an $n^{\Omega(\log n)}$ hard family | Proved for that branch |
| The complete current algorithm has an $n^{\Omega(\log\log n)}$ lower bound | Open |
| The complete current algorithm has a polynomial or $n^{o(\log\log n)}$ upper bound | Open |
| Bliss is exponential worst-case on general colored graphs | Known for the general IR model |
| The same hard family occurs among faithful PointLine auxiliary graphs | Not established |

**Conclusion.** The mathematically correct answer today is “neither proved nor refuted.” The next research step is to construct or rule out a hard family for the actual restricted Bliss input class, while tightening the pseudocode's exact fallback and cost accounting. No old branch lower bound should be presented as a theorem about the complete current algorithm.
