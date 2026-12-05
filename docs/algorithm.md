# Complete algorithm

**Input.** Two finite simple undirected graphs $X,Y$, each with explicit independent adjacency bits. Optional data consist of jointly named vertex colors and a partial bijection of prescribed pairs. A vertex numbering gives a deterministic iteration order. A pin is encoded by augmenting the two old colors with the same fresh name.

**Output.** EMPTY, or MAP($f$) where $f$ is a bijection preserving adjacency, nonadjacency, original colors, and prescribed pairs. Recursive string requests instead return EMPTY or a complete left coset $gK$ of source permutations. SKIP withdraws a branch. A handle for a recursive request stores the input, a parent continuation, and the requested answer kind. All subroutines use the versions in the [fixed library](library.md).

## Algorithm 1. Serial graph isomorphism

~~~text
procedure GRAPH-ISOMORPHISM(X, Y, colors, pins)
    if the orders differ or the pins are not a color-compatible partial bijection:
        return EMPTY
    augment colors with the prescribed pairs
    if the augmented color multiplicities differ:
        return EMPTY
    read each independent adjacency bit once into a compact cache
    if both graphs are edgeless:
        return MAP(pair vertices in order within each common color)
    request ← the prepared graph pair and its augmented colors
    plans ← [BASELINE, REFINEMENT, ROOT-LIBRARY, INHERITED-SOLVER,
             POINT-LINE, STRATEGIES, DECOMPOSE(strategies = true)]
    for budget ← 1, 2, 4, 8, …:
        for plan in plans:
            outcome ← RUN-BOUNDED(plan, request, budget)
            if outcome is a certified root EMPTY or a verified root MAP:
                return outcome

procedure RUN-BOUNDED(plan, request, budget)
    start the plan on the shared read-only cache with fresh private state
    execute at most budget elementary steps of the plan
    if a certified root EMPTY or a verified root MAP was reached:
        return that answer
    discard private state and signal an unfinished or withdrawn attempt
~~~

Each trial runs on one control stack to an answer, withdrawal, or timeout before the next trial starts. Its budget includes initialization, traversal of the input cache, every child, lifting, and original-input verification. A complete coset returned to the root contributes a candidate representative, which must pass the same graph-map verification. A failed map check follows the plan's continuation. An unfinished attempt, a withdrawal, and an exact rejection of a strictly constrained child each have their own meaning. Only an exact answer for the root request can end the driver.

### Reference semantics inside a plan

