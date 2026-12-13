# Max-strength homomorphism-count route

## Scope

This report studies graph homomorphism counts and graph algebra as a possible route to a deterministic worst-case algorithm with running time

\[
\exp\!\left(o((\log n)^2)\right).
\]

The route gives exact pseudocode, an unconditional sound sub-quadratic-log certificate family, and an unconditional complete certificate with exponential size. The missing step is a compact completeness theorem. No general GI algorithm is claimed.

## 1. Homomorphism sketches

For finite simple graphs `F` and `G`, let

\[
\operatorname{hom}(F,G)
  =\left|\{f:V(F)\to V(G):uv\in E(F)\Rightarrow f(u)f(v)\in E(G)\}\right|.
\]

Let `Patterns(D)` be one canonical representative of every simple graph with at most `D` vertices. The following is an explicit certificate.

```text
HomCount(F, G):
    r <- |V(F)|
    total <- 0
    for every map f : V(F) -> V(G):
        ok <- true
        for every edge {u,v} in E(F):
            if {f(u),f(v)} not in E(G):
                ok <- false
                break
        if ok:
            total <- total + 1
    return total

HomSketch(G, D):
    C <- empty list
    for F in Patterns(D) in canonical order:
        append (F, HomCount(F,G)) to C
    return C

PinnedHomSketch(G, D):
    C <- empty table
    for r = 0,...,D:
        for every ordered tuple a in V(G)^r:
            for F in Patterns(D-r):
                append HomCountWithPins(F,G,a) to C[a,F]
    return CanonicalSort(C)

HomSketchGI(G,H,D):
    if |V(G)| != |V(H)|:
        return EMPTY
    if HomSketch(G,D) != HomSketch(H,D):
        return EMPTY
    return UNKNOWN
```

`HomCountWithPins` sums homomorphisms whose designated pattern vertices are mapped to the tuple `a`. All tables are indexed by canonical pattern codes, not by an input vertex ordering.

The `UNKNOWN` result is intentional. Equality of a finite sketch is a necessary condition for isomorphism, and a complete solver must add a new separation or lifting theorem.

## 2. Soundness

If `\varphi:G\to H` is an isomorphism, composition by `\varphi` is a bijection between homomorphisms from every `F` to `G` and homomorphisms from `F` to `H`. With pins, the same bijection sends a tuple `a` to `\varphi(a)`. Therefore `HomSketch` and `PinnedHomSketch` are invariant under isomorphism.

The rejection branch of `HomSketchGI` is sound. If a complete candidate list of vertex bijections is later produced, each candidate is checked against all adjacency bits. The surviving representatives and stabilizer generators then form an exact coset. This last step is elementary, but producing an exhaustive candidate list is the unresolved part.

## 3. Sub-quadratic-log complexity

The number of labeled simple graphs on `r` vertices is `2^{binom(r,2)}`, so

\[
|\operatorname{Patterns}(D)|
 \leq \sum_{r\leq D}2^{\binom r2}
 =\exp(O(D^2)).
\]

Canonicalizing the pattern list only reduces this count. The brute-force homomorphism count for a pattern of size `r` costs `n^r r^{O(1)}` operations. Integer values are at most `n^r`, so their bit length is `O(r log n)`. Thus

\[
\operatorname{time}(\operatorname{HomSketch})
 =\exp(O(D\log n+D^2))
\]

deterministic bit operations, up to polynomial factors.

Taking

\[
D=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil
\]

gives

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
 =\exp(o((\log n)^2)).
\]

The pinned table has the same order after sharing pattern computations and treating each tuple as an explicit state. This is a real budget bound for the certificate family, without factorial enumeration or a group oracle.

## 4. An unconditional complete homomorphism certificate

The full homomorphism vector is complete by the Lovász homomorphism theorem. A finite version is enough for graphs of a fixed common order `n`.

```text
CompleteHomVector(G):
    n <- |V(G)|
    C <- empty list
    for r = 0,...,n:
        for every simple graph F on [r] up to isomorphism:
            append (F, HomCount(F,G)) to C
    return C

CompleteHomGI(G,H):
    if |V(G)| != |V(H)|:
        return NO
    return (CompleteHomVector(G) = CompleteHomVector(H))
```

### Proof of completeness

For a pattern `F`, injective homomorphism counts can be recovered from homomorphism counts of quotients of `F` by Möbius inversion on the partition lattice of `V(F)`. A quotient that acquires a loop has zero homomorphism count into a loopless graph. Induced embedding counts are then recovered from injective counts by inclusion-exclusion over the nonedges of `F`.

