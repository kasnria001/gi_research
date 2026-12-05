"""Check the in-repository v2 components against small exhaustive oracles."""

from itertools import permutations
from pathlib import Path
from random import Random
import unittest

from inherited_graph import graph_transport, rooted_transport
from inherited_string import LargePrimitiveQuotient, small_quotient_transport
from permutation_group import InducedAction, StabilizerChain, compose, inverse
from test_gi import graph, relabel
from v2_language import evaluate
from v2_machine import graph_answer, graph_input, read_program, run


def closure(degree, generators):
    elements = {tuple(range(degree))}
    frontier = list(elements)
    for g in frontier:
        for a in generators:
            h = compose(a, g)
            if h not in elements:
                elements.add(h)
                frontier.append(h)
    return elements


def compare_small(generators, source, target):
    return small_quotient_transport(generators, source, target, exponent=4)


class InheritedPortTests(unittest.TestCase):
    def test_schreier_chain_order_membership_and_rebase(self):
        rng = Random(418)
        for degree in range(1, 7):
            domain = tuple(range(degree))
            candidates = tuple(permutations(domain))
            for _ in range(4):
                generators = [tuple(rng.sample(domain, degree)) for _ in range(3)]
                expected = closure(degree, generators)
                base = rng.sample(domain, degree)
                chain = StabilizerChain(degree, generators, base)
                self.assertEqual(chain.order, len(expected))
                self.assertEqual({g for g in candidates if chain.contains(g)}, expected)
                for prefix in range(degree + 1):
                    stabilizer = {g for g in expected if all(g[u] == u for u in base[:prefix])}
                    self.assertEqual(closure(degree, chain.stabilizer_generators(prefix)), stabilizer)

    def test_pulling_back_an_image_retains_nontrivial_kernel(self):
        generators = ((1, 0, 2, 3, 4), (0, 1, 3, 4, 2), (0, 1, 3, 2, 4))
        image = InducedAction.on_subset(5, generators, (2, 3, 4))
        self.assertEqual(closure(5, image.pullback(())), {(0, 1, 2, 3, 4), (1, 0, 2, 3, 4)})
        mover = image.lift((1, 2, 0))
        self.assertEqual(mover[2:], (3, 4, 2))
        self.assertEqual(len(closure(5, image.pullback(((1, 2, 0),)))), 6)

    def test_string_transport_returns_the_whole_coset(self):
        rng = Random(135)
        for degree in range(2, 6):
            for i in range(5):
                domain = tuple(range(degree))
                generators = [tuple(rng.sample(domain, degree)) for _ in range(i)]
                group = closure(degree, generators)
                source = tuple(rng.randrange(3) for _ in domain)
                target = tuple(rng.randrange(3) for _ in domain) if i % 2 else source[::-1]
                expected = {g for g in group if tuple(target[u] for u in g) == source}
                answer = compare_small(generators, source, target)
                if not expected:
                    self.assertIsNone(answer)
                else:
                    representative, stabilizer = answer
                    self.assertEqual({compose(representative, g)
                                      for g in closure(degree, stabilizer)}, expected)

    def test_small_quotient_branch_preserves_both_directions_of_mapping(self):
        generators = ((1, 0, 2, 3), (2, 3, 0, 1))
        x, y = (1, 0, 2, 1), (1, 2, 1, 0)
        expected = {g for g in closure(4, generators) if tuple(y[u] for u in g) == x}
        representative, stabilizer = small_quotient_transport(generators, x, y, exponent=1)
        self.assertEqual({compose(representative, g) for g in closure(4, stabilizer)}, expected)

    def test_large_primitive_quotient_reports_the_unimplemented_branch(self):
        generators = ((1, 0, 2, 3, 4), (1, 2, 3, 4, 0))
        with self.assertRaises(LargePrimitiveQuotient):
            small_quotient_transport(generators, (1, 2, 1, 2, 1), (1, 2, 1, 2, 1), exponent=1)

    def test_quotient_threshold_avoids_constructing_an_oversized_power(self):
        x, y = (1, 2), (2, 1)
        self.assertEqual(small_quotient_transport(((1, 0),), x, y, exponent=10 ** 100),
                         ((1, 0), ()))

    def test_rooted_transport_checks_common_forward_neighbors(self):
        x = graph(4, ((0, 1), (1, 2), (2, 3), (3, 0)))
        y = relabel(x, (2, 0, 3, 1))
        colors = (0,) * 4
        representative, generators = rooted_transport(x, y, colors, colors, 0, 2, compare_small)
        self.assertEqual(representative[0], 2)
        self.assertEqual(relabel(x, representative), y)
        subgroup = closure(4, generators)
        self.assertEqual(subgroup, {g for g in permutations(range(4)) if g[0] == 0 and relabel(x, g) == x})

    def test_disconnected_comparison_generates_component_exchanges(self):
        x = graph(5, ((0, 1), (2, 3)))
        y = relabel(x, (3, 2, 0, 4, 1))
        colors = (0,) * 5
        representative, generators = graph_transport(x, y, colors, colors, compare_small)
        self.assertEqual(relabel(x, representative), y)
        self.assertEqual(closure(5, generators), {g for g in permutations(range(5)) if relabel(x, g) == x})


