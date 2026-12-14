# Exact algebraic compression audit

## Scope and conclusion

This note tests adjacency moments, rooted homomorphism counts, commuting matrix
algebras, finite-group representations, and deterministic polynomial identity
testing. Every construction uses exact integer arithmetic. Two finite branches are
proved completely.

- Closed-walk moment profiles recover the isomorphism when every vertex has a
  distinct diagonal moment profile.
- Rooted homomorphism profiles recover the isomorphism when a bounded anchor
  tuple makes all vertex profiles distinct.

The second branch has a fixed-parameter version. For fixed pattern width `D` and
anchor length `q`, its bit running time is polynomial in the input size. Taking
`D` around `log n/(log log n)^2` stays within
`exp(o((log n)^2))` on the instances that satisfy the separation condition.

A separate sparse PIT lemma gives a polynomial hitting set for an orbit product
whose total degree is a fixed constant. This applies after a verified bounded
residual reduction. The orbit degree of a general asymmetric graph is `n!`, so
this lemma does not compress arbitrary orbits.

No general polynomial-time or sub-quadratic-log GI algorithm follows. The exact
obstructions are the following.

1. The centralizer of the adjacency matrix only records spectral multiplicities.
   Shrikhande and the `4 x 4` rook graph have isomorphic marked centralizers and
   are nonisomorphic.
2. A stabilizer character does not record orbit orientation. Two explicit
   asymmetric six-vertex graphs have the same regular `S_6` stabilizer
   representation and different degree sequences.
3. Truncating orbit moments to bounded degree gives counts of patterns with
   bounded support. CFI pairs agree on all such counts once the counting width
   is below the CFI parameter.
4. The complete homomorphism vector is exact, but patterns up to order `n` are
   `exp(Theta(n^2))` in number.

These statements isolate the missing theorem. A successful algebraic algorithm
would need a polynomial-size equivariant invariant that retains global CFI
parity and also recovers a permutation.

## 1. Exact notation

For a graph `G` on `[n]`, let `A_G` be its symmetric zero-one adjacency matrix.
The edge-vector encoding is

\[
 a_G\in\{0,1\}^{N},\qquad N=\binom n2,
\]

with one coordinate for each unordered pair. The group `S_n` acts by
permuting vertices and therefore by a permutation representation on edge
coordinates. The orbit is

\[
 \mathcal O_G=\{\pi\cdot a_G:\pi\in S_n\},
 \qquad
 |\mathcal O_G|=\frac{n!}{|\operatorname{Aut}(G)|}.
\]

An isomorphism is exactly equality of the two edge-vector orbits.

All moment and homomorphism values below are nonnegative integers. Counts are
performed directly over the integers, so floating-point eigenvalue comparisons
are never used.

## 2. Closed-walk moment branch

For `t >= 0`, define

\[
 \mu^G_t(v)=(A_G^t)_{vv}.
\]

The vector `mu_G(v) = (mu^G_0(v), ..., mu^G_{n-1}(v))` counts closed walks
of lengths below `n` rooted at `v`.

### Pseudocode

```text
MomentProfiles(G):
    n <- |V(G)|
    M <- I_n
    for t = 0,...,n-1:
        for v = 1,...,n:
            mu[v,t] <- M[v,v]
        M <- A_G * M
    return mu

MomentBranch(G,H):
    if |V(G)| != |V(H)|:
        return NO
    muG <- MomentProfiles(G)
    muH <- MomentProfiles(H)
    if the multisets {muG[v]} and {muH[w]} differ:
        return NO
    if some vector occurs twice in either multiset:
        return UNKNOWN
    define pi(v) as the unique w with muG[v] = muH[w]
    if A_G[v,u] = A_H[pi(v),pi(u)] for every u,v:
        return YES and pi
    return NO
```

### Correctness

If `phi:G -> H` is an isomorphism, then `A_H = P_phi A_G P_phi^T`. Hence
`A_H^t = P_phi A_G^t P_phi^T`, which gives

\[
 \mu^G_t(v)=\mu^H_t(\phi(v)).
\]