Suppose `G` and `H` have `n` vertices and all homomorphism counts for patterns of order at most `n` agree. Take `F=G`. The induced embedding count of `G` into `G` is positive. The same count in `H` is positive, so `H` contains an induced copy of `G` on `n` vertices. That copy uses every vertex of `H`, hence it is an isomorphism. The converse follows from homomorphism invariance.

This proves a complete decision algorithm, but it does not meet the requested complexity.

## 5. Cost of the complete vector

The number of pattern graphs of order at most `n` is

\[
\exp(\Theta(n^2)).
\]

Even before evaluating counts, enumerating this explicit basis is far above `exp(o((log n)^2))`. Multiplicativity under disjoint union reduces the basis to connected patterns but leaves `exp(Theta(n^2))` connected patterns in the worst case. The theorem therefore identifies a precise compression problem rather than a solution.

One can write a formal generating object

\[
Z_G(\mathbf{x})
 =\sum_F \operatorname{hom}(F,G)\,\mathbf{x}^{[F]},
\]

whose full coefficient vector is complete. A compact arithmetic circuit for `Z_G` with a deterministic equality test would be a new complete GI certificate. No such circuit construction or equality theorem is known here. Writing `Z_G` as an unexpanded object hides the same exponential pattern family.

## 6. CFI obstruction to the sub-quadratic sketch

For every pattern `F` with `r` vertices, `hom(F,G)` is definable by a counting-logic formula using at most `r` variables. The formula is

\[
\sum_{x_1,\ldots,x_r}\prod_{ij\in E(F)}E(x_i,x_j),
\]

with the sum represented by counting quantifiers. The pinned version with `s` pinned vertices and a pattern of size `r` uses at most `r+s` variables.

Therefore a pair of nonisomorphic CFI graphs that is equivalent in `C^k` has equal homomorphism counts for every pattern of order at most `k`, and equal pinned counts whenever the total support is at most `k`. Standard CFI lower bounds provide such pairs for widths growing with the base graph size. Consequently choosing `D=o((\log n)^2)` or even `D=O(\log n/\log\log n)` cannot establish completeness through this sketch family.

This statement concerns bounded-support homomorphism counts. It does not claim that every possible finite-field rank logic is defeated by the same argument.

## 7. Strongly regular and Johnson stress tests

Strongly regular graphs with the same parameters share the degree, spectrum, and all walk counts generated by the three-dimensional adjacency algebra. Thus replacing the hom table by a short list of spectral or low-degree algebra moments loses information. A complete proof would need to show that the selected pattern family separates these graphs, then extend the argument to all CFI and high-symmetry families.

For Johnson actions, homomorphism counts of bounded-size pattern graphs on the position domain are invariant under the induced action, but a binary residual `A(S,T)` can encode arbitrary relations on the position set. Compressing only its bounded-size pattern counts leaves the same high-support orbit problem as the original GI instance.

## 8. Complete-coset lifting gap

Decision equality of a complete hom vector does not automatically return an isomorphism or the full automorphism group. A direct exact lifting routine is

```text
HomCosetByEnumeration(G,H):
    if HomSketch(G,n) != HomSketch(H,n):
        return EMPTY
    Answers <- empty coset union
    for every permutation pi of V(H):
        if for all u<v: E_G(u,v) = E_H(pi(u),pi(v)):
            add pi to Answers
    return ReduceCoset(Answers)
```

It is correct, but takes `n! n^2` checks. A sub-quadratic-log algorithm would need a compact hom-certificate that also supplies a path-independent full coset lift. This is stronger than simply separating isomorphism classes.

## 9. Exact missing theorem

The homomorphism route would close if one proved a deterministic procedure `CompressedHomCertificate` with all four properties.

1. It is invariant under simultaneous vertex permutation.
2. It has representation and construction cost `exp(o((log n)^2))`.
3. It separates every pair of nonisomorphic graphs.
4. It returns a complete source automorphism generating set and an exact isomorphism coset.

The finite complete hom vector proves that such a certificate exists in an uncompressed form. The low-support sketch proves the target budget but fails property 3 on CFI pairs. No step in this report supplies the missing compression theorem.

## References

- L. Lovász, “Operations with structures,” Acta Math. Acad. Sci. Hungar. 18 (1967), and the homomorphism characterization of finite graphs.
- J.-Y. Cai, M. Fürer, N. Immerman, “An optimal lower bound on the number of variables for graph identification,” Combinatorica 12 (1992).

