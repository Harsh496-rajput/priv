"""Regression tests. Run from the repository root: python -m unittest discover -s dsa -p 'test_*.py'."""
import itertools
from math import prod
import unittest

from arrays import (
    binary_search, equal_range, max_circular_subarray, max_product_subarray,
    max_subarray, min_subarray, move_zeroes, peak_index, search_matrix,
    search_rotated, two_sum, majority_element, merge_sorted, product_except_self,
    remove_sorted_duplicates, rotate_right, second_largest,
)


class ArrayRegressionTests(unittest.TestCase):
    def test_sorted_compaction(self):
        for source in ([], [2], [-1, -1, 0, 0, 0, 2], [1, 1, 1]):
            nums = source.copy()
            count = remove_sorted_duplicates(nums)
            self.assertEqual(nums[:count], sorted(set(source)))

    def test_rotation_and_nonmutation(self):
        values = [1, 2, 3, 4]
        for k in range(-9, 10):
            rotated = rotate_right(values, k)
            self.assertEqual(rotated, [values[(i - k) % len(values)] for i in range(4)])
            self.assertIsNot(rotated, values)
        self.assertEqual(rotate_right([], 2), [])

    def test_merge_sorted(self):
        for a in ([], [0], [1, 1, 3]):
            for b in ([], [-1, 1, 2], [5, 6]):
                self.assertEqual(merge_sorted(a, b), sorted(a + b))

    def test_majority_and_distinct_runner_up(self):
        for size in range(6):
            for values in itertools.product((-3, -1, 0), repeat=size):
                ordered = sorted(set(values))
                majority = next((x for x in ordered if values.count(x) > size // 2), None)
                self.assertEqual(majority_element(values), majority)
                self.assertEqual(second_largest(values), ordered[-2] if len(ordered) >= 2 else None)

    def test_products_including_zeroes(self):
        for size in range(6):
            for values in itertools.product((-2, 0, 3), repeat=size):
                expected = [prod(values[:i] + values[i+1:]) for i in range(size)]
                self.assertEqual(product_except_self(values), expected)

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

    def test_subarray_variants_against_enumeration(self):
        for size in range(1, 6):
            for values in itertools.product((-2, 0, 3), repeat=size):
                parts = [values[i:j] for i in range(size) for j in range(i + 1, size + 1)]
                circular = [sum((values * 2)[i:i + length])
                            for i in range(size) for length in range(1, size + 1)]
                self.assertEqual(min_subarray(values), min(map(sum, parts)))
                self.assertEqual(max_product_subarray(values), max(map(prod, parts)))
                self.assertEqual(max_circular_subarray(values), max(circular))

    def test_empty_subarray_input(self):
        for solve in (min_subarray, max_product_subarray, max_circular_subarray):
            with self.subTest(solve=solve), self.assertRaises(ValueError):
                solve([])

    def test_move_zeroes_preserves_identity_and_order(self):
        for size in range(6):
            for values in itertools.product((-1, 0, 2), repeat=size):
                original = list(values)
                expected = [value for value in values if value != 0]
                expected += [0] * values.count(0)
                self.assertIs(move_zeroes(original), original)
                self.assertEqual(original, expected)

    def test_equal_ranges(self):
        for size in range(6):
            for values in itertools.combinations_with_replacement(range(3), size):
                for target in range(-1, 4):
                    hits = [i for i, n in enumerate(values) if n == target]
                    expected = (hits[0], hits[-1]) if hits else (-1, -1)
                    self.assertEqual(equal_range(values, target), expected)

    def test_rotations(self):
        self.assertEqual(search_rotated([], 1), -1)
        for size in range(1, 12):
            nums = list(range(0, 2 * size, 2))
            for pivot in range(size):
                rotated = nums[pivot:] + nums[:pivot]
                for target in range(-1, size * 2 + 1):
                    expected = rotated.index(target) if target in rotated else -1
                    self.assertEqual(search_rotated(rotated, target), expected)

    def test_peak_including_ties(self):
        self.assertEqual(peak_index([]), -1)
        for size in range(1, 6):
            for values in itertools.product(range(3), repeat=size):
                i = peak_index(values)
                self.assertTrue(0 <= i < size)
                self.assertTrue(i == 0 or values[i] >= values[i-1])
                self.assertTrue(i + 1 == size or values[i] >= values[i+1])

    def test_matrix_boundaries(self):
        for matrix in ([], [[]], [[1]], [[2, 4, 5], [8, 8, 11]], [[0], [1], [7]]):
            for target in range(-1, 13):
                self.assertEqual(search_matrix(matrix, target), any(target in row for row in matrix))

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