The multiset rejection is therefore sound. If all profiles are distinct in
both inputs, profile equality determines one and only one candidate `pi`. Every
isomorphism must preserve the profiles and therefore must equal `pi`. The final
adjacency check proves the positive branch. If that check fails, no
isomorphism can exist because any isomorphism would have been forced to equal
`pi`.

Distinct profiles also force the automorphism group to be trivial. An
automorphism preserves every closed-walk count and would have to fix every
vertex.

### Exact bit bound

For `t >= 1`, a walk count is at most `n^(t-1)`. Every entry of every matrix
used above therefore has `O(n log n)` bits. Since `A_G` is zero-one, each entry
of `M <- A_G M` is a sum of at most `n` existing entries. There are `n^2`
entries and `n` updates, giving `O(n^4)` additions of `O(n log n)`-bit integers.
With schoolbook addition this is `O(n^5 log n)` bit operations. The signature
comparison and adjacency check are lower order polynomial costs. Fraction-free
or fast integer arithmetic can improve the bound without changing the branch.

### Exact failure pair

The Shrikhande graph and the `4 x 4` rook graph are both vertex-transitive
strongly regular graphs with parameters `(16,6,2,2)`. They are nonisomorphic.
Vertex transitivity makes every diagonal entry of `A^t` constant within each
input. The shared strongly regular spectrum makes the constants equal between
these two inputs. Thus every vertex in both graphs receives the same moment
profile and `MomentBranch` returns `UNKNOWN`.

The same failure occurs for any pair of cospectral vertex-transitive graphs.

## 3. Rooted homomorphism branch

Closed walks are a narrow family of rooted homomorphism counts. A more general
finite branch uses all rooted patterns of bounded order.

Fix integers `D >= q+1` and `q >= 0`. Let `R(D,q)` contain one representative
of every simple graph `F` with at most `D` vertices and with ordered distinct
roots

\[
 r_1,\ldots,r_q,r_\star.
\]

Isomorphisms of rooted patterns preserve the root order. For a distinct anchor
tuple `s=(s_1,...,s_q)` in `G` and a query vertex `v`, define

\[
 h^G_{F,s}(v)=
 \left|\{f:V(F)\to V(G):
 f(r_i)=s_i,\ f(r_\star)=v,\
 xy\in E(F)\Rightarrow f(x)f(y)\in E(G)\}\right|.
\]

The profile is

\[
 \eta^G_{s}(v)=\big(h^G_{F,s}(v)\big)_{F\in R(D,q)}.
\]

### Pseudocode

```text
RootedHomProfiles(G,D,q):
    P <- canonical rooted pattern list R(D,q)
    T <- empty table
    for every ordered tuple s of q distinct vertices of G:
        for every vertex v of G:
            T[s,v] <- empty vector
            for F in P:
                T[s,v][F] <- exact rooted homomorphism count h^G_{F,s}(v)
    return T

RootedHomBranch(G,H,D,q):
    if |V(G)| != |V(H)|:
        return NO
    TG <- RootedHomProfiles(G,D,q)
    TH <- RootedHomProfiles(H,D,q)
    for every ordered distinct anchor tuple s in G:
        if some profile TG[s,v] occurs twice:
            continue
        for every ordered distinct anchor tuple t in H:
            if the profile multisets of TG[s,*] and TH[t,*] differ:
                continue
            define pi(v) as the unique w with TG[s,v] = TH[t,w]
            if pi preserves every adjacency bit:
                return YES and pi
    return UNKNOWN
```

A profile value is evaluated by enumerating the assignments to the non-root
vertices of `F`. The pattern list can use all labelled rooted patterns. Quotienting
by rooted isomorphism only reduces the work and is unnecessary for correctness.

### Correctness theorem

If `phi:G -> H` is an isomorphism, then for every anchor tuple `s`, every query
vertex `v`, and every rooted pattern `F`, composition by `phi` is a bijection
between the homomorphisms counted by `h^G_{F,s}(v)` and those counted by
`h^H_{F,phi(s)}(phi(v))`. Therefore

\[
 \eta^G_s(v)=\eta^H_{\phi(s)}(\phi(v)).
\]