The inner call semantics are fixed by the [previous specification](https://github.com/kasnria001/gi_research/blob/529c883b95ff107387c0559982b8b6df73a72112/docs/algorithm.md). This preserves the actual answers seen by subsequent recursive calls, including coset representatives and their generator lists. In the reference semantics a graph child uses the same ordered menu as the former `GRAPH` with its requested split and strategy flags. An inner `CHOOSE` is a serial subroutine over configurations. It uses the former fixed elementary-step order to choose between alternatives for the same request.

~~~text
procedure REFERENCE-GRAPH(request, split, strategies)
    plans ← [BASELINE, REFINEMENT, ROOT-LIBRARY, INHERITED-SOLVER, POINT-LINE]
    if strategies: append STRATEGIES to plans
    if split: append DECOMPOSE with the same strategies flag to plans
    return CHOOSE(plans, witness, request)

procedure CHOOSE(alternatives, need, request)
    create a private ordered table of alternative configurations
    while a configuration is live:
        select the next live configuration in cyclic order
        apply its next elementary transition
        retire it if it withdraws
        if it returns a certified EMPTY for request: return EMPTY
        if need = coset and it returns a complete COSET for request:
            return that COSET
        if need = witness and the transition finishes a valid map check:
            return MAP(the verified map)
        if need = witness and it proposes a map or a coset representative:
            set that configuration's continuation to check the candidate
    return SKIP
~~~

Implement this table and its cursor as ordinary data on the trial's work tapes. Only the current transition executes. A child may suspend its parent continuation on the same stack. The outer cutoff applies to **all** the elementary work of the trial, including the inner selection and verification transitions. The inner calls never start another copy of the outer budget loop. Preserving their order also preserves cache reuse inside a trial. Give each trial its own writable state, and retain no partially run root plan across calls. Original input positions and plan-local caches are tracked independently.

## Algorithm 2. Baseline, refinement, and decomposition

~~~text
procedure BASELINE(X,Y)
    if X,Y have no vertex colors or pins:
        if the degree multisets differ: return EMPTY
        if the complement gives smaller maximum degree in X:
            replace both graphs by their complements
        return the witness or EMPTY from A1(X,Y)
    Ω ← vertex and unordered-pair positions
    x,y ← strings of vertex colors and adjacency bits on Ω
    return the result of A2(Sym(V(X)) acting on Ω, x,y) lifted to vertices

procedure REFINEMENT(X,Y)
    jointly refine vertex colors by (old color, multiset of neighbor colors)
    if the stable class sizes differ: return EMPTY
    g ← any bijection between matching classes
    K ← product of the symmetric groups of the source classes
    write vertex-color and adjacency strings x and y on source positions,
        pulling the target string back by g
    run CHOOSE on STRING(K,x,y) and restricted A2(K,x,y), requesting a coset
    multiply a returned representative by g and lift it to the vertices
    propagate EMPTY if the transporter is empty

procedure DECOMPOSE(X,Y,strategies)
    build a tree on each side by applying SPLIT recursively
    if both trees consist of one leaf: return SKIP
    compare every pair of same-size leaves, including pairs on the same side,
        by REFERENCE-GRAPH(leaf1, leaf2, split = false, strategies = strategies)
    assign a common type identifier to each isomorphism class of leaves
    assign each internal node the common identifier for
        (union or join, multiset of child type identifiers)
    if the root types differ: return EMPTY
    pair matching children recursively and unite the recorded leaf maps
    return MAP(the resulting bijection)

procedure SPLIT(G)
    if G is disconnected: return union of its connected components
    if the complement of G is disconnected:
        return join of the original induced graphs on its complement components
    return a leaf containing G
~~~

Use the same ordering of type keys on both sides. Store one map for every checked same-type leaf pair. Apply the same edgeless and empty checks to the child requests before selecting a plan. The fixed arbitrary alignment in REFINEMENT is only a change of coordinates. Every permissible graph map has the form $gk$.

## Algorithm 3. Root library and inherited recursion

~~~text
procedure ROOT-LIBRARY(X,Y)
    tasks ← empty list
    for each registered routine and parameter choice in fixed library order:
        append ROOT-CANDIDATE(routine, choice, X,Y) to tasks
    return CHOOSE(tasks, witness, (X,Y))

procedure ROOT-CANDIDATE(routine, choice, X,Y)
    run the prescribed discovery and check its entry conditions
    if the source model check fails: return SKIP
    call the routine on the actual checked data
    return its result lifted through the routine's continuation

procedure INHERITED-SOLVER(X,Y)
    execute BASELINE with its original recursive state
    at each eligible internal string-transporter call (Ω,K,x,y):
        run CHOOSE([original call, STRING(Ω,K,x,y)], coset, current call)
        return the complete result to the suspended original continuation
~~~

The candidate loop in ROOT-LIBRARY is local to this branch and its entire cost is charged to it. An inapplicable model or incomplete search cannot return EMPTY. A STRING descendant invokes the unmodified baseline for external calls, so the inherited hook cannot re-enter itself at the same call. Random discovery candidates can only propose a verified witness.

## Algorithm 4. String transporters

On input $(\Omega,K,x,y)$, define $`K_x=\{k\in K:kx=x\}`$. The output is the empty set or exactly $hK_x$, represented by $h$ and generators.

~~~text
procedure STRING(Ω,K,x,y)
    if every generator of K fixes x:
        if x = y: return COSET(identity,K)
        return EMPTY
    return CHOOSE([A2, ORBIT-ENUMERATION, QUOTIENT, ORBIT-CHAIN,
                  FEATURE-CHAIN, registered string terminals],
                 coset, (Ω,K,x,y))

procedure ORBIT-ENUMERATION(Ω,K,x,y)
    breadth-first enumerate the orbit of x under the generators and inverses
    store h_s with h_s x = s, starting with h_x = identity
    for every generator edge s → t by a:
        insert h_t⁻¹ a h_s in the source-stabilizer generator list
    if y does not occur: return EMPTY
    return COSET(h_y, group generated by the recorded elements)

procedure QUOTIENT(Ω,K,x,y)
    refine the source color partition by its images under generators and
        inverses until it is K-invariant
    if y is nonconstant on a class: return EMPTY
    if the partition has |Ω| classes: return SKIP
    compute the induced action on classes and compress both strings
    solve the compressed STRING request and lift the full inverse image

procedure ORBIT-CHAIN(Ω,K,x,y)
    if K has only one orbit on Ω: return SKIP
    (g,L) ← (identity,K)
    for each original K-orbit Δ:
        compute the induced L-action on Δ
        solve STRING on the restrictions of x and g⁻¹y to Δ
        if the answer is EMPTY: return EMPTY
        if the lifted answer in L is hL': (g,L) ← (g h,L')
    return COSET(g,L)

