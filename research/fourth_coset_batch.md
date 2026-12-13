# 第四阶段：非交换词迹批处理器的严格审查

## 摘要

本阶段尝试把大交错或 Johnson 二元残余 A(S,T) 转换为有限维表示上的非交换词迹和模块秩标签。该路线有一个可实现的次平方对数预算候选程序，但完整性仍然缺失。对 t=1，任何只使用支持度 k 的词迹、张量收缩、Young 投影或模块秩标签，都退化为至多 k 个顶点模式计数的组合。CFI 图对可以使这些标签全部相同。

因此本阶段得到一个精确的条件性接口，并证明它不能由低支持非交换不变量闭合。要达到目标，仍需要一个能压缩高支持词迹且保持完整陪集的全局定理。

## 1. 残余问题

令 Ω_t=binom([m],t)，令 G≤Sym([m]) 由生成元给出。输入是两个二元关系

    A,B: Ω_t × Ω_t -> {0,1}.

要求返回完整陪集

    C(A,B;G) = {π in G : A(S,T)=B(πS,πT) for all S,T in Ω_t}.

当 t=1、G=Sym(m) 时，这就是一般图同构以及完整自同构群求解。任何对此问题的普适算法都必须覆盖这个特例。

## 2. 非交换词迹候选

在 W_t=F^(Ω_t) 上令 ρ_t(π) 表示置换 π 的自然作用。关系矩阵 A 作用在 W_t 上。对每个有限的矩阵词 w(Z_1,...,Z_r) 构造由 A、A^T、关系颜色投影和有限支持坐标投影组成的矩阵，并记录其迹、秩和核维数。为了避免使用顶点编号，所有支持坐标都对 Sym(m) 求和。

一个可实现的候选程序如下。

    WordTraceSketch(G, k, PrimeBound):
        n <- number of vertices of G
        Features <- empty map

        for r = 1,...,k:
            for every simple graph F on vertex set [r]:
                Features[("injective", F)] <- CountInjectiveCopies(G, F)

            for every set partition P of [r]:
                for every word pattern w of length at most r over
                    {Adjacency, Transpose, P, Identity}:
                    M <- BuildSymmetrizedWordMatrix(G, P, w)
                    for every prime p <= PrimeBound:
                        Features[("rank", p, P, w)] <- rank_Fp(M)
                        Features[("nullity", p, P, w)] <- nullity_Fp(M)

        return CanonicalSort(Features)

    WordTraceCoset(G, H, K, k, PrimeBound):
        if WordTraceSketch(G,k,PrimeBound) !=
           WordTraceSketch(H,k,PrimeBound):
            return EMPTY

        C <- IndividualizeAllOrderedTuples(G,H,k,K)
        return ExactCheckAndCosetUnion(C, G, H, K)

IndividualizeAllOrderedTuples enumerates every ordered tuple of length at most k, transports the associated refined labels, and retains only candidates satisfying the original relation. It is included to make the candidate complete on any branch that obtains a separating tuple. It does not become a complete algorithm merely because all tuples of length k are enumerated.

## 3. 声音性

If φ:G→H is an isomorphism, the induced permutation matrix Pφ satisfies

    A_H = Pφ A_G Pφ^{-1}.

Every symmetrized coordinate projector is conjugated to the corresponding projector sum on H. Consequently every word matrix satisfies

    M_H = P_row M_G P_col^{-1}

or, for square words, M_H=Pφ M_G Pφ^{-1}. Trace, rank, nullity and injective copy counts are preserved. Thus unequal sketches are a sound rejection.

The final exact check verifies A_G(S,T)=A_H(πS,πT) for every pair in Ω_t^2. Every retained representative is therefore a true isomorphism. If the candidate branches exhaust a complete coset decomposition, ExactCheckAndCosetUnion returns the exact coset. This proves soundness and conditional completeness of the final check.

## 4. 位复杂度

Let k=ceil(log(n+2)/loglog(n+3)). There are at most

    sum_{r<=k} 2^(binom(r,2)) = exp(O(k^2))

