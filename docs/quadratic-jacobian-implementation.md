# Executable quadratic Jacobian recovery

The module `gi_research/quadratic_jacobian.py` now implements a deterministic
truth-table-level linear-equivalence recognizer for quadratic maps over
(mathbb F_2).

## API and contract

```python
from gi_research.quadratic_jacobian import (
    recover_quadratic_linear_equivalence,
)

result = recover_quadratic_linear_equivalence(F, G, t)
```

Each table is a length-(2^t) sequence of (t)-bit integers. The routine
requires zero constant term and verifies algebraic degree at most two using
the Boolean Mobius transform. A successful result is
`(A_columns, B_columns, source_probe, target_probe)`, with invertible
column-encoded binary matrices satisfying
[
G(x)=A(F(B(x)))quad	ext{for every }xinmathbb F_2^t.
]
Because both tables are certified quadratic, the identity is checked exactly on the determining set `0, e_i, e_i+e_j`; this proves equality on the full truth table without scanning all (2^t) inputs. Unsupported
inputs, absence of a rigid source triple, or failure to find a verified map
return `None); callers must then continue to their exact fallback.

## Completeness theorem

Suppose (F,G:mathbb F_2^t	omathbb F_2^t) are quadratic, (F(0)=G(0)=0),
and (G=A_0circ Fcirc B_0) for invertible linear maps (A_0,B_0).
Suppose there is an ordered independent triple (w_1,w_2,w_3) for which the
linear system
[
XJ_F(w_i)=J_F(w_i)Y,qquad Yw_i=w_i
]
has the unique solution ((X,Y)=(I,I)).

The algorithm enumerates all independent source triples, so it finds a
rigid triple (w). It also enumerates every independent target triple,
including (v_i=B_0^{-1}w_i). For this target triple, the Jacobian identity
[
J_G(v_i)=A_0J_F(w_i)B_0
]
shows that ((X,Y)=(A_0^{-1},B_0)) solves the recovery system. The change of
variables
[
(X,Y)mapsto(XA_0,YB_0^{-1})
]
is a linear bijection from the target solution space to the rigid identity
solution space. Thus the target system has a unique solution, equal to the
true pair. The algorithm recovers it, verifies the complete truth table, and
returns it. Conversely, every returned pair has passed the full truth-table
identity and invertibility checks, so it is a genuine linear equivalence.

This theorem is conditional on existence of a rigid source triple. The module
does not claim that every quadratic map has one.

## Complexity

There are at most (O(2^{3t})) ordered triples. Each system has (2t^2)
binary unknowns and (O(t^2)) equations; exact elimination costs
(operatorname{poly}(t)). The complete truth-table verification costs
(O(2^toperatorname{poly}(t))) per candidate. The conservative bound is
[
O(2^{4t}operatorname{poly}(t)).
]
For a Gold-cube PointLine family with physical graph order
(n=Theta(2^{4t})), this is (O(noperatorname{polylog}n)) for the
quotient recovery stage.

The executable regression is
`python3 experiments/test_quadratic_jacobian.py`. It constructs nontrivial
input and output semilinear changes of coordinates in dimensions three and
five, calls the module, and verifies the returned maps on every truth-table
entry. The test is also wired into the PointLine GitHub Actions workflow.

## Integration boundary

This module is not yet wired into `SolvePointLine`. The existing physical
address recovery, additive-root extraction, quotient construction, linear
fiber-offset solve, and full PointLine lift still need to be implemented as
an end-to-end terminal. Until then, the polynomial bound is an executable
quotient-level result plus a specified physical-lift proof, not a completed
graph-isomorphism implementation.