procedure FEATURE-CHAIN(Ω,K,x,y)
    (g,L) ← (identity,K)
    for each actual supplied point or block domain Δ smaller than Ω:
        jointly compute the source and pulled-back-target feature on Δ
        if the source feature is fixed by L:
            if the features differ: return EMPTY
        else:
            solve the feature transporter in the induced L-action on Δ
            if the answer is EMPTY: return EMPTY
            if the lifted answer in L is hL': (g,L) ← (g h,L')
    if |L| = |K|: return SKIP
    solve STRING(Ω,L,x,g⁻¹y) and compose its representative with g
~~~

For the feature at an anchor in $\Delta$, count string colors on the orbits of its stabilizer on $\Omega$. To obtain consistent names within an anchor orbit, compute the stabilizer orbits at one anchor and transport the names by a group element carrying it to the requested anchor. Any two choices differ by the stabilizer, which fixes those orbit names. Keeping the full inverse image preserves constraints in the kernel of the induced action. In explicit recursive calls, either the position count decreases or the count stays fixed and the order of the group decreases. The registered terminals obey their own certified descent or call the unmodified general solver.

## Algorithm 5. Point–line recognition and residual linear transport

~~~text
procedure POINT-LINE(X,Y)
    remove isolated vertices and compare their color multiplicities
    recover the proposed source layers from its unique maximum-degree root
    check the line/point incidence and the point/private-vertex matching
    adjoin 0 and define the sum of distinct nonzero points using their
        unique common line; check that the result is an elementary abelian 2-group
    if source recognition fails: return SKIP
    if the target fails the same recognition or dimensions differ: return EMPTY
    if the isolated color multiplicities differ: return EMPTY
    if the nonisolated part of the source private graph is one spanning cycle
       (its nonzero vectors span the recognized space):
        if the target lacks a cycle of matching length: return EMPTY
        for every image of one fixed oriented source cycle edge:
            extend along the cycle and test its linear extension on the span
            if the induced whole-graph map passes every original check:
                return MAP(the induced map)
        return EMPTY
    jointly refine private-layer colors
    if the multiplicities differ: return EMPTY
    prescribe the vector images from singleton color classes
    if the source private graph has exactly one edge:
        if the target does not also have exactly one: return EMPTY
        try both endpoint alignments in the following loop
    else:
        use one case with no extra endpoint prescriptions
    for every case consistent with all prescribed linear dependencies:
        extend the paired bases of the prescribed span to full bases
        for every invertible quotient matrix D:
            constrain the top-right matrix block by the full shear group,
                holding the diagonal blocks I and D fixed
            run restricted A2 on the original relations in this coset
            if nonempty: return the lifted vertex map
    return EMPTY
~~~

Recognition verifies every layer, every triple on a line, and every required absence of edges. Colors and pins are included in the final transport. Every map found on the nonzero vectors induces the line, root, and private-layer map. On an otherwise uncolored one-edge decoration, an endpoint alignment can immediately be extended to a basis map, verified, and returned.

## Algorithm 6. Strategy enumeration

~~~text
procedure STRATEGIES(request)
    for budget exponent m ← 1,2,3,…:
        for every binary string p with 2|p|+1 ≤ m, in length-lexicographic order:
            reset the controlled interpreter to this same request
            interpret p for at most 2^(m−2|p|−1) elementary steps
            if a trusted root EMPTY has been returned: return EMPTY
            if a submitted root map passes original verification:
                return MAP(the verified map)
            discard this trial state
~~~

The [upstream proof recipes](library.md#recent-controlled-strategies) specify fixed programs available to this enumeration through the existing entry points. The interpreter supports ordinary work-tape computation and three controlled actions. A program may start or advance a registered task, create or continue a child request through a checked library routine, and propose a complete positive map for verification. Handles and continuations are interpreter-owned. Only a library return can set the trusted EMPTY or COSET flag. Disable strategies in every descendant controlled by this interpreter. Count child creation, validation, interpretation, and replay against the same step budget. These restrictions fix the proof system being analyzed and prevent arbitrary programs from certifying their own negative answers.