class MachineTests(unittest.TestCase):
    def test_program_calls_and_log_cost(self):
        program = read_program([
            '["seq",["assign",11,["const",10]],["seq",["call",3,1,[["reg",11],'
            '["const",3]]],["seq",["store",["const",9],["reg",3]],["ret",["const",9]]]]]',
            '["ret",["bin","mod",["reg",0],["reg",1]]]',
        ])
        self.assertEqual(run(program, {}), ({9: 1}, 9, 54))

    def test_loop_return_and_natural_arithmetic(self):
        program = (
            ("seq", ("assign", 1, ("const", 3)),
             ("seq", ("call", 0, 1, ()),
              ("loop", ("bin", "lt", ("reg", 0), ("reg", 1)),
               ("cond", ("bin", "eq", ("reg", 1), ("const", 2)),
                ("ret", ("bin", "mod", ("reg", 1), ("const", 0))),
                ("assign", 1, ("bin", "sub", ("reg", 1), ("const", 1))))))),
            ("nop",),
        )
        self.assertEqual(run(program, {}), ({}, 2, 67))

    def test_machine_input_and_answer_layout(self):
        edge, independent = graph(2, ((0, 1),)), graph(2, ())
        self.assertEqual(graph_input(edge, independent), {0: 2, 2: 1, 3: 1})
        self.assertEqual(graph_input((), ()), {})
        with self.assertRaises(ValueError):
            graph_input(((0, 1), (0, 0)), independent)
        self.assertEqual(graph_answer({10: 1, 11: 1, 13: 1, 14: 1}, 10, 2),
                         ((1, 0), ((1, 0),)))
        self.assertIsNone(graph_answer({}, 10, 2))

    def test_program_reader_accepts_large_natural_constants(self):
        digits = "1" + "0" * 5000
        program = read_program(['["ret",["const",' + digits + ']]'])
        value = 10 ** 5000
        self.assertEqual(run(program, {}), ({}, value, 3 + value.bit_length()))


class ExportedPrimitiveTests(unittest.TestCase):
    def _evaluate(self, name, argument):
        path = Path(__file__).parent / "vendor" / "hj-v2" / "primitives" / f"{name}.jsonl"
        with path.open(encoding="utf-8") as source:
            return evaluate(source, argument)[0]

    def test_membership_and_group_order_from_upstream_programs(self):
        group = [3, [[0, 1, 2], [1, 2, 0]]]
        self.assertEqual(self._evaluate("membership", [group, [2, 0, 1]]), 1)
        self.assertEqual(self._evaluate("membership", [group, [1, 0, 2]]), 0)
        self.assertEqual(self._evaluate("group-order", group), 3)

    def test_upstream_pointwise_stabilizer_and_word(self):
        cycle = (1, 2, 0)
        group = [3, [(0, 1, 2), cycle, (1, 0, 2)]]
        generators = self._evaluate("pointwise-stabilizer", [group, [0]])
        self.assertEqual(closure(3, generators), {(0, 1, 2), (0, 2, 1)})

        wanted = (2, 0, 1)
        flag, word = self._evaluate("constructive-membership", [group, wanted])
        self.assertEqual(flag, 1)
        values = []
        for op, *refs in word:
            if op == 0:
                value = group[1][refs[0] + 1]
            elif op == 1:
                value = inverse(values[refs[0]])
            else:
                self.assertEqual(op, 2)
                value = compose(values[refs[0]], values[refs[1]])
            values.append(value)
        self.assertEqual(values[-1], wanted)

    def test_upstream_blocks_and_pair_refinement(self):
        labels = self._evaluate("minimal-blocks", [4, [[0, 1, 2, 3], [1, 2, 3, 0]]])
        self.assertEqual(labels, [labels[0], labels[1], labels[0], labels[1]])
        self.assertNotEqual(labels[0], labels[1])
        left, right = self._evaluate("refinement-2", [[0, 0], [0, 1, 1, 0], [0, 1, 1, 0]])
        self.assertEqual(left, right)
        self.assertEqual(left, [left[0], left[1], left[1], left[0]])
        self.assertNotEqual(left[0], left[1])


if __name__ == "__main__":
    unittest.main()