Assume there is an anchor tuple `s` for which all profiles in `G` are distinct.
For `t=phi(s)`, the profiles in `H` are also distinct and the table defines
`pi=phi`. The adjacency check succeeds. Conversely, every map returned by the
algorithm passes the full adjacency test and is an isomorphism. The branch is
complete on exactly the promised separation condition.

### Complexity

The number of labelled rooted patterns is at most

\[
 |R(D,q)|\leq\sum_{r=q+1}^{D}r^{q+1}2^{\binom r2}
 =2^{O(D^2+q\log D)}.
\]

For one pattern of order `r`, one anchor tuple, and one query vertex, brute force
uses at most `n^(r-q-1)` assignments. Computing all profiles for all anchor
and query tuples costs

\[
 2^{O(D^2+q\log D)} n^{D}\operatorname{poly}(D)
\]

arithmetic operations per graph. Comparing every pair of anchor tuples and
checking the candidate maps costs at most

\[
 2^{O(D^2+q\log D)} n^{2q+2}\operatorname{poly}(D)
\]

additional operations. Each count is at most `n^D`, so it has `O(D log n)` bits.
A direct deterministic bit bound is

\[
 2^{O(D^2+q\log D)}
 n^{\max(D,2q+2)}
 \operatorname{poly}(D,\log n).
\]

For fixed `D,q` this is polynomial in `n`. Taking
`D = ceil(log(n+2)/(log log(n+3))^2)` and fixed `q` gives
`exp(o((log n)^2))` time on the branch. The branch condition remains the
unresolved global issue.

### Why a fixed anchor length cannot be complete

Let `R` be any nonempty fixed graph and let `G_m` be the disjoint union of `m`
copies of `R`. An anchor tuple of length `q` meets at most `q` copies. If
`m>q`, two untouched copies remain. Every rooted homomorphism profile relative
to the anchors is identical for corresponding vertices in those two copies,
regardless of the value of `D`. Thus no fixed `q` branch can guarantee profile
separation on all graphs. The same example gives base size growing with `m`.
CFI families supply connected high-symmetry obstructions for bounded-width
versions of the branch.

Closed-walk profiles are obtained by retaining only rooted path patterns. The
rooted homomorphism branch therefore strictly contains the moment branch as a
special case.

## 4. Complete homomorphism certificate and its cost

For completeness, define

\[
 C_G(F)=\operatorname{hom}(F,G)
\]

for every simple graph `F` with at most `n` vertices. The following procedure is
exact.

```text
CompleteHomVector(G):
    n <- |V(G)|
    C <- empty table
    for r = 0,...,n:
        for every labelled simple graph F on [r]:
            C[F] <- HomCount(F,G)
    return C

CompleteHomGI(G,H):
    if |V(G)| != |V(H)|:
        return NO
    return YES exactly when CompleteHomVector(G) = CompleteHomVector(H)
```

To prove completeness, use Möbius inversion on the partition lattice of
`V(F)` to recover injective homomorphism counts from homomorphism counts of
quotients of `F`. Inclusion-exclusion over the nonedges of `F` then recovers
the number of induced copies of `F`. If the vectors of two `n`-vertex graphs
agree, choose `F=G`. The induced-copy count of `G` in `G` is positive. Equality
forces an induced copy of `G` on all `n` vertices of `H`, which is an
isomorphism.

There are

\[
 \sum_{r=0}^{n}2^{\binom r2}=2^{\Theta(n^2)}
\]

labelled patterns. A direct count for order `r` costs `n^r r^{O(1)}` and has
`O(r log n)`-bit output. The complete certificate therefore has deterministic
bit cost `2^{Theta(n^2)}` up to polynomial factors. Restricting to connected
patterns reduces the bookkeeping but leaves `2^{Theta(n^2)}` patterns.

For a pattern with `r` vertices, the homomorphism count is definable using `r`
counting variables. Hence a pair of CFI graphs that is equivalent in counting
logic with `k` variables has equal homomorphism counts for every pattern of
order at most `k`. The CFI lower bound supplies pairs with `k` growing with the
input size. A bounded or logarithmic pattern list cannot be promoted to a
complete theorem through homomorphism counts alone.

## 5. Centralizers and commuting matrix moments

