# 大交错和 Johnson 作用的基大小二分审查

## 目标

令
\[
k=\left\lceil\frac{\log n}{\log\log(n+3)}\right\rceil.
\]
若当前候选作用群有基大小不超过 `k`，逐点个别化的候选数至多
\[
n^k=\exp(O(\log^2 n/\log\log n))=\exp(o((\log n)^2)).
\]
因此自然设想是把所有大基情形归约到可压缩的交错或 Johnson 作用。

## 小基分支

对置换群 `G` 和一个基 `B=(b_1,...,b_r)`，枚举目标端的有序像，并在每一步用点稳定子成员测试和颜色检查。若 `r<=k`，候选数为 `n(n-1)...(n-r+1)`，每个候选的验证和群提升是多项式位时间。该分支确实满足
\[
\exp(O(\log^2 n/\log\log n))\operatorname{poly}(L).
\]

这个论证只覆盖基小的作用。不能把“基大”直接当作图容易，因为一般置换群的大基作用可以承载任意高阶关系。

## Giant/Johnson 识别后的压缩尝试

假设一个原始作用的 socle 是 `Alt(m)`，作用域为 `t`-子集集
\[
\Omega=\binom{[m]}t,
\qquad |\Omega|=N=\binom mt.
\]
群算法可以恢复每个位置对应的 `t`-子集坐标。对两个同一 Johnson 作用域中的位置，socle 轨道由交集大小决定。若待比较字符串是由单个二元关系给出的、且关系本身已知保持 socle，则可以压缩为 `t+1` 个交集类型。

但图同构的剩余字符串 `x` 是任意输入关系。求 `x` 与 `y` 在 `Alt(m)` 下的同构，等价于求两个 `t`-元关系结构的置换同构。其完整形式是
\[
\exists\pi\in Alt(m)\quad x(S)=y(\pi(S))\quad(S\in\binom{[m]}t),
\]
这不是由 Johnson 轨道表决定的。Johnson 轨道只描述群的轨道，不能替代输入关系的高阶信息。

## 为什么 `t=2` 不能直接推广

当 `t=2` 时，`x` 是一个普通图或有限颜色图，作用域原子数 `m` 约为 `\sqrt N`。在这个特殊情形，可以递归调用更小的图同构实例，得到一个有希望的收缩。

当 `t>=3` 时，`x` 是一般 `t`-均匀超图的边指示。一般超图同构可通过关联图编码为图同构，但该关联图有
\[
O(m+|E_x|)\le O(m+N)
\]
个顶点，最坏时仍为 `Theta(N)`。这没有产生严格规模下降。

更强的压缩需要把任意 `t`-元关系编码成 `m^{O(1)}` 个、且对 `t` 不增长的二元关系。这样的编码会给出任意高阶关系置换同构的统一多项式压缩，等价于一个尚未得到的张量/超图同构强提升定理。简单的二元投影不完备，因为不同超图可以有相同的所有低阶投影。

## 基大小二分的复杂度障碍

下面的伪代码是正确的候选框架，但在 `LargeBase` 分支处停留在公开问题。

```text
GI(X,Y):
    refine colors and split components
    construct the current candidate permutation group G
    k <- ceil(log(n)/log(log(n+3)))
    if BaseSize(G) <= k:
        enumerate all ordered images of a base
        retain exactly those extending to a color-and-edge isomorphism
        return the union of exact cosets
    decompose primitive sections of G
    if a section is Alt(m) or Sym(m) on singletons:
        use the orbit table and solve the induced uniform relation
    if a section is Johnson(m,t):
        recover t-subset coordinates
        if t = 2:
            recursively solve the induced graph on m atoms
        else:
            return LargeBaseHypergraphGI(x,y,m,t)
    recurse through the remaining kernel and lift all cosets
```

`LargeBaseHypergraphGI` is the missing operation. It must solve arbitrary `t`-uniform hypergraph isomorphism with a cost sub-quadratic in `log N`, uniformly for `3<=t<=m-3`, while returning the full stabilizer coset. No proof of such an operation is known. A brute-force atom permutation costs
\[
m!=\exp(\Theta(m\log m)),
\]
which is much larger than `exp(o(log^2 N))` when `m=N^{1/t}` and `t` is fixed.

## Stress tests

- A unique colored `t`-set can pin a `t`-subset but leaves an `Alt(m-t)` action on the other atoms. Iterating this construction encodes arbitrary graph and hypergraph relations, so “one Johnson block is easy” is not a completeness proof.
- CFI parity can be embedded in high-arity relations while all fixed-size projections agree. Thus retaining only intersection-size statistics loses the global kernel constraint.
- Johnson graphs and their complements have huge automorphism groups but simple relations. This shows that large group order alone is not a lower bound. The hard case is a large group acting on an arbitrary residual relation.
- Strongly regular and rank-three examples defeat replacing the residual hypergraph by spectrum or coherent-algebra intersection numbers.

## Exact conclusion

The base-size threshold is a real improvement for the small-base branch, giving `exp(O(log^2 n/log log n))`. It does not close the general problem. A complete sub-quasipolynomial algorithm would need a new theorem of one of the following forms:

1. a uniform sub-quasipolynomial algorithm for arbitrary high-arity relation isomorphism under `Alt(m)`;
2. a polynomial-size, permutation-equivariant encoding of every such relation into a lower-arity structure;
3. a proof that graph-derived Johnson residuals are a strict subclass excluding arbitrary hypergraph relations, together with a complete solver for that subclass.

None of these statements follows from the existing Johnson coordinate routines. The report therefore records a rigorous partial route and the exact obstruction rather than claiming a general algorithm.
