# EntropyTransfer 的自然 `Sym(m)` 特例

## 问题

给定两个 `m` 点简单图 `X,Y`，求完整陪集

\[
\operatorname{Iso}(X,Y)=\{\pi\in\operatorname{Sym}(m):
 A_X[u,v]=A_Y[\pi(u),\pi(v)]\text{ 对所有 }u,v\}.
\]

这是 `EntropyTransfer` 的自然作用特例。它也是整个问题的最小非阿贝尔测试，因为这里没有核、没有覆盖空间和没有可用的线性化商。

## 可证的短基分支

定义一个有序顶点组 `B=(b_1,...,b_k)` 为关系解析组，如果对任意未选顶点 `u,v`，至少有一个显式支持至多 `k` 的测试模板在 `u` 和 `v` 上给出不同值。最简单的模板是邻接向量

\[
\sigma_B(u)=(A_X[u,b_1],...,A_X[u,b_k]).
\]

更强的模板可以包括有根步行、带颜色小图计数和有限域秩，但必须把展开支持和计算时间显式计入。

若 `B` 已知且解析，枚举 `Y` 中的有序像组即可完成精确求解。

```text
ResolvingBaseCoset(X, Y, B, TestFamily):
    k <- length(B)
    Answers <- EMPTY_COSSET_UNION
    for ordered tuple C in V(Y)^k:
        if atomic_type_X(B) != atomic_type_Y(C):
            continue
        if any repeated coordinate is forbidden:
            continue

        sigX <- EvaluateTests(X, B, TestFamily)
        sigY <- EvaluateTests(Y, C, TestFamily)
        if sorted(sigX) != sorted(sigY):
            continue

        pi <- the map sending each signature class in X
              to the equal signature class in Y
        if every class is a singleton and pi extends C:
            if A_X[u,v] = A_Y[pi(u),pi(v)] for all u,v:
                K <- AutCosetGeneratorsAfterFixedTuple(X, B, C)
                add [pi,K] to Answers
    return ExactCosetUnion(Answers)
```

If `B` is an actual resolving base, every isomorphism maps `B` to one of the enumerated `C`, and the singleton signature classes recover its remaining vertex images. Therefore the procedure returns the exact full coset. If `k=ceil(log(m+2)/(log log(m+3))^2)`, its tuple enumeration has cost

\[
m^k=\exp\!\left(O\!\left(\frac{(\log m)^2}{(\log\log m)^2}\right)\right).
\]

This is a valid target-budget branch.

## Why a group-only entropy theorem fails

The ordinary base of the ambient group `Sym(m)` has size `m-1`, even when the graph is rigid. The stabilizer base of `Aut(X)` can be zero in that same case. These are different notions. A procedure cannot invoke a small base for `Aut(X)` before computing the relation stabilizer.

The Johnson action gives an exact hard family. Let `Sym(m)` act on two-subsets and encode an arbitrary graph by

\[
x_X(\{u,v\})=A_X[u,v].
\]

Then `x_X` and `x_Y` lie in the same orbit exactly when `X` and `Y` are isomorphic. The ordinary base size of this action is at least `(m-1)/2`. Consequently a theorem saying that a large ambient base always yields a cheap transfer would already solve general GI.

Likewise, for any hard graph `Z`, the disjoint union `Z\sqcup K_r` has

\[
\operatorname{Aut}(Z\sqcup K_r)\cong\operatorname{Aut}(Z)\times\operatorname{Sym}(r),
\]

while isomorphism of these augmented graphs is equivalent to isomorphism of `Z`. A large automorphism factor can therefore coexist with an arbitrary hard residual.

## A concrete limitation of one-round resolving signatures

Take a rigid 3-regular graph `B` and attach one pendant leaf `\ell_v` to every vertex `v` of `B`. Call the resulting graph `C(B)`. The base vertices have degree at least four and the leaves have degree one, so every automorphism of `C(B)` restricts to an automorphism of `B`. Hence `C(B)` is rigid.

For any vertex set `S`, if two leaves `\ell_u,\ell_v` are outside `S` and neither `u` nor `v` is in `S`, then their one-step adjacency signatures to `S` are both the all-zero vector. Thus a one-round adjacency signature requires all but at most one base vertex to lie in `S` before it separates all leaves. This example does not refute algorithms that first recognize and quotient pendant structure. It does refute an entropy lemma based only on a small one-round adjacency resolving set.

## The exact missing transfer statement

The natural candidate theorem is the following.

> **Relation-resolving dichotomy.** For every pair of `m`-point graph states, a deterministic algorithm running in `exp(o((log m)^2))` time either returns an equivariant resolving base of length `o(log m)`, or returns a strict quotient together with its complete non-Abelian kernel lift.

The first branch is handled by `ResolvingBaseCoset`. The second branch would imply `EntropyTransfer`. The Johnson encoding and the `Z\sqcup K_r` construction show that the dichotomy cannot use only ambient group base size, group order, or the presence of a large symmetric factor. It must inspect the residual relation itself and produce a new global invariant.

## Conclusion

The `Sym(m)` special case admits a fully proved target-budget algorithm on the resolving-base branch. The all-input completion is equivalent to the relation-resolving dichotomy above. No proof of that dichotomy is currently available, and replacing it by a black-box transfer theorem would restate general GI.