The centralizer of `A` is

\[
 \operatorname{Cent}(A)=\{X\in M_n(\mathbb Q): XA=AX\}.
\]

It is computable by solving `n^2` linear equations in `n^2` unknowns. The
centralizer is a marked algebra under matrix addition and multiplication.

### Spectral obstruction

Suppose `A` and `B` are real symmetric and have the same eigenvalues with the
same multiplicities. Choose an orthogonal matrix `U` that maps each eigenspace
of `A` onto the corresponding eigenspace of `B`. Then

\[
 B=UAU^{\mathsf T},
 \qquad
 X\longmapsto UXU^{\mathsf T}
\]

is a `*`-algebra isomorphism

\[
 (\operatorname{Cent}(A),A)\cong
 (\operatorname{Cent}(B),B).
\]

It preserves products, transpose, traces of words, and the marked adjacency
operator. The map `U` need not be a permutation matrix.

The Shrikhande and `4 x 4` rook graphs have the same spectrum
`6^1, 2^6, (-2)^9` and are nonisomorphic. Their centralizers and every
basis-independent commuting-moment test therefore agree. Both graphs are
connected and 6-regular. The top eigenspace is spanned by the all-ones vector,
so `U` can be chosen to fix that vector. Consequently the same argument also
preserves `J=11^T`. Adding `J` to the marked centralizer does not repair the
collision.

The coherent algebra generated with Schur product contains more information
than the centralizer. For these two graphs it is still the rank-three algebra
spanned by `I`, `A`, and `J-I-A`, with the same intersection numbers, so the
marked coherent-algebra test also collides.

## 6. Representation compression and a concrete stabilizer collision

The permutation representation of `S_n` on the orbit of `G` is

\[
 \mathbb C[\mathcal O_G]
 \cong \operatorname{Ind}_{\operatorname{Aut}(G)}^{S_n}1.
\]

A character-only compression records the stabilizer subgroup only through its
induced character. In particular, every asymmetric graph has trivial
stabilizer and gives the regular character of `S_n`.

Here are two explicit seven-edge graphs on six vertices. Their edge sets are

\[
\begin{aligned}
E_1={}&\{03,15,24,25,34,35,45\},\\
E_2={}&\{02,04,15,25,34,35,45\}.
\end{aligned}
\]

The degree sequences are respectively

\[
(1,1,2,3,3,4)\quad\text{and}\quad(1,2,2,2,3,4),
\]

so they are nonisomorphic. Both automorphism groups are trivial. This can be
checked directly from the degree classes. In the first graph, the two
degree-one vertices have neighbors of different degrees, the degree-two and
degree-four vertices are unique, and the two degree-three vertices have
neighbors with different degree multisets. In the second graph, the unique
degree-one, degree-three, and degree-four vertices are fixed, and the three
degree-two vertices have neighbor-degree pairs `{2,3}`, `{2,4}`, and `{3,4}`.
Thus the two orbit permutation representations are both the regular
representation even though the graphs are nonisomorphic.

A representation carrying the marked vector `a_G` can retain orientation, but
its Fourier coefficients are orbit sums of the form

\[
 \sum_{\pi\in S_n}\rho(\pi)f(\pi\cdot a_G).
\]

For an asymmetric graph this sum has `n!` terms. Compressing the coefficients
without losing the marked orbit is precisely the missing invariant theorem.

## 7. Orbit product and deterministic PIT

The following polynomial is a complete invariant before compression. Let
`x=(x_e)_{e\in\binom{[n]}2}` and define

\[
 Q_G(z,x)=\prod_{b\in\mathcal O_G}
       \left(z-\langle b,x\rangle\right).
\]

If `G` and `H` are isomorphic, their orbit sets are equal and therefore
`Q_G=Q_H`. Conversely, equality of the two monic polynomials in `z` implies
equality of none of their linear factors in the UFD
`\mathbb Z[x][z]`. The multisets of linear forms `\langle b,x\rangle` are
therefore equal. Distinct edge vectors give distinct linear forms, so the edge
orbits are equal and the graphs are isomorphic.

For an asymmetric graph, `deg_z Q_G=n!`. The coefficients already have
factorial-sized bit length in the worst case. Generic black-box PIT has the
following exact degree bounds.

