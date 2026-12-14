# 第七阶段：扩张器分解与谱分离路线

## 目标

本路线尝试用稀疏割和谱间隙把图同构递归分解。希望非扩张图通过小割缩小，扩张图通过谱嵌入在

\[
\exp\!\left(o((\log n)^2)\right)
\]

内恢复完整陪集。

结论是稀疏割可以在多项式时间内产生必要条件，具有谱分离承诺的扩张图也可以在多项式时间内处理。一般扩张器分支缺少规范切分、谱重空间中的等变基和完整陪集恢复。强正则扩张图提供了直接的谱碰撞压力测试。

## 1. 可计算的分解证书

对连通图 `G`，令 `L_G` 为归一化 Laplacian。用带有有理区间证书的特征值算法近似第二特征值 `lambda_2`。固定常数 `eps>0`，可以返回以下之一。

- 一个经核验的割 `S,V-S`，满足 `conductance(S) <= eps`。
- 一个经核验的下界 `lambda_2 >= eps^2/2`，由 Cheeger 型不等式给出扩张证书。

```text
CertifiedExpanderSplit(G, eps):
    if G is disconnected:
        return COMPONENTS
    [lo, hi, vector] <- CertifiedSecondEigenpair(G)
    if hi < eps^2/2:
        S <- SweepCut(vector)
        if Conductance(S) <= eps:
            return SPARSE_CUT(S, V(G)-S)
    if lo >= eps^2/2:
        return EXPANDER_CERTIFICATE(lo)
    return REFINEMENT_REQUIRED
```

`CertifiedSecondEigenpair` can use exact characteristic-polynomial isolation and rational interval arithmetic. Its cost is polynomial in the explicit adjacency matrix for a fixed precision and a declared gap. The procedure is a certificate generator, not yet an isomorphism algorithm.

## 2. Recursive candidate

```text
ExpanderGI(G,H):
    if orders or colors differ:
        return EMPTY
    cG <- CertifiedExpanderSplit(G, eps)
    cH <- CertifiedExpanderSplit(H, eps)
    if one side is COMPONENTS and the other is not:
        return EMPTY
    if both sides have certified sparse cuts:
        enumerate all cut-compatible full cosets
        recursively solve the two sides and the cross matrix
        merge exact lifted cosets
    if both sides have expander certificates:
        return ExpanderCoset(G,H)
    return REFINEMENT_REQUIRED
```

The sparse-cut branch is correct only if the algorithm enumerates every cut that can be transported by an isomorphism. A single sweep cut is not an invariant choice. `ExpanderCoset` is the unresolved subproblem.

## 3. Promised spectral branch

There is a rigorous restricted branch. Suppose both adjacency matrices have simple real spectrum and the absolute-coordinate row signatures of a certified orthonormal eigenbasis are pairwise distinct.

```text
SimpleSeparatedSpectrumGI(G,H):
    compute isolated eigenvalues and certified eigenvectors
    if eigenvalue multisets differ:
        return EMPTY
    for v in V(G):
        sigG[v] <- (abs(q_1[v]),...,abs(q_n[v]))
    for w in V(H):
        sigH[w] <- (abs(r_1[w]),...,abs(r_n[w]))
    if the signature multisets differ or a signature repeats:
        return UNRESOLVED
    pi <- map equal signatures
    if A_H = P_pi A_G P_pi^{-1}:
        return [pi, generators of Aut(G)]
    return EMPTY
```

Under the stated separation promise, an isomorphism maps each eigenvector to the corresponding eigenvector up to sign. Absolute coordinates remove those signs, and unique row signatures recover the vertex permutation. The final adjacency check is necessary and sufficient. Certified eigenvalue and eigenvector separation gives polynomial bit complexity for this promised branch.

This branch does not cover repeated eigenspaces, equal absolute rows or nontrivial orthogonal rotations inside an eigenspace.

## 4. Why expansion does not solve the general branch

### Noncanonical sweep cuts

An expander decomposition returns a cut certificate only when a sparse cut exists. Several cuts can have the same conductance and no input-independent rule selects the cut transported by an unknown isomorphism. Enumerating all minimum or near-minimum cuts can be exponential. A canonical separator theorem with complete coset lifting is missing.

### Spectral multiplicity

The spectrum is only a conjugacy invariant. If an eigenspace has dimension greater than one, an isomorphism may act by an arbitrary orthogonal transformation on that space. Choosing a basis by row reduction or numerical sign rules depends on vertex ordering. An equivariant basis selection is exactly a coordinate-recovery problem.

### Strongly regular expanders

The Shrikhande graph and the `4 x 4` rook graph are nonisomorphic graphs with common parameters `(16,6,2,2)`. Their adjacency spectra are both `6,2,-2` with the same multiplicities, and their adjacency algebras have the same three-dimensional relation structure. They are connected positive-gap regular graphs, so expansion and the full spectrum do not imply isomorphism.

### CFI on high-girth bases

CFI constructions are defined over regular high-girth base graphs. Choosing expander bases is a direct stress test for any claim that expansion alone supplies a small-dimensional complete certificate. A proof that a particular CFI lift preserves a quantitative spectral gap would strengthen this obstruction, but the present route does not rely on that unproved strengthening. It already fails on the exact spectral and separator promises above.

## 5. Cross-matrix obstruction

Even if both induced halves are certified expanders and have known complete internal cosets, the cross relation is an arbitrary matrix. The synchronized matching construction from `research/seventh_communication.md` creates a graph with two matched color classes whose entire input information lies in the cross matrix. It preserves graph isomorphism and has linear size.

Therefore a general `ExpanderCoset` routine that handles arbitrary cross constraints would already provide a general GI algorithm. Replacing the cross matrix by row spectra, singular values, fixed-size minors or bounded walk counts loses orbit information.

## 6. Conditional transfer theorem

Assume the following two new theorems.

1. There is a canonical separator family of size `exp(o((log n)^2))` whose members cover every graph isomorphism and whose full cosets can be lifted.
2. There is a deterministic `ExpanderCoset` routine for every certified expander pair, with the same complexity and complete source generators.

Then `ExpanderGI` with recursive sparse-cut calls returns the exact graph-isomorphism coset within `exp(o((log n)^2))`. The proof is by disjoint coset union and a decreasing cut potential.

Neither theorem is established here. The first is an equivariant separator problem, and the second contains the arbitrary cross-matrix orbit problem.

## 7. Conclusion

Expander decomposition gives useful polynomial certificates and a correct spectral algorithm for a separated promise class. It does not provide a general algorithm. The common obstruction is high-support coordinate recovery inside a positive-gap graph. Any proposed expander shortcut must provide a canonical separator, an equivariant basis for repeated spectral spaces and a complete cross-coset lift. Those requirements remain unproved.
