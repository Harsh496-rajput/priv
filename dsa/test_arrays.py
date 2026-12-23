"""Regression tests. Run from the repository root: python -m unittest discover -s dsa -p 'test_*.py'."""
import itertools
import unittest

from arrays import binary_search, max_subarray, move_zeroes, two_sum


class ArrayRegressionTests(unittest.TestCase):
    def test_two_sum_matches_brute_force(self):
        for size in range(5):
            for values in itertools.product((-1, 0, 1), repeat=size):
                for target in range(-2, 3):
                    possible = any(values[i] + values[j] == target
                                   for i in range(size) for j in range(i + 1, size))
                    result = two_sum(values, target)
                    self.assertEqual(result is not None, possible)
                    if result is not None:
                        i, j = result
                        self.assertTrue(0 <= i < j < size)
                        self.assertEqual(values[i] + values[j], target)

    def test_max_subarray_matches_brute_force(self):
        for size in range(1, 6):
            for values in itertools.product((-2, 0, 3), repeat=size):
                expected = max(sum(values[i:j]) for i in range(size)
                               for j in range(i + 1, size + 1))
                self.assertEqual(max_subarray(values), expected)

    def test_move_zeroes_preserves_identity_and_order(self):
        for size in range(6):
            for values in itertools.product((-1, 0, 2), repeat=size):
                original = list(values)
                expected = [value for value in values if value != 0]
                expected += [0] * values.count(0)
                self.assertIs(move_zeroes(original), original)
                self.assertEqual(original, expected)

    def test_binary_search_with_duplicates_and_missing_targets(self):
        for size in range(6):
            for values in itertools.combinations_with_replacement((-2, 0, 3), size):
                for target in range(-3, 5):
                    result = binary_search(values, target)
                    if target in values:
                        self.assertTrue(0 <= result < size)
                        self.assertEqual(values[result], target)
                    else:
                        self.assertEqual(result, -1)


if __name__ == "__main__":
    unittest.main()
