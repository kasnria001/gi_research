import unittest

from gi_tree import GraphInputError, are_isomorphic, find_forest_isomorphism


class ForestIsomorphismTests(unittest.TestCase):
    def test_empty_forests(self):
        self.assertEqual(find_forest_isomorphism([], []), [])
        self.assertIsNone(find_forest_isomorphism([], [[]]))

    def test_single_vertex_and_path(self):
        self.assertTrue(are_isomorphic([[]], [[]]))
        path4 = [[1], [0, 2], [1, 3], [2]]
        permuted = [[2], [3], [0, 3], [1, 2]]
        mapping = find_forest_isomorphism(path4, permuted)
        self.assertIsNotNone(mapping)
        self.assertEqual(sorted(mapping), [0, 1, 2, 3])

    def test_center_edge_with_different_halves(self):
        # The two centers have distinct rooted codes.  The center-pair loop
        # must still find the orientation that matches the target.
        source = [[1], [0, 2, 3], [1], [1, 4], [3]]
        target = [[1], [0, 2], [1, 3, 4], [2], [2]]
        self.assertTrue(are_isomorphic(source, target))

    def test_forest_component_multiset(self):
        source = [[1], [0], [], [4, 5], [3], [3]]
        target = [[1], [0], [3, 4], [2], [2], []]
        self.assertTrue(are_isomorphic(source, target))
        nonmatching = [[1], [0], [3], [2]]
        self.assertFalse(are_isomorphic(source, nonmatching))

    def test_nonisomorphic_same_degree_sequence(self):
        # Equal order and different degree sequences are rejected.
        star = [[1, 2, 3], [0], [0], [0]]
        path = [[1], [0, 2], [1, 3], [2]]
        self.assertFalse(are_isomorphic(star, path))

    def test_validation(self):
        with self.assertRaises(GraphInputError):
            are_isomorphic([[1], []], [[0], [0]])
        with self.assertRaises(GraphInputError):
            are_isomorphic([[1], [0, 2], [1, 0]], [[1], [0, 2], [1]])
        with self.assertRaises(GraphInputError):
            are_isomorphic([[1], [0, 2], [1, 0]], [[1], [0], []])
        with self.assertRaises(GraphInputError):
            are_isomorphic([[0]], [[0]])
        with self.assertRaises(GraphInputError):
            are_isomorphic([[1, 1], [0, 0]], [[1], [0]])


if __name__ == "__main__":
    unittest.main()
