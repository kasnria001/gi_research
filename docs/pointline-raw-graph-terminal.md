# Executable raw-graph Gold-cube PointLine terminal

The module \`gi_research/pointline_graph.py\` connects the previous stages into
a raw-graph recognizer and transporter for the certified Gold-cube family.

## Entry point

\`\`\`python
from gi_research.pointline_graph import gold_cube_graph_transport

result = gold_cube_graph_transport(
    source_adjacency,
    target_adjacency,
    field_modulus=None,  # deterministic irreducible-polynomial search
    source_colors=source_colors,
    target_colors=target_colors,
)
\`\`\`

Graphs are adjacency lists indexed by vertex IDs \(0,\ldots,n-1\). The
function returns \`None\` when the input does not satisfy the PointLine
recognition conditions, when quotient/fiber recovery declines, or when any
final verification fails. A decline must be followed by the exact general
fallback; it is never treated as a proof of non-isomorphism.

## Pipeline

1. Validate the undirected simple graph and recover the unique maximum-degree
   root and its three distance layers.
2. Recover line triples, the third-point operation, private mates, and a
   deterministic binary vector labeling.
3. Construct the complete unary/binary PointLine tables and the private
   relation graph in vector-mask order.
4. Recover a nondegenerate symplectic address table from the private
   adjacency matrix, checking every pair.
5. Extract the additive-root Lagrangian and quadratic quotient on both sides.
6. Recover the quotient linear equivalence with the rigid-probe Jacobian
   algorithm.
7. Solve the linear fiber-offset equations and construct the physical vector
   transporter.
8. Lift it to root, point, line, and private-mate graph vertices.
9. Construct the two Gold-cube source automorphism generators, lift them to
   raw graph vertices, and verify the complete source adjacency and color
   relations.

The Gold group order is \(t(2^t-1)\). The group classification and absence of
an extra symmetric-shear kernel are proved in
\`docs/gold-cube-group-intersection.md\`.

## Correctness and scope

A returned transporter is verified against every raw source vertex's full
neighbor set and vertex color. The returned source generators are also
verified as raw graph automorphisms. The Gold EL-equivalence classification
proves that the two generated maps give the complete source automorphism
group for inputs that pass the Gold-cube certificate.

The terminal is complete for the stated Gold-cube structural family when the
supplied field modulus defines the intended \(\mathbb F_{2^t}\), the
coordinate recovery succeeds, and the Gold-cube quotient and fiber
certificates pass. It is not a general graph-isomorphism algorithm. All
unsupported cases decline to the exact fallback.

## Complexity

Let \(N=2^{2t}-1\) be the number of PointLine vectors and
\(n=\Theta(N^2)\) the raw graph order. Coordinate recovery, address recovery,
root extraction, and full table verification use at most
\(O(N^2\operatorname{poly}(t))=O(n\operatorname{polylog}n)\) work.
The quotient Jacobian search has at most \(O(2^{3t})\) candidates and
\(O(2^t\operatorname{poly}(t))\) work per candidate, hence
\(O(2^{4t}\operatorname{poly}(t))=O(n\operatorname{polylog}n)\).
Fiber solving, generator construction, and raw graph verification stay
within the same bound.

## Regression

Run:

\`\`\`bash
python3 experiments/test_pointline_graph.py
\`\`\`

The regression constructs two non-identical, isomorphic raw Gold-cube
PointLine graphs in dimension six and checks the complete transporter,
source group order, generator count, and raw adjacency preservation.
