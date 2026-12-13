# Max-strength non-abelian transfer audit

## Scope

This report tests whether a non-abelian quotient such as

\[
Q=\operatorname{Sym}(m)\quad\text{or}\quad Q=\operatorname{Alt}(m)
\]

can be handled by a representation-theoretic transfer theorem with deterministic bit complexity

\[
\exp\!\left(o((\log n)^2)\right).
\]

The required output is a complete coset, including a representative and generators for the source stabilizer. A decision bit or one witness is insufficient for the surrounding inherited decomposition.

The report gives a bounded-support transfer procedure, proves its soundness and cost, and isolates why the non-abelian quotient remains unresolved.

## 1. Exact residual problem

Let `Q` act on a finite position set `Omega`. Given two colored relations `x,y` on `Omega`, define

\[
\operatorname{Coset}_Q(x,y)=\{q\in Q:q\cdot x=y\}.
\]

For the natural action of `Sym(m)` on `Omega=[m]`, let `x` be the adjacency matrix of an arbitrary simple graph. Then

\[
\operatorname{Coset}_{\operatorname{Sym}(m)}(x,y)
\]

is exactly the complete graph-isomorphism coset. Thus a transfer theorem for arbitrary `x` must cover the original problem as a special case.

For an extension

\[
1\longrightarrow K\longrightarrow H\stackrel{\pi}{\longrightarrow} Q\longrightarrow1,
\]

an exact quotient transfer must return all quotient elements satisfying the relation and lift the complete kernel cosets. A quotient representative without its kernel and stabilizer data cannot be composed safely with later calls.

## 2. Bounded Young-transfer candidate

For `r>=0`, let `T_r=F_p^{[m]^r}` be the permutation module on ordered `r`-tuples. Young symmetrizers, tensor contractions, and coordinate identifications give explicit representation blocks of `Q` inside

\[
\bigoplus_{r\le D} T_r.
\]

The following procedure computes a finite block certificate. Every template is represented by a DAG, so repeated products are shared.

```text
BoundedYoungTransfer(x, D, p):
    Blocks <- empty list
    for r = 0,...,D:
        for each partition lambda of r:
            Y <- YoungProjector(lambda, m, p)
            for each admissible support pattern P on at most r positions:
                U <- BuildOrbitSymmetrizedTensor(x, P, Y)
                append (lambda, P, rank_Fp(U), trace(U), determinant_data(U))
                    to Blocks
    return CanonicalSort(Blocks)

NonabelianTransferCandidate(x, y, Q, D, p):
    Cx <- BoundedYoungTransfer(x, D, p)
    Cy <- BoundedYoungTransfer(y, D, p)
    if Cx != Cy:
        return EMPTY
    return UNRESOLVED
```

`BuildOrbitSymmetrizedTensor` sums over the coordinate permutations that are explicit in the support pattern. It never enumerates all elements of `Q`. The candidate is deliberately marked `UNRESOLVED` after equal certificates. A mathematically valid completion would need a procedure `CompleteLift` that returns the exact quotient coset from equal blocks.

## 3. Soundness of the bounded transfer

If `y=q_0\cdot x`, every permutation matrix induced by `q_0` simultaneously relabels the tensor rows and columns. For every explicitly represented block `U_x`, the corresponding block for `y` has the form

\[
U_y=P_{row}U_xP_{col}^{-1}.
\]

Therefore rank, nullity, trace, determinant, and every DAG-computed contraction agree. The sorted certificate cannot reject an isomorphic pair.

If a certificate differs, the pair is certainly non-isomorphic for this certificate family. Equal certificates do not imply isomorphism without a completeness theorem.

## 4. Complexity of the bounded transfer

Take

\[
D=\left\lceil\frac{\log(n+2)}{(\log\log(n+3))^2}\right\rceil.
\]

There are at most `n^{O(D)}` support tuples. The number of partition and support templates is `exp(O(D log D))`, which is absorbed by `n^{O(D)}`. Matrix construction and modular elimination use `n^{O(D)}` field operations. A deterministic prime list of polynomial size adds only a polynomial factor.

Hence the explicitly represented bounded transfer runs in

\[
\exp\!\left(O\!\left(\frac{(\log n)^2}{(\log\log n)^2}\right)\right)
\]

bit operations, assuming arithmetic circuits are expanded as DAGs and no unspecified family of all representations is invoked.

This is a genuine budget bound for the candidate certificate. It is not a bound for `CompleteLift`.

## 5. Why non-abelian cohomology does not close the quotient

