# 第七阶段：非局部 CFI、覆盖空间和群上同调

## 目标

前几阶段已经把二进制 CFI 云的奇偶约束化为 `GF(2)` 线性系统。本阶段尝试扩大到非局部覆盖和非阿贝尔纤维，目标仍是逐输入的

\[
\exp\!\left(o((\log n)^2)\right)
\]

算法，并要求返回完整同构陪集。

结论是，覆盖空间上的 holonomy 可以给出一个新的声音子算法。它完整处理已知基图映射和阿贝尔或幂零纤维。非阿贝尔 holonomy 的同时共轭仍然包含原始轨道问题。覆盖结构也不能由任意图输入自动恢复。

## 1. 电压图和覆盖

令 `B=(U,E)` 是有向边成对的基图，`Γ` 是一个给定的有限群。电压标记满足

\[
\lambda(uv)=\lambda(vu)^{-1}.
\]

其右正则覆盖 `L(B,λ)` 的顶点是 `(u,a)`，其中 `u∈U` 且 `a∈Γ`。对每条有向基边 `uv`，加入

\[
(u,a)\sim(v,a\lambda(uv)).
\]

给定基图同构 `φ:B_X→B_Y` 和固定群同构 `α:Γ_X→Γ_Y`，一个纤维保持的覆盖同构由群元素 `h_u∈Γ_Y` 决定，并满足

\[
\lambda_Y(φ(uv))
=h_u^{-1}\,\alpha(\lambda_X(uv))\,h_v.
\tag{V}
\]

这是非阿贝尔的 0-cochain 规范变换。若 `Γ` 阿贝尔，取群坐标后式 (V) 是仿射线性方程。

## 2. 非局部 Holonomy 伪代码

基图映射 `φ` 和群同构 `α` 由上层流程提供。下面的子程序先处理已知覆盖结构，再比较非树边的 holonomy。

```text
NonlocalHolonomyCoset(BX, BY, lambdaX, lambdaY, phi, alpha, Gamma):
    TX <- DeterministicSpanningTree(BX)
    TY <- phi(TX)

    # Gauge-fix all tree labels to identity.
    gx <- TreeGauge(lambdaX, TX, root=the least vertex)
    gy <- TreeGauge(lambdaY, TY, root=phi(root))
    hx <- HolonomyTable(gx, TX)
    hy <- HolonomyTable(gy, TY)

    # A root value h determines all h_u along the tree.
    Candidates <- SolveSimultaneousConjugacy(
        [alpha(hx[e]) for e in NonTreeEdges(TX)],
        [hy[phi(e)] for e in NonTreeEdges(TX)],
        Gamma)
    if Candidates = EMPTY:
        return EMPTY

    # Verify the original voltage equations, then return every lift.
    Answers <- EMPTY_COSSET_UNION
    for hroot in Candidates:
        h <- PropagateGaugeOnTree(hroot, gx, gy, phi, alpha)
        if VerifyVoltageEquation(lambdaX, lambdaY, phi, alpha, h):
            add BuildCoverLift(h, phi, alpha) to Answers
    return ExactCosetUnion(Answers)
```

`TreeGauge` is a deterministic multiplication scan along the tree. `HolonomyTable` stores the label of every fundamental cycle. `SolveSimultaneousConjugacy` is the only nontrivial group step. It must return a representative and generators of the common centralizer

\[
\{h\in\Gamma:h^{-1}a_i h=b_i\text{ for every }i\}.
\]

The final verification is retained even when the holonomy table was used, so no unverified quotient condition is accepted.

## 3. Correctness for a fixed base map

### Lemma 3.1

For fixed `φ` and `α`, equation (V) has a solution if and only if the corresponding tree-gauged holonomy tuples are simultaneously conjugate.

### Proof

Choose a root `r`. Along each tree edge, (V) determines `h_v` uniquely from `h_r` because the tree label is invertible. Hence all unknowns are determined by one root value. Substituting these propagated values into every non-tree edge gives

\[
h_r^{-1}\,\alpha(H_X(c))\,h_r=H_Y(φ(c))
\]

for each fundamental cycle `c`. This is simultaneous conjugacy of the holonomy tuples. Conversely, a simultaneous conjugator propagates along the tree and satisfies every non-tree equation, so it gives a solution of (V). ∎

### Lemma 3.2

If `SolveSimultaneousConjugacy` returns a representative and generators of its full solution coset, `NonlocalHolonomyCoset` returns exactly the complete fiber-preserving cover-isomorphism coset for the fixed `φ,α`.

### Proof

Lemma 3.1 gives a bijection between root conjugators and voltage solutions. Tree propagation is injective, and `BuildCoverLift` maps each voltage solution to the unique fiber-preserving cover map. The common-centralizer generators map to the kernel of the lift map. Exact union over all returned root cosets preserves all target twists and all source automorphisms. ∎

