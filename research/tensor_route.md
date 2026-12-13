# Tensor and polynomial-invariant route

## Scope

This note investigates whether tensor powers, Schur-Weyl/Fourier blocks, or compact polynomial circuits can give a deterministic algorithm for general graph isomorphism with running time

\[
\exp(o((\log n)^2)).
\]

The input is a pair of simple graphs on at most (n) vertices. There is no bound on degree, color-class size, automorphism group, or treewidth.

The conclusion is a rigorous partial result. A complete algorithm was not obtained. The natural low-support tensor sketch has the desired sub-quadratic logarithmic cost, but CFI pairs make it incomplete. Moving to high-degree blocks removes the CFI argument only by introducing the unproved compression/evaluation theorem that is essentially the difficult part of GI.

## 1. Coordinate ring and the exact invariant space

Let

\[
R_n=\mathbb Q[x_{ij}:1\le i<j\le n]
\]

and let (S_n) act by

\[
(\sigma\cdot x)_{ij}=x_{\sigma^{-1}(i),\sigma^{-1}(j)}.
\]

For a monomial (m=\prod_{i<j}x_{ij}^{a_{ij}}), form a loopless edge-multigraph (F_m). The vertices of (F_m) are the indices occurring in (m), and the multiplicity of (ij) is (a_{ij}). Two monomials lie in the same (S_n)-orbit exactly when their edge-multigraphs are isomorphic after deleting isolated vertices.

Consequently, the degree-(d) invariant space (R_{n,d}^{S_n}) has a basis indexed by loopless edge-multigraph isomorphism types with (d) edges and at most (2d) non-isolated vertices. An explicit basis element is the Reynolds orbit sum

\[
M_F(x)=\sum_{\sigma\in S_n/Stab(F)}\sigma\cdot m_F(x),
\]

where (m_F) is any labeled copy of (F). This follows directly from the monomial basis and the fact that the finite group action permutes that basis.

On a Boolean adjacency matrix (A_G), repeated powers of a variable do not change its value. After the usual inclusion-exclusion over identifications of pattern vertices, (M_F(A_G)) is a fixed integer multiple of the injective homomorphism count \mathrm{inj}(F,G)\), and the family of all such counts spans the same evaluated invariant space.

This gives a useful completeness statement for the *untruncated* ring. The full orbit of (A_G), or equivalently the multivariate orbit polynomial

\[
\mathcal O_G(Y)=\sum_{\sigma\in S_n}Y^{\operatorname{vec}(P_\sigma A_GP_\sigma^T)},
\]

separates isomorphism classes because its support is the labeled (S_n)-orbit of (A_G). Its direct expansion has (n!) terms.

## 2. A fully specified low-degree tensor sketch

For an integer (D\ge 0), define the sketch

\[
\mathsf{Sketch}_D(G)=\big(\mathrm{inj}(F,G)\big)_{F\in\mathcal F_D},
\]

where (mathcal F_D) is a canonical list of all loopless simple graph types with at most (2D) vertices and all loopless edge-multigraph types with at most (D) edges. Keeping only simple types is sufficient on Boolean inputs after inclusion-exclusion, but the multigraph list makes the ring correspondence explicit.

### Pseudocode

```text
TensorSketch(G, D):
    n <- |V(G)|
    L <- CanonicalUnlabeledPatterns(max_edges=D, max_vertices=2D)
    out <- empty map
    for F in L:
        s <- 0
        for injective map phi: V(F) -> V(G):
            ok <- true
            for uv in E(F):
                if {phi(u), phi(v)} is not an edge of G:
                    ok <- false
                    break
            if ok:
                s <- s + 1
        out[F] <- s
    return out

TensorSketchEqual(G, H, D):
    if |V(G)| != |V(H)|:
        return false
    return TensorSketch(G,D) == TensorSketch(H,D)
```

