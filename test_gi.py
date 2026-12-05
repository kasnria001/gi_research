"""Regression tests for exact decisions and for lifting reduced comparisons."""

from itertools import combinations, permutations
import unittest
from unittest.mock import patch

import gi
import point_line


def graph(order, edges):
    matrix = [[0] * order for _ in range(order)]
    for u, v in edges:
        matrix[u][v] = matrix[v][u] = 1
    return matrix


def relabel(matrix, mapping):
    return graph(len(matrix), ((mapping[u], mapping[v])
                               for u, v in combinations(range(len(matrix)), 2)
                               if matrix[u][v]))


def parity_graph(odd_clouds):
    base = [(i, (i + 1) % 5) for i in range(5)]
    base += [(i, i + 5) for i in range(5)]
    base += [(i + 5, (i + 2) % 5 + 5) for i in range(5)]
    ports = [sorted(v if u == w else w for w, v in base if u in (w, v))
             for u in range(10)]
    masks = [[x for x in range(8) if x.bit_count() % 2 == (u in odd_clouds)]
             for u in range(10)]
    edges = []
    for u, v in base:
        i, j = ports[u].index(v), ports[v].index(u)
        for a, x in enumerate(masks[u]):
            for b, y in enumerate(masks[v]):
                if ((x >> i) & 1) == ((y >> j) & 1):
                    edges.append((4 * u + a, 4 * v + b))
    return graph(40, edges)


class GraphIsomorphismTests(unittest.TestCase):
    def test_colors_and_pins(self):
        a = graph(5, [(i, (i + 1) % 5) for i in range(5)])
        mapping = (3, 0, 2, 1, 4)
        b = relabel(a, mapping)
        colors_a = ['red', 0, 0, 0, 0]
        colors_b = [0, 0, 0, 'red', 0]
        self.assertEqual(gi.isomorphism(a, b, colors_a, colors_b, [(1, 0)]), mapping)
        self.assertIsNone(gi.isomorphism(a, b, colors_a, colors_b, [(0, 0)]))
        self.assertIsNone(gi.isomorphism(a, b, pins=[(1, 1), (2, 1)]))
        self.assertEqual(gi.isomorphism([], []), ())

    def test_exact_small_graphs(self):
        n = 4
        pairs = list(combinations(range(n), 2))
        graphs = [graph(n, [pair for i, pair in enumerate(pairs) if mask >> i & 1])
                  for mask in range(1 << len(pairs))]
        maps = list(permutations(range(n)))
        for a in graphs:
            iso_class = {tuple(map(tuple, relabel(a, m))) for m in maps}
            for b in graphs:
                result = gi.isomorphism(a, b)
                self.assertEqual(result is not None, tuple(map(tuple, b)) in iso_class)
                if result is not None:
                    self.assertEqual(relabel(a, result), b)

    def test_parity_clouds_reject_and_lift(self):
        a = parity_graph(set())
        order = [(7 * i + 3) % 40 for i in range(40)]
        yes = relabel(parity_graph({1, 8}), order)
        no = relabel(parity_graph({5}), order)
        with patch.object(gi, "_lift_parity", wraps=gi._lift_parity) as lift:
            self.assertEqual(relabel(a, gi.isomorphism(a, yes)), yes)
            self.assertTrue(lift.called)
            self.assertIsNone(gi.isomorphism(a, no))

    def test_color_rectangle_split_lifts_to_connected_graphs(self):
        colors = (0,) * 4 + (1,) * 4
        source = graph(8, [(u, 4 + v) for u in range(4) for v in range(4) if u != v])
        target = relabel(source, (0, 1, 2, 3, 5, 6, 7, 4))
        self.assertEqual(len(gi._components(source)), 1)
        self.assertEqual(len(gi._components(gi._complement(source))), 1)
        with patch.object(gi, "_match_components", wraps=gi._match_components) as split:
            self.assertEqual(relabel(source, gi.isomorphism(source, target, colors, colors)), target)
            self.assertTrue(split.called)

    def test_cell_transport_preserves_earlier_constraints(self):
        colors = (0, 0, 1, 1, 2, 2)
        cells = ([0, 1], [2, 3], [4, 5])
        edges = [(0, 2), (1, 3), (2, 4), (3, 5)]
        source = graph(6, edges + [(4, 0), (5, 1)])
        yes = relabel(source, (1, 0, 2, 3, 4, 5))
        no = graph(6, edges + [(4, 1), (5, 0)])
        a = gi.Graph(gi._matrix(source), colors)
        b = gi.Graph(gi._matrix(yes), colors)
        c = gi.Graph(gi._matrix(no), colors)
        result = gi._solve_tables(a, b, cells, tuple(range(6)))
        self.assertEqual(relabel(source, result), yes)
        self.assertIsNone(gi._solve_tables(a, c, cells, tuple(range(6))))

    def test_pin_search_rejects_regular_nonisomorphic_pair(self):
        cube = graph(8, [(u, u ^ bit) for u in range(8) for bit in (1, 2, 4)])
        ladder = graph(8, [(u, (u + 1) % 8) for u in range(8)] + [(u, u + 4) for u in range(4)])
        with patch.object(gi, "_search", wraps=gi._search) as search:
            self.assertIsNone(gi.isomorphism(cube, ladder))
            self.assertTrue(search.called)

    def test_point_line_shear(self):
        lines = sorted({tuple(sorted((u, v, u ^ v))) for u, v in combinations(range(1, 8), 2)})
        edges = [(0, line + 1) for line in range(7)]
        edges += [(line + 1, 7 + u) for line, triple in enumerate(lines) for u in triple]
        edges += [(7 + u, 14 + u) for u in range(1, 8)]
        a = graph(22, edges + [(15, 16), (15, 17), (16, 18), (17, 19), (17, 20)])
        linear = (0, 1, 3, 2, 4, 5, 7, 6)
        mapping = [0] + [0] * 21
        for i, triple in enumerate(lines, 1):
            mapping[i] = lines.index(tuple(sorted(linear[u] for u in triple))) + 1
        for u in range(1, 8):
            mapping[7 + u], mapping[14 + u] = 7 + linear[u], 14 + linear[u]
        b = relabel(a, mapping)
        colors = [int(u == 8) for u in range(22)]
        source = point_line.recover(a, colors)
        target = point_line.recover(b, colors)
        with patch.object(point_line, "_shears", wraps=point_line._shears) as shear:
            result = point_line.transport(source, target, 16)
            self.assertTrue(shear.called)
            self.assertEqual(relabel(a, result), b)
        self.assertIs(point_line.transport(source, target, 1), point_line.DECLINED)


if __name__ == "__main__":
    unittest.main()
