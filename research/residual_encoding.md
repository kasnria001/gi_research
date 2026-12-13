# Pair-domain residuals and balanced encoding

## Purpose

The balanced incidence construction for a `q`-uniform unary relation is useful inside inherited decomposition, but its application must distinguish a unary string on a pair domain from a binary relation on a Johnson domain. This note gives the exact reduction for pair-domain strings, proves the coset lifting property, and identifies the remaining complexity gap.

The result is a valid compression of an internal representation. It does not by itself give an `exp(o((log n)^2))` algorithm for general graph isomorphism.

## 1. Pair-domain input

Let `A` and `B` be disjoint colored copies of a finite atom set `V`, with `|V|=m`. A pair-domain block is one of

- `Omega = A x B`, with ordered pairs `(u,v)`, or
- `Omega = {{u,v}: u,v in V, u != v}`, with unordered pairs.

A unary residual is a bit string `x:Omega -> {0,1}`. A group `G <= Sym(V)` acts diagonally. In the ordered case `g·(u,v)=(g(u),g(v))`, and in the unordered case it acts on two-subsets. The exact target problem is

`C(x,y) = {g in G : x(g^{-1}·omega)=y(omega) for every omega in Omega}`.

The input relation may carry finitely many colors. Replace the bit labels below by the finite common color alphabet.

## 2. Exact encoder for ordered pairs

Use two atom colors `L` and `R`. For each `u in V`, create `l_u` and `r_u`. Add a matching edge `l_u r_u`. For each pair `(u,v)` with residual color `c`, create a pair vertex `p_{u,v,c}` and attach it to `l_u` and `r_v`. A pair vertex is unnecessary when the residual alphabet is binary and one uses an edge `l_u r_v` for the `1` color, but the explicit pair vertex keeps all colors and empty pairs uniform.

```text
EncodeOrderedPairBits(V, x):
    create colored vertices L = {l_u : u in V}
    create colored vertices R = {r_u : u in V}
    add l_u--r_u for every u
    for (u,v) in V x V with x[u,v] = 1:
        add a color-1 edge l_u--r_v
    return K_x
```

Use a third edge color for matching edges. Standard constant-size subdivision gadgets remove edge colors with linear size overhead.

### Correctness

A color-preserving isomorphism `Phi:K_x -> K_y` preserving `L` and `R` maps the matching to itself. Therefore there is one permutation `pi` with `Phi(l_u)=l_{pi(u)}` and `Phi(r_u)=r_{pi(u)}`. Residual edges then give `x(u,v)=y(pi(u),pi(v))`. Conversely every such `pi` gives an isomorphism. For unordered pairs, encode both orientations or use a symmetric edge relation. Matching preservation gives the same conclusion.

### Full coset lifting

If an exact colored GI routine returns a representative and generators of the source automorphism group of `K_x`, restrict each returned permutation to `L` and read its action on matched indices. The representative restriction and these generators give exactly `C(x,y)`. A decision procedure or one representative is insufficient when callers must preserve complete cosets and kernel lifts.

## 3. What this does to `DegreeString`

In `CellChain`, a pair block consists of physical vertex pairs and `x[u,v]` is the adjacency bit of the original graph. The encoder replaces a string on `|Omega|=Theta(m^2)` coordinates by a matched bipartite graph on `2m` atom vertices with `O(m^2)` relation edges. The diagonal group action is preserved exactly through the matching.

This removes an artificial blow-up caused by treating pair coordinates as independent positions. It does not give a new general solver because every graph `G` reduces to this structure at linear vertex size.

```text
OriginalToMatched(G):
    create L and R copies of V(G)
    add matching edges l_v--r_v
    for every edge {u,v} of G:
        add residual edges l_u--r_v and l_v--r_u
    return the colored matched bipartite graph
```

For all simple graphs `G,H`, `G isomorphic to H` iff `OriginalToMatched(G)` isomorphic to `OriginalToMatched(H)`, and full automorphism groups restrict isomorphically. Thus a sub-quadratic-log solver for these matched structures would already solve general GI with the same asymptotic vertex parameter. The encoder is an exact reformulation, not a complexity theorem.

## 4. Johnson and primitive actions

Suppose the position domain is `Omega_t = binom([m],t)`, with `N=binom(m,t)` positions.

- A unary residual `x(S)` is a `t`-uniform hypergraph. Balanced incidence encoding can reduce its materialized coordinate count to approximately `m^{ceil(t/2)}`.
- A binary residual `A(S,T)` is a relation on two `t`-subsets. An ordered pair `(S,T)` is naturally a `2t`-uniform hyperedge on two colored copies of `[m]`. Applying balanced incidence with `q=2t` has about `m^t` auxiliary coordinates, which is `N^{1+o(1)}` for fixed `t`, not a strict reduction below the active position domain.

The distinction is essential. The `q=1` case of balanced unary encoding is only an atom color and is easy. The hard relation in a Johnson primitive section is the binary relation `A(S,T)`, whose natural hyperedge arity is `2t`. Calling this a `q=1` obstruction is imprecise.

For `t=2`, an arbitrary binary relation on the `Theta(m^2)` positions has `Theta(m^4)` independent bits. A fixed-alphabet graph with `o(m^2)` vertices cannot encode all such relations without loss. The balanced `q=4` construction has `Theta(m^2)` vertices, matching this information scale. It does not create the strict shrink needed for a sub-quasipolynomial recurrence.

For product actions, use separate atom copies for each factor. For diagonal actions, matching gadgets enforce the common permutation. In either case, binary residuals preserve their full arity. Product, diagonal, or multi-level Johnson structure does not lower `2t` to `t` unless an additional factorization theorem is proved.

## 5. Conditional batch interface

```text
PairResidualCoset(G, x, y, pair_type):
    if pair_type = ORDERED:
        Kx <- EncodeOrderedPairBits(V, x)
        Ky <- EncodeOrderedPairBits(V, y)
    else:
        Kx <- EncodeUnorderedPairBits(V, x)
        Ky <- EncodeUnorderedPairBits(V, y)
    C <- ExactColoredGICoset(Kx, Ky)
    if C = EMPTY: return EMPTY
    return RestrictMatchedCoset(C, G)
```

The procedure is correct assuming `ExactColoredGICoset` returns a complete coset. Its runtime is polynomial in the relation table plus the runtime of the exact GI routine on `O(m)` vertices. This is a valid batch reduction and can lower constants in existing `DegreeString` accounting.

To turn it into an `exp(o((log n)^2))` algorithm one still needs a new theorem for the structured matched graphs. Calling the existing general routine recursively gives the same open problem because `OriginalToMatched` is a linear-size, equivalence-preserving reduction from arbitrary GI.

## 6. Remaining gaps

A complete route would have to prove at least one of the following.

1. A direct sub-quadratic-log exact solver for matched bipartite graphs with synchronized matching and arbitrary residual edges, together with complete automorphism generators.
2. A factorization theorem showing every large primitive binary residual is determined by a polynomial-size collection of unary Johnson relations, while preserving all cosets. General graphs and CFI lifts show that fixed-order local projections cannot serve as such a theorem.
3. A path-independent complete-coset normal form that merges all residual branches without materializing the arbitrary binary relation.

None of these statements is currently proved here. This note records a precise internal compression and its exact boundary rather than claiming a general GI algorithm.