## 4. Abelian and nilpotent fibers

If `Γ` is finite abelian and an explicit decomposition

\[
Γ\cong\prod_i\mathbb Z/q_i\mathbb Z
\]

is given, simultaneous conjugacy becomes equality after transport by `α`, and all tree equations are coordinatewise affine equations. A deterministic Smith or Gaussian elimination returns a complete coset. If `Γ` has an explicit central series with abelian factors, apply the same procedure layer by layer. The total bit cost is polynomial in `|B|+|Γ|` and in the total description length of the series, because no element of a large kernel is enumerated.

This strictly generalizes the binary CFI lift. The CFI parity variables are the coordinates of an elementary abelian fiber and the cycle constraints are exactly the holonomy equations.

## 5. A bounded non-Abelian candidate

For a permutation representation `Γ≤Sym(q)`, one can avoid full group enumeration by comparing bounded word data. Let `L` be

\[
L=\left\lceil\frac{\log(q+2)}{(\log\log(q+3))^2}\right\rceil.
\]

```text
BoundedHolonomySketch(tuple A, tuple B, L):
    S <- empty multiset
    for every word w of length at most L in formal tuple symbols
            and inverses:
        append the cycle type of w(A) to S
        append traces of w(A) in all tensor powers of degree at most L
    return CanonicalSort(S)

BoundedHolonomyCoset(A, B, L):
    if BoundedHolonomySketch(A,L) != BoundedHolonomySketch(B,L):
        return EMPTY
    return CONDITIONAL_EXACT_CENTRALIZER_LIFT(A,B)
```

The number of word templates and tensor blocks is `q^{O(L)}` when the tuple length is treated as part of the explicit residual table. With DAG sharing, the intended bound is

\[
\exp\!\left(O\!\left(\frac{(\log q)^2}{(\log\log q)^2}\right)\right).
\]

The sketch is sound under simultaneous conjugacy because every word and every tensor trace is conjugation invariant. The final exact lift is still conditional.

## 6. Why the non-Abelian step remains hard

The simultaneous-conjugacy problem for an arbitrary tuple in `Sym(q)` can encode isomorphism of a colored relational structure. A standard explicit encoding replaces every relation incidence by a constant-size permutation gadget, marks the vertex and gadget parts by disjoint cycle lengths, and uses one permutation for each incidence role. A simultaneous conjugator must preserve the marked parts and therefore induces exactly a structure isomorphism. This reduction has polynomial size and can be made faithful with fixed cycle-length markers.

Consequently a theorem that solved `SolveSimultaneousConjugacy` for arbitrary tuples in `Sym(q)` in `exp(o((\log q)^2))` time, with full centralizer generators, would already imply the target general GI algorithm. Restricting the tuple to bounded word data does not change this: non-conjugate tuples can share all words up to any fixed length once the underlying relational gadgets are chosen with sufficiently high local indistinguishability.

The same boundary appears without any encoding gadget in the residual formulation. Let `Γ=Sym(m)` act on `[m]` and let the residual be an arbitrary binary relation `R⊆[m]^2`. Its stabilizer equation

\[
R(i,j)=R(\pi i,\pi j)
\]

is exactly graph automorphism, while the two-input version is graph isomorphism. A cohomology class of the difference cannot remove the unknown non-Abelian permutation.

## 7. Coverage gap for arbitrary graphs

`NonlocalHolonomyCoset` assumes a verified voltage-cover decomposition and a known base map. An arbitrary simple graph need not expose a canonical fiber partition or a covering base. Forcing every graph into a cover by adding gadgets preserves isomorphism but can make the base-fiber relation itself encode the original adjacency matrix. Recovering a canonical cover then requires the same unknown permutation orbit problem.

Therefore the following conditional theorem is valid.

> If every residual produced by the general GI recursion either has a verified abelian or nilpotent voltage-cover certificate, or has a non-Abelian holonomy tuple admitting a complete sub-quadratic conjugacy solver, then replacing the residual branch by `NonlocalHolonomyCoset` yields a complete `exp(o((log n)^2))` algorithm.

The premise is currently unproved. The nonlocal cohomology route adds a rigorous cover-space branch and an exact simultaneous-conjugacy formulation, but it does not bypass the non-Abelian quotient or the missing canonical fiber theorem.

## 8. Conclusion

Nonlocal holonomy gives a global formulation of the CFI parity mechanism and a polynomial exact algorithm for explicit abelian and nilpotent covers. Its genuinely new obstruction is simultaneous conjugacy of arbitrary non-Abelian holonomy tuples. That problem contains graph isomorphism with complete centralizer recovery. No unconditional general `exp(o((log n)^2))` algorithm follows from this route.