Cohomology gives a polynomial solver when the residual is an explicit module cocycle. For a `Q`-module `M`, a 1-cocycle satisfies

\[
z(ab)=z(a)+a\cdot z(b).
\]

Schreier relations and linear algebra can compute the affine solution space and then lift through a normal kernel. This covers the binary CFI cloud branch after the cloud coordinates and the parity module have already been identified.

An arbitrary graph relation is not such a cocycle. For `Q=Sym(m)` acting on vertices, `x` is an arbitrary symmetric zero-one matrix. The orbit equation is

\[
x_{ij}=y_{q(i)q(j)}\quad\text{for all }i,j,
\]

which contains products of permutation indicators and all-different constraints. Writing one indicator for every image coordinate creates a system with `m^2` relation constraints and a permutation polytope of exponential extension complexity in general. The relation is a stabilizer condition, not a cocycle identity.

The formal identity `x-q\cdot x` is always a coboundary, but solving `q\cdot y=x` still requires finding the unknown permutation `q`. Thus a cohomology label for the difference does not remove the non-abelian orbit search.

## 6. Character and Fourier transfer

The full group-algebra Fourier transform of `Q` has one block for every irreducible representation. For `Sym(m)`, the number of irreducibles is the partition number

\[
p(m)=\exp(\Theta(\sqrt m)).
\]

When `m` is the active graph order, this is much larger than `\exp(o((\log m)^2))`. Avoiding all irreducibles requires a compressed block family.

A bounded partition family can be evaluated through bounded tensor powers and has the complexity in Section 4. Its matrix coefficients depend on bounded-support orbit data. The CFI finite-variable construction gives non-isomorphic pairs that agree on every such bounded-support family once the base graph is sufficiently large. This statement concerns the explicitly bounded-support construction. It does not claim that every possible rank logic or every future representation family fails.

A complete Fourier certificate can be written as the orbit object

\[
\mathcal O_x(Z)=\sum_{q\in Q}Z^{\operatorname{vec}(q\cdot x)}.
\]

Equality of orbit objects is exactly orbit equivalence, and stabilizer extraction gives the complete coset. For `Q=Sym(m)` its direct construction costs at least `m!` terms on suitable inputs. A compressed arithmetic circuit for this object with a separation and lifting proof is precisely the missing theorem.

## 7. Canonical basis and multiplicity obstruction

Suppose a representation block contains a repeated irreducible module. Linear algebra computes its isomorphism type and the centralizer algebra, but a basis inside the multiplicity space is not canonically selected under all vertex permutations. Choosing a basis by row reduction depends on the input numbering. Taking the orbit of all choices restores up to `m!` alternatives.

A canonical basis selector satisfying

\[
\mathcal B(Px)=P\mathcal B(x)
\]

for every vertex permutation `P` would already be a canonical-labeling mechanism for the quotient action. If it returned all stabilizer generators and ran in the target budget, it would solve the original GI instance `Q=Sym(m), Omega=[m]`.

This is an equivalence of tasks, not a complexity lower bound. It explains why centralizer computations alone cannot be used as an unproved `CompleteLift` oracle.

## 8. Exact conditional transfer theorem

Assume there is a family `CompleteNonabelianTransfer_D` with the following properties for every active quotient of degree `m`.

1. It takes the explicit quotient generators and the two residual relations.
2. It returns `EMPTY` or a representative and complete source stabilizer generators.
3. Its output is exact for every input, including `Q=Sym(m)` acting on vertices.
4. Its deterministic bit complexity is `exp(o((log m)^2))`.
5. Its child quotient calls have log-size at most a fixed fraction of the parent, or their total weighted cost satisfies the same subquadratic bound.

Replacing the unresolved non-abelian branch in the inherited decomposition by this interface yields an exact general GI algorithm with the same `exp(o((log n)^2))` bound. Correctness follows by quotient coset decomposition and exact kernel lifting. The complexity follows by summing the subquadratic local costs over the strictly shrinking child states.

Property 3 contains the original general graph-isomorphism problem. Therefore this theorem is a transfer interface, not a solution.

## 9. Conclusion

The non-abelian quotient can be handled in polynomial time for explicit affine or nilpotent module residuals. Bounded Young blocks and character data can be computed within the requested subquadratic-log budget, but they are not complete. Full Fourier/Reynolds certificates are complete only at factorial scale. The missing statement is a deterministic compact complete non-abelian orbit certificate with full coset lifting. No such theorem was proved in this route.
