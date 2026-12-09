# PointLine graph-vertex lift

The module \`gi_research/pointline_graph_lift.py\` converts a verified linear
map on PointLine vector masks into a complete role-preserving permutation of
the raw graph vertex IDs.

The input consists of point-vertex and private-mate arrays indexed by
nonzero vector masks, plus the pair-to-line lookup tables produced by
PointLine coordinate recovery. For each source pair \(\{x,y\}\), the
destination line is looked up at \(\{T(x),T(y)\}\). Since \(T\) is linear,
\[
T(x+y)=T(x)+T(y),
\]
so all three pairs on a source line must map to the same target line.

The routine checks:

- source and target point/private roles are injective and disjoint;
- every source pair has a corresponding target line;
- all pairs belonging to one source line map to one target line;
- distinct source lines map to distinct target lines;
- the root, point, private-mate, and line roles cover exactly the supplied
  source and target vertex sets.

It returns a complete vertex-ID map only if the resulting map is bijective.
The caller must still verify the original raw graph's complete adjacency and
color data (or rely on the separately verified PointLine coordinate tables
and their exact reconstruction).

The fiber-lift regression now checks this graph-role lift on the same
nontrivial Gold-cube instances used to test the private binary relation.