- Restricting to a univariate line gives a polynomial of degree at most
  `max(|O_G|,|O_H|)`. When the restriction is nonzero, degree-only
  interpolation uses that many plus one points. A line on which the
  difference vanishes identically gives no certificate, so a deterministic
  method also needs a hitting set of separating lines.
- A total-degree `D` polynomial in `N+1` variables has the generic grid hitting
  set `{0,...,D}^{N+1}`, with `(D+1)^(N+1)` points. Kronecker substitution has
  degree at most `(D+1)^(N+1)-1`.

For the orbit product, `N=Theta(n^2)` and `D` can be `n!`. These bounds explain
why a generic deterministic PIT argument does not compress the orbit.

### Sparse PIT lemma

Let `p` be a nonzero polynomial of total degree at most a fixed integer `r` in
`M` variables over a characteristic-zero field. Define

\[
 H_{M,r}=\{y\in\{0,1,\ldots,r\}^{M}:
       |\operatorname{supp}(y)|\le r\}.
\]

Then `H_{M,r}` is a deterministic hitting set. To prove this, choose any
nonzero monomial of `p` and let `S` be its variable support. After setting all
variables outside `S` to zero, the restricted polynomial remains nonzero.
Its degree in every variable is at most `r`, so the grid `{0,...,r}^S` contains
a nonzero evaluation. That evaluation belongs to `H_{M,r}`.

The hitting set size satisfies

\[
 |H_{M,r}|=\sum_{s=0}^{r}\binom Ms(r+1)^s
 =O_r(M^r).
\]

This gives the following exact finite branch.

```text
SmallOrbitPIT(G,H,r,orbit_lists):
    # orbit_lists contain distinct edge vectors for G and H
    if either list has more than r vectors:
        return UNKNOWN
    form QG(z,x) = product over b in orbit_lists[G] of (z - <b,x>)
    form QH(z,x) analogously
    for y in H_{N+1,r}:
        if QG(y) != QH(y):
            return NO
    return YES
```

If the supplied lists are exactly the two orbit sets and both have size at most
`r`, the branch is complete. Every evaluation uses at most `r` factors, and
`|<b,x>| <= rN` on the hitting set, so the values have `O(r log(rN))` bits.
The bit cost is

\[
 O_r\big(N^r\,rN\,\operatorname{polylog}(N)\big)
\]

for fixed `r`, plus the cost of constructing the supplied orbit lists.

A checkable GI application uses a residual reduction first. If an exact
algebraic partition has at most `m` vertices in non-singleton cells, enumerate
only the `m!` permutations on those residual vertices and form the residual
orbit lists. For fixed `m`, `SmallOrbitPIT` is polynomial and avoids any
enumeration of the full `n!` orbit. The branch is a finite-residual theorem.
It supplies no bound when `m` grows with `n`.

### Low-degree orbit moments are bounded-support counts

For an edge-weight vector `c` and integer `k`, use the multiplicity-weighted
orbit moment

\[
 \widetilde M_{G,k}(c)=\sum_{\pi\in S_n}
       \langle \pi\cdot a_G,c\rangle^k.
\]

These are the moments of the product in which every distinct orbit vector is
repeated `|Aut(G)|` times. The repeated-factor product remains a complete
invariant because isomorphic graphs have the same automorphism-group order,
and equality of the repeated multisets implies equality of the underlying
orbits.

Expand the `k`th power. Each term is indexed by an ordered list of `k` edge
coordinates. The union of their endpoints has at most `2k` vertices. Summing
over permutations counts those that send all edges in the list to edges of `G`.
If `F` is the resulting edge pattern, this sum is an injective homomorphism
count from `F` multiplied by `(n-|V(F)|)!`. Injective counts are obtained from
ordinary homomorphism counts by partition-lattice inversion. No automorphism
normalization is needed for this multiplicity-weighted version.

Thus all degree-`k` orbit moments with `k <= r` are determined by homomorphism
counts of patterns with at most `2r` vertices. CFI pairs that agree in counting
logic with enough variables agree on these moments. A PIT proof that retains
only bounded-degree orbit moments therefore inherits the bounded-support CFI
obstruction.

