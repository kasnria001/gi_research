# Research status

- Root task: investigate a genuinely general deterministic polynomial-time GI algorithm.
- Existing repository main flow: deterministic quasi-polynomial specification with bound `n^{O(log n)}`.
- Existing local addition: an exact polynomial-time forest algorithm. It is a restricted result and does not meet the root target.
- Do not merge a claim of a general polynomial result without independent adversarial review.

## Third-phase status

- The bounded-variable rank route and the low-support tensor route both have fully specified sound candidates with budget `exp(O((log n)^2 / log log n))`. Their completeness is unproved and CFI-style pairs remain an explicit obstruction.
- The balanced incidence construction is an exact complete-coset reduction for unary relations on fixed-size subset domains. Its pair-domain specialization is only a linear-size reformulation of arbitrary graph isomorphism.
- For a Johnson domain, unary data `x(S)` and binary data `A(S,T)` must be separated. The latter has natural arity `2t`, so the balanced construction gives no strict shrink for the hard binary residual.
- The root-level recurrence still contains an explicit `exp(Theta((log n)^2))` possible cost. Changing the shrink factor or memoization does not remove that cost.

The repository now records these claims with pseudocode, soundness proofs, bit-cost accounting, and the exact missing completeness statements. No document in this repository claims a solved general polynomial-time or sub-quadratic-logarithmic GI algorithm.

## Fifth-phase status

- Max-strength agents audited exchangeable moments, homomorphism vectors, Sylow and nilpotent lifts, reconstruction decks, Sherali–Adams and SDP certificates, and non-abelian module certificates.
- Each route has a sound sub-quadratic-logarithmic partial certificate or a complete but too-large certificate. The non-abelian quotient `Q = Sym(m)` remains a direct general-GI instance.
- The new reports distinguish bounded-support collisions from statements about arbitrary rank logic. They do not overstate CFI lower bounds.
- An independent max audit corrected the exchangeable-moment accounting by replacing total moment order with weighted order. The corrected certificate retains the target budget but remains incomplete.

The remaining mathematical gap is a compact complete certificate with full coset lifting, or an equally strong transfer theorem for the non-abelian quotient. No such theorem was proved in the fifth phase.

## Sixth-phase status

- The base-size route has an exact `Sym(m)` on 2-subsets encoding of arbitrary GI, so a large-base branch cannot be declared easy from group size alone.
- The groupoid route proves that safe memoization requires an expansion-complete key. Omitting the residual relation merges non-equivalent synchronized-matching states.
- The norm route gives a complete orbit object only at `n!` scale. Low-degree norm compression returns to bounded-support moments, and compact circuit comparison still needs a specialized deterministic PIT theorem.

These results are summarized in `research/SIXTH_PHASE_STATUS.md`.

## Seventh-phase status

The common obstruction is now formalized as `Compact Complete Orbit Transfer`. The new `AdaptiveOrbitCoset` framework has complete pseudocode, soundness, and a conditional target-level complexity proof. Its only unresolved input-dependent step is the `EntropyTransfer` lemma. That lemma includes the natural `Sym(m)` action with arbitrary adjacency residual, so it is equivalent in strength to the requested general-GI breakthrough.

The synthesis is in `research/SEVENTH_PHASE_STATUS.md` and `research/seventh_obstacle_synthesis.md`.

## Eighth-phase status

The work is now focused on `EntropyTransfer`. Its conditional recurrence has been proved, and the integrated algorithm has complete pseudocode for all certified branches. The remaining relation-resolving dichotomy must handle arbitrary adjacency residuals under natural `Sym(m)` action. The detailed report is `research/EIGHTH_PHASE_STATUS.md`.