simple pattern types. Brute-force injective copy counting costs n^{O(r)} for one pattern. The complete low-support feature table therefore costs

    exp(O(k log n + k^2))
    = exp(O((log n)^2 / loglog n))

bit operations, up to polynomial factors and the polynomial number of primes below PrimeBound.

For a fixed word template, matrix construction and Gaussian elimination use at most n^{O(k)} rows and columns. The same asymptotic bound holds if all templates are explicitly represented as DAGs. No factorial group enumeration is hidden in this estimate.

## 5. 低支持族的不完备性

For t=1, every feature above is a linear combination of counts of colored walks, injective copies, or finite graphs with at most O(k) vertices. Expanding matrix products and summing over support coordinates proves this statement. Young symmetrizers and Schur functors only change the basis of the same finite-support tensor space.

The k-variable counting logic equivalence theorem implies that for every fixed k there are nonisomorphic CFI graph pairs with identical counts for all patterns definable with k variables. Taking k=O(log n/loglog n) leaves such pairs. Thus WordTraceSketch(G,k,PrimeBound)=WordTraceSketch(H,k,PrimeBound) can hold for G not isomorphic to H.

This argument does not assert that every possible rank logic fails on every CFI family. It proves only that finite-support word constructions whose rows and columns are bounded-variable relation tables are covered by the CFI obstruction.

## 6. 精确轨道多项式及其成本

The complete orbit object is

    O_A(X) = sum_{π in G} X^{vec(ρ_t(π) A ρ_t(π)^(-1))}.

Two inputs have the same orbit polynomial exactly when they are in the same G-orbit. It returns the complete coset after a stabilizer computation.

    ExactOrbitPolynomial(A, generators):
        enumerate every pi in the generated group G
        term <- EncodeVector(pi A pi^(-1))
        add term to a dictionary
        return dictionary

This is exact but can use |G| terms. For G=Sym(m), |G|=m!, which is far above exp(o((log n)^2)) for the relevant active relation sizes. Compressing this orbit polynomial without losing orbit separation is the missing global theorem.

## 7. 条件性完备性定理

Suppose there exists a family of certificates K_{n,k} with four properties.

1. It is invariant under simultaneous vertex permutation.
2. It is constructible with complete coset lifting in exp(o((log n)^2)) bit time.
3. Its representation length is exp(o((log n)^2)).
4. It separates every pair of nonisomorphic n-vertex graphs.

Then WordTraceCoset followed by exact coset lifting decides general graph isomorphism in exp(o((log n)^2)) time. The proof follows from invariance, separation and the exact final check. The fourth property contains the unresolved problem. The current low-support construction proves only the first three.

## 8. 非交换批处理的新增障碍

A hoped-for shortcut is to replace the orbit polynomial by a small list of traces of words in the adjacency operator and centralizer algebra. For t=1, the centralizer algebra of the natural Sym(m) action is generated by I and J, so it carries no coordinate-level information. Adding the adjacency matrix produces traces of closed walks and products with A, which are spectral or bounded-pattern invariants. Strongly regular graphs collide on the basic traces, while CFI pairs collide on bounded-support refinements.

A second shortcut is to compute a canonical basis of the algebra generated by the word matrices. Such a basis is not permutation-equivariant when eigenvalues or centralizer blocks have multiplicity. Choosing one basis vector inside a repeated block is equivalent to choosing a vertex-orbit representative, which is itself an unresolved canonization problem.

## 9. 剩余定理

A successful route must prove one of the following.

- A high-support orbit polynomial admits a deterministic arithmetic-circuit compression of size exp(o((log n)^2)) with a separating proof.
- A noncommutative module certificate recovers the vertex permutation coset even when all low-support traces and ranks collide.
- Every collision class of the low-support certificate has a canonical quotient whose total size is exp(o((log n)^2)), with complete kernel lifting.

None of these is proved by the present construction. The report records the exact candidate algorithm, its soundness and bit complexity, and the missing lemma without claiming a general GI solution.

