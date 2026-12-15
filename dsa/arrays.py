"""Array and search practice. Run: python dsa/arrays.py"""
import unittest


def two_sum(nums, target):
    """Return two distinct indices or None. O(n) time and space."""
    seen = {}
    for i, value in enumerate(nums):
        if target - value in seen:
            return seen[target - value], i
        seen[value] = i
    return None


def binary_search(nums, target):
    """Search a sorted array. O(log n) time, O(1) space."""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def max_subarray(nums):
    """Maximum nonempty contiguous sum. O(n) time, O(1) space."""
    if not nums:
        raise ValueError("Expected a nonempty array")
    current = best = nums[0]
    for i in range(1, len(nums)):
        current = max(nums[i], current + nums[i])
        best = max(best, current)
    return best


def move_zeroes(nums):
    """Move zeroes to the end in place, preserving order. O(n) time."""
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    for i in range(write, len(nums)):
        nums[i] = 0
    return nums


def contains_duplicate(nums):
    """Detect repeated values. O(n) expected time and space."""
    return len(set(nums)) != len(nums)


class ArrayTests(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(two_sum([3, 3], 6), (0, 1))
        self.assertIsNone(two_sum([1], 2))

    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5], 5), 2)
        self.assertEqual(binary_search([], 5), -1)

    def test_max_subarray(self):
        self.assertEqual(max_subarray([-3, -1, -2]), -1)
        self.assertEqual(max_subarray([-2, 3, 4, -1]), 7)
        with self.assertRaises(ValueError):
            max_subarray([])

    def test_move_zeroes(self):
        self.assertEqual(move_zeroes([0, 1, 0, 2]), [1, 2, 0, 0])
        self.assertEqual(move_zeroes([]), [])

    def test_duplicates(self):
        self.assertTrue(contains_duplicate([1, 1]))
        self.assertFalse(contains_duplicate([]))


if __name__ == "__main__":
    unittest.main()