This is also a concrete tensor contraction. For every pattern (F), the count is the contraction of one adjacency tensor for each edge with equality tensors at pattern vertices and the all-ones tensor over the host vertices.

### Correctness of the sound direction

If (G\cong H), transporting an injective map through an isomorphism gives a bijection between the injections (F\hookrightarrow G) and (F\hookrightarrow H). Hence every coordinate of (mathsf{Sketch}_D) agrees. The test can therefore reject only pairs that are definitely non-isomorphic when a coordinate differs.

The test is not claimed to be complete.

### Deterministic bit complexity

There are at most

\[
2^{O(D^2)}
\]

unlabeled simple graph types on at most (2D) vertices. The number of multigraph types with (D) total edges is bounded by the same expression after absorbing compositions of edge multiplicities. For a pattern with (v\le 2D) vertices, brute-force injection enumeration costs

\[
O(n^v\,\operatorname{poly}(D,\log n))\subseteq n^{2D}\operatorname{poly}(D,\log n).
\]

Thus

\[
T_D(n)=\exp\big(O(D\log n+D^2)\big)\operatorname{poly}(\log n).
\]

Taking

\[
D=\left\lceil\frac{\log n}{\log\log n}\right\rceil
\]

gives

\[
T_D(n)=\exp\!\left(O\!\left(\frac{(\log n)^2}{\log\log n}\right)\right),
\]

which is (\exp(o((\log n)^2))). The estimate is a genuine worst-case bound for this sketch, including pattern generation by exhaustive canonicalization. It does not imply a GI algorithm because the sketch has false positives.

## 3. CFI obstruction to all low-support polynomial tensors

Fix (k). Equality of two graphs in (C^k), counting logic with (k) variables, implies equality of every homomorphism count from a pattern with at most (k) vertices. Injective counts follow by inclusion-exclusion over partitions of the pattern vertices, so they also agree.

For an entry monomial (m) of degree (d), the associated edge-multigraph has at most (2d) vertices. Therefore, if (2d\le k), every orbit sum of degree (d) has the same value on a (C^k)-equivalent pair. Any linear combination of those orbit sums has the same value as well.

CFI constructions over bounded-degree expanders with linear treewidth provide non-isomorphic pairs (G_k,H_k) of size (n=\Theta(k)) that are (C^{c k})-equivalent for a fixed positive constant (c). Choosing (k\ge 2D), the pair satisfies

\[
\mathsf{Sketch}_D(G_k)=\mathsf{Sketch}_D(H_k)
\]

for every (D\le c' n). In particular, (D=\log n/\log\log n) is far below the indistinguishability threshold.

This obstruction applies to every invariant obtained as a linear combination of entry monomials whose individual support uses at most (2D) vertex coordinates. It also applies to any tensor contraction that expands into such monomials, even when the contraction is written using a compact arithmetic circuit. A change of basis in the degree-(d) tensor space cannot help, since it is only a linear transformation of coordinates that already agree.

The statement does not rule out high-degree invariants represented by compact circuits. It identifies exactly where a low-degree or bounded-support tensor proposal fails.

## 4. Schur-Weyl and representation-theoretic compression

One might replace the pattern list by projections onto irreducible (S_n)-modules. For a tensor power (V^{\otimes d}), let (e_\lambda) be a Young symmetrizer or central idempotent, and consider blocks such as

\[
B_{\lambda}(G)=e_\lambda\,A_G^{\otimes d}\,e_\lambda
\]

or contractions of (B_\lambda(G)) with invariant tensors. These blocks are equivariant under simultaneous relabeling and their traces are graph invariants.

For fixed (d), this is only a change of coordinates in the degree-(d) invariant space. Every resulting scalar is a linear combination of the orbit sums above. Therefore the CFI obstruction remains for (d=O(\log n/\log\log n)), and more generally for (2d\le c n).

The dimension of the invariant space is already the number of pattern orbits, which is (2^{\Theta(d^2)}) in the relevant range. A Fourier transform can reduce storage for a particular vector, but it does not prove that a smaller set of blocks separates all Boolean adjacency matrices. A complete block-selection theorem would be a new theorem, not a consequence of Schur-Weyl duality.

## 5. High-degree compact circuits and the remaining gap

A high-degree invariant can avoid the preceding CFI argument. For example, determinants of equivariant matrices, characteristic polynomials of graph-derived operators, and orbit products use all (n) coordinates. They are computable from polynomial-size arithmetic descriptions in special cases. None of the standard examples is complete.

* A characteristic polynomial of (A_G) and all traces \mathrm{tr}(A_G^i)\) depend only on the spectrum. Cospectral non-isomorphic regular graphs give collisions.
* Operators generated only by (I), (A_G), matrix multiplication, and trace stay inside the adjacency algebra. They cannot distinguish graphs whose corresponding symmetric matrices have the same relevant algebraic data.
* Adding entrywise products, diagonal extraction, or tensor contractions increases expressive power, but a general compact circuit then needs an explicit proof that its output separates every (S_n)-orbit. No such proof is known. If the circuit uses a sum over all permutations, its direct evaluation is factorial. If it avoids that sum, the missing argument is precisely why the avoided orbit search remains complete.

