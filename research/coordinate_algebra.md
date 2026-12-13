# Coordinate-algebra encoding and its exact failure mode

## Scope

This note audits a different algebraic route.  A graph is encoded as the
coordinate algebra `D_n = F^n` together with the adjacency operator.  The
encoding is exact and gives a polynomial-time algorithm on the branch where
the generated algebra separates vertices.  It does not yield a general GI
algorithm because regular and CFI-type instances can leave the generated
algebra of dimension one or bounded dimension.

Throughout, `F=Q` may be replaced by a sufficiently large finite prime field
when rank computations are implemented by modular arithmetic.  The input is
a simple graph with adjacency matrix `A`.

## Exact encoding theorem

Let `D_n=F^n` with coordinatewise product `x*y`, unit `1`, and let
`L_A(x)=Ax`.  Every `F`-algebra automorphism of `D_n` permutes its primitive
idempotents `e_i`, hence is a permutation matrix.  Therefore for two graphs
`G,H` with matrices `A,B`,

```
G ~= H  iff  there is an F-algebra isomorphism phi:D_n -> D_n
          with phi L_A = L_B phi.
```

Indeed, an isomorphism `phi` sends each `e_i` to `e_{pi(i)}`.  The
intertwining identity on basis vectors is exactly
`B=P_pi A P_pi^{-1}`.  Conversely a graph isomorphism gives this algebra
isomorphism.  Thus the encoding preserves the full general problem without a
promise.

## A fully specified coordinate-separation algorithm

The following procedure computes the smallest unital coordinatewise algebra
that is invariant under `A` and contains the constant vector.  `Basis` is
ordinary exact linear-algebra basis maintenance.

```
GeneratedAlgebra(A):
    B <- Basis({1})
    repeat
        old <- B
        C <- old union {A*u : u in old}
        for u in old:
            for v in old:
                C <- C union {u*v}        # coordinatewise product
        B <- Basis(C)
    until span(B) = span(old)
    return B

CoordinateSeparation(A,B):
    U <- GeneratedAlgebra(A)
    V <- GeneratedAlgebra(B)
    if dim(U) != dim(V): return NONISOMORPHIC
    choose bases f_1,...,f_d of U and g_1,...,g_d of V
    sigA(i) <- (f_1(i),...,f_d(i)) for i=1..n
    sigB(j) <- (g_1(j),...,g_d(j)) for j=1..n
    if the multisets of signatures differ: return NONISOMORPHIC
    if every signature occurs once in both graphs:
        pi <- map the unique equal signature in B to the equal signature in A
        if B[pi(i),pi(j)] = A[i,j] for every i,j: return ISOMORPHIC, pi
        else return NONISOMORPHIC
    return UNRESOLVED
```

The loop terminates after at most `n` strict dimension increases.  At a fixed
iteration it creates at most `d+d^2` vectors with `d<=n`, so exact Gaussian
elimination gives a polynomial number of arithmetic operations.  Entries in
the construction have polynomial bit length.  A product of at most `n`
integer vectors whose entries are bounded by `n^{O(n)}` has `O(n^2 log n)`
bits, and fraction-free elimination has polynomial bit complexity.  Thus the
procedure is deterministic polynomial time.

## Correctness on the separating branch

The returned space `U` is the least subspace containing `1` and closed under
`A` and coordinatewise product.  Consequently a graph isomorphism `P`
maps `U_A` onto `U_B` and maps the multiset of coordinate signatures exactly.
If all signatures are distinct, equality of signatures forces a unique
permutation `pi`.  The final adjacency check then proves that the reported
map is an isomorphism.  If the dimensions or signature multisets differ,
the intertwining property shows that no graph isomorphism exists.

The dimension-one failure is genuine.  If `G` is `d`-regular, then
`A*1=d*1`; induction shows `GeneratedAlgebra(A)=span{1}`.  Hence every pair
of `d`-regular graphs reaches `UNRESOLVED`, including nonisomorphic strongly
regular pairs with identical parameters.  For example the Shrikhande graph
and the 4-by-4 rook graph both have parameters `(16,6,2,2)` and are
nonisomorphic.  Their ordinary coordinate algebra branch cannot separate
any vertices.

## Why adding finitely many tensor coordinates is still insufficient

One can replace `D_n` by `D_n^{\otimes k}` and close under the analogous
coordinatewise operations and contractions.  The resulting construction is
an algebraic form of `k`-dimensional Weisfeiler--Leman refinement.  A
deterministic algorithm with fixed `k` has polynomial state size but is not
complete.  Cai--Furer--Immerman families give, for every fixed `k`, pairs of
nonisomorphic graphs indistinguishable by `k`-WL.  Letting `k` grow with the
instance restores completeness only after a dimension linear in the CFI
parameter in the worst case, and the `n^k` tensor state then exceeds both
`exp(o((log n)^2))` and polynomial time.

This is an obstruction to the tensor lift of the route, not a proof that all
possible algebraic invariants fail.  A successful general algorithm would
need a polynomial-size, equivariant certificate that also resolves these
high-dimensional CFI pairs, or a new way to quotient the residual
permutation action without enumerating `n^k` coordinates.

## Minimal missing theorem

To turn this route into the requested general algorithm one would need a
constructive theorem of the following form.

> Given `(D_n,L_A)`, construct in deterministic `exp(o((log n)^2))` time a
> polynomial-size family of tensors whose joint stabilizer in `S_n` is
> exactly `Aut(A)`, and whose orbit equality decides equivalence of two
> inputs.

The theorem must include vertex recovery or a complete residual group
algorithm, work on regular, strongly regular, Johnson, and CFI instances, and
provide a bit-complexity bound.  No proof of this statement was found.  The
coordinate-separation algorithm above is therefore recorded as a rigorous
partial algorithm and an exact reduction, not as a solution of general GI.

