# Graph Isomorphism Research

A deterministic serial specification for finite simple graph isomorphism, specified in complete pseudocode. `Graph(X, Y, colors, pins)` returns either `[]` or an isomorphism and generators of the source graph's automorphism group. The driver integrates this project's parity clouds, synchronized table deletion, triangle-fiber compression, point–line equations, and color-cell transport. The remaining string requests use the Hajiaghayi–JafariRaviz inherited decomposition.

The general deterministic problem is currently known in quasi-polynomial time, not worst-case polynomial time. The executable [forest algorithm](docs/polynomial-forest-gi.md) is an exact deterministic polynomial-time result for trees and forests, with a proof and tests. It is intentionally presented as a restricted result rather than as a solution of the open general case.

The parallel research audit and its hard counterexamples are recorded in [research/synthesis.md](research/synthesis.md). The third-phase status and the exact pair-domain compression boundary are recorded in [research/THIRD_PHASE_STATUS.md](research/THIRD_PHASE_STATUS.md) and [research/residual_encoding.md](research/residual_encoding.md). Fifth-phase max-strength audits are summarized in [research/FIFTH_PHASE_STATUS.md](research/FIFTH_PHASE_STATUS.md), with the sixth-, seventh-, and eighth-phase global-transfer audits in [research/SIXTH_PHASE_STATUS.md](research/SIXTH_PHASE_STATUS.md), [research/SEVENTH_PHASE_STATUS.md](research/SEVENTH_PHASE_STATUS.md), and [research/EIGHTH_PHASE_STATUS.md](research/EIGHTH_PHASE_STATUS.md).

The ninth-phase exact branch audits and the repaired bit-complexity interface are collected in [research/NINTH_PHASE_STATUS.md](research/NINTH_PHASE_STATUS.md), [research/sym_relation_route.md](research/sym_relation_route.md), [research/srg_relation_dichotomy.md](research/srg_relation_dichotomy.md), [research/algebraic_exact_compression.md](research/algebraic_exact_compression.md), [research/logic_model_theory_route.md](research/logic_model_theory_route.md), [research/adaptive_entropy_input_audit.md](research/adaptive_entropy_input_audit.md), [research/last_structural_attempt.md](research/last_structural_attempt.md), [research/literature_bound_audit.md](research/literature_bound_audit.md), and [research/final_closure_audit.md](research/final_closure_audit.md). These documents keep `UNRESOLVED` explicit whenever the universal relation-resolving theorem is unavailable.

| Document | Contents |
| --- | --- |
| [Main flow](docs/algorithm.md) | Graph entry, color refinement, shared residual transport, and full coset lifting |
| [Physical reductions](docs/reductions.md) | Parity clouds, triangle fibers, synchronized swaps, twins, and components |
| [Point–line transport](docs/point-line.md) and [spectral support](docs/spectral-support.md) | Coordinate recovery, shear equations, and certified support transport |
| [Inherited recursion](docs/inherited-decomposition.md) and [procedure tables](docs/procedures.md) | Ball extension and exact instructions for the remaining group and string operations |
| [Correctness and complexity](docs/complexity.md) | Composition proof, bounds, and research references |
| [Polynomial forest algorithm](docs/polynomial-forest-gi.md) | Executable AHU algorithm, proof, and worst-case bound for forests |
| [Third-phase research status](research/THIRD_PHASE_STATUS.md) | Proven partial routes and the unresolved completeness theorem |
| [Pair-domain residual encoding](research/residual_encoding.md) | Complete-coset reduction and its general-GI boundary |
| [Fifth-phase max-strength status](research/FIFTH_PHASE_STATUS.md) | Global certificate, homomorphism, Sylow, reconstruction, and LP/SDP route audits |
| [Sixth-phase global-transfer status](research/SIXTH_PHASE_STATUS.md) | Base-size, groupoid, and orbit-norm compression audits |
| [Seventh-phase obstacle synthesis](research/SEVENTH_PHASE_STATUS.md) | Common obstruction, AdaptiveOrbitCoset, and EntropyTransfer interface |
| [Eighth-phase EntropyTransfer status](research/EIGHTH_PHASE_STATUS.md) | Focused recurrence, integrated branches, and counterexamples |
| [Ninth-phase exact branch status](research/NINTH_PHASE_STATUS.md) | Exact support, SRG, algebraic, logic, and bit-complexity audits |
| [Research paper](paper/gi-research.pdf) | The uniform algorithm and the parameters it retains |
| [Sources and license](docs/NOTICE.md) | Provenance of the pseudocode and third-party notices |

For graphs of order $n$, maximum degree $d$, and largest stable color class size $b$, the bit-time bound has the factor $n^{O(\log(\min(d,b)+2))}$ after polynomial input costs. The general bound is $n^{O(\log(n+2))}$.

## Build the paper

~~~sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

The command generates `paper/main.pdf`. The repository includes the [built PDF](paper/gi-research.pdf).