The finite-group invariant theorem supplies a finite generating set, with a degree bound no better than the group order in general. It is existential and does not provide a polynomial-time separating set for the Boolean adjacency slice. The exact orbit polynomial gives a separating invariant but has factorial support. These two facts leave a precise constructive gap.

### Conditional high-degree interface

The following interface would be sufficient, but it is unproved.

```text
CompleteTensorBlocks(G):
    return a list B_1(G), ..., B_r(G) of equivariant tensor blocks
    with r and every block dimension bounded by exp(o((log n)^2))

TensorGI(G,H):
    if |V(G)| != |V(H)|: return false
    X <- CompleteTensorBlocks(G)
    Y <- CompleteTensorBlocks(H)
    if X != Y: return false
    return RecoverPermutationFromBlocks(G,H,X)
```

The required theorem would have to establish all four properties below.

1. **Separation**. Equal block lists imply (G\cong H).
2. **Constructive evaluation**. Each block is evaluated in the stated worst-case time without summing over (n!) permutations.
3. **Equivariance**. Relabeling (G) relabels a compatible block basis, rather than changing a hidden canonical choice.
4. **Recovery**. Equal blocks yield an explicit vertex bijection, including CFI parity pairs, strongly regular collisions, Johnson actions, and graphs with a one-cell color-refinement partition.

Supplying these four statements would solve the requested problem. They are currently the unresolved part of the route.

## 6. Relation to tensor-network width

A useful restricted theorem is available. If every invariant in a proposed family expands into a sum of monomials whose support hypergraph has at most (k) vertex variables, then the family is (C^k)-local in the sense above and cannot separate the corresponding CFI pairs. This covers bounded-order tensor powers, bounded-support orbit sums, and tensor networks whose contractions never expose more than (k) host vertices simultaneously.

A tensor network with large global support can escape this argument, but then its correctness proof must address global parity and high-arity residual actions. Calling such a network “compressed” does not establish a complexity bound. The intermediate tensors may have dimension (n^{\Omega(k)}), and exact comparison may require exponentially many coefficients.

## 7. Final status

The tensor/polynomial-invariant route yields a rigorously implementable sketch with running time

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{\log\log n}\right)\right),
\]

but CFI pairs prove that the natural low-degree version is incomplete. Representation-theoretic basis changes do not alter that conclusion. High-degree compact invariants remain a possible research direction, yet no polynomial-size deterministic separating block family, constructive evaluation algorithm, and vertex-recovery proof are supplied here.

This report therefore records a precise obstruction and a conditional interface. It is not a general graph-isomorphism algorithm.