### Residual-PIT branch with an explicit partition

The preceding `SmallOrbitPIT` routine accepts orbit lists as input. The lists can
be constructed in a bounded residual branch without touching the remaining
`n!` permutations. Use the closed-walk profile partition as follows.

```text
ResidualOrbitPIT(G,H,m0):
    if |V(G)| != |V(H)|:
        return NO
    compute moment profiles muG and muH
    if their profile multiplicity multisets differ:
        return NO
    RG <- union of the non-singleton moment classes in G
    RH <- union of the non-singleton moment classes in H
    if |RG| != |RH|:
        return NO
    m <- |RG|
    if m > m0:
        return UNKNOWN

    choose one common coordinate label for every singleton profile class
    enumerate RG and RH as 1,...,m in arbitrary orders
    for every sigma in S_m:
        fG_sigma maps each singleton to its common label
                      and the i-th residual vertex of G to label sigma(i)
        fH_sigma maps each singleton to its common label
                      and the i-th residual vertex of H to label sigma(i)
        store the edge vector of fG_sigma(G) and its relabelling map
        store the edge vector of fH_sigma(H) and its relabelling map
    remove duplicate vectors from both stores
    run SmallOrbitPIT on the two stored sets with r = m!
    if PIT says NO:
        return NO
    find an equal stored edge vector and return the corresponding map
```

If an isomorphism exists, every singleton moment class is mapped to the same
class and its image is forced. The residual part is some permutation `sigma`.
Composing with all residual permutations makes the two stored orbit sets equal.
If the stored sets have a common vector, the associated map is an explicit
isomorphism. The sparse hitting set proves that equality of the evaluated orbit
products is equivalent to equality of the stored sets.

The branch performs at most `m!` residual relabellings and `O_r(N^r)` PIT
points with `r=m!`. Its direct bit bound for fixed `m0` is

\[
 O\!\left((m_0!+1)^{m_0!+3}N^{m_0!}\operatorname{poly}(n)\right)
\]

up to the moment-profile cost `O(n^5 log n)`. The displayed factorial is a
constant once `m0` is fixed. The branch is useful as an exact finite residual
certificate. Its exponent grows rapidly with the residual size.

## 8. Exact arithmetic and finite fields

The moment and homomorphism branches use nonnegative integers and have explicit
bit bounds above. The centralizer can be computed by fraction-free Gaussian
elimination on `n^2` linear equations. Hadamard bounds keep intermediate
numerator and denominator lengths polynomial in `n` for this input matrix.

A finite-field implementation must avoid accidental collisions. If all values
have at most `B` bits, compute modulo enough deterministic primes whose product
exceeds `2^B`, then reconstruct by the Chinese remainder theorem. For the
small-residual PIT branch, `B=O(r log n)`. For the full orbit product,
coefficients can have `Theta(n!)`-scale bit length, and Chinese remaindering
preserves the factorial cost.

## 9. Missing theorem

A complete algebraic route would need a constructive polynomial-size family of
invariants with all of the following properties.

1. The family is invariant under vertex relabelling.
2. It separates every pair of graph orbits, including the strongly regular and
   CFI families.
3. Its evaluations have polynomial bit length and deterministic construction
   time.
4. A pinned version recovers an isomorphism and a complete automorphism coset.

Adjacency centralizers, bounded rooted homomorphisms, character-only data, and
bounded-degree PIT each fail one of these conditions for the explicit reasons
above. The sparse PIT lemma and the two profile branches are exact finite tools
that can be integrated whenever an independent reduction supplies bounded
residual size or a separating anchor tuple.

## References

- L. Lovasz, `Operations with structures`, Acta Math. Acad. Sci. Hungar. 18
  (1967), for homomorphism invariants.
- J.-Y. Cai, M. Furer, N. Immerman, `An optimal lower bound on the number of
  variables for graph identification`, Combinatorica 12 (1992), for CFI width
  lower bounds.
- The Shrikhande graph and the `4 x 4` rook graph are the standard nonisomorphic
  strongly regular pair with parameters `(16,6,2,2)`.
