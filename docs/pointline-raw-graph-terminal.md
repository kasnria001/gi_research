# Executable raw-graph Gold-cube PointLine terminal

The module \`gi_research/pointline_graph.py\` connects the previous stages into
a raw-graph recognizer and transporter for certified Gold-power families.

## Entry point

\`\`\`python
from gi_research.pointline_graph import gold_cube_graph_transport

result = gold_cube_graph_transport(
    source_adjacency,
    target_adjacency,
    field_modulus=None,  # deterministic irreducible-polynomial search
    source_colors=source_colors,
    target_colors=target_colors,
    gold_exponent_index=1,  # 1 gives x^3; 2 gives x^5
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

For any accepted Gold exponent index \(i\) coprime to \(t\), the complete
Gold stabilizer has order \(t(2^t-1)\). The default index is 1 (the cube);
index 2 recognizes \(x^5\). The group classification and absence of an
extra symmetric-shear kernel are proved in the Gold-function equivalence
references cited in \`docs/gold-cube-group-intersection.md\`.

## Correctness and scope

A returned transporter is verified against every raw source vertex's full
neighbor set and vertex color. The returned source generators are also
verified as raw graph automorphisms. The Gold EL-equivalence classification
proves that the two generated maps give the complete source automorphism
group for inputs that pass the Gold-cube certificate.

The terminal is complete for the stated Gold-power structural family when the
supplied field modulus defines the intended \(\mathbb F_{2^t}\), the
coordinate recovery succeeds, and the selected Gold-power quotient and fiber certificates pass. It is not a general graph-isomorphism algorithm. All
unsupported cases decline to the exact fallback.

## Complexity and tight bound

Let \(N=2^{2t}-1\) be the number of nonzero PointLine vectors,
\(q=2^t\), and \(n=\Theta(N^2)=\Theta(q^4)\) the raw graph order.

- Root extraction is now based on the radical of the quadratic polar map.
  It costs \(O(N\operatorname{poly}(t))\), rather than the former
  \(O(N^2)\) all-shifts scan.
- The quotient Jacobian terminal enumerates at most
  \((q-1)(q-2)(q-4)<q^3\) ordered independent triples. Its candidate
  verification uses the exact degree-two interpolation set
  \(0,e_i,e_i+e_j\), hence \(O(t^2)\) function evaluations per candidate.
  Its bound is \(O(q^3\operatorname{poly}(t))
  =O(n^{3/4}\operatorname{polylog}n)\).
- Raw PointLine coordinate recovery and the complete private-relation and
  adjacency verification process \(\Theta(N^2)=\Theta(n)\) pair records.
  Thus the complete explicit-adjacency-list terminal runs in
  \(O(n\operatorname{polylog}n)\) time.

This raw-input bound is tight up to polylogarithmic factors: an explicit
adjacency-list representation of this family contains \(\Theta(n)\) vertex
and edge records, so any algorithm that certifies the input and its complete
transporter has an \(\Omega(n)\) input-reading lower bound. Therefore the
Gold-cube raw-graph terminal has
\[
\widetilde{\Theta}(n)
\]
worst-case complexity on its certified family. This is a family-specific
tight bound, not a tight worst-case bound for the hybrid with the general
fallback.

## Regression

Run:

\`\`\`bash
python3 experiments/test_pointline_graph.py
\`\`\`

The regression constructs two non-identical, isomorphic raw Gold-cube
PointLine graphs in dimension six and checks the complete transporter,
source group order, generator count, and raw adjacency preservation.
