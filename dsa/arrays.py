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
    """Stop at the first repeated value in an iterable of hashable items.

    Scanning k items takes O(k) expected time and O(k) extra space.
    """
    seen = set()
    for value in nums:
        if value in seen:
            return True
        seen.add(value)
    return False


def min_subarray(nums):
    """Minimum nonempty contiguous sum. O(n) time and O(1) extra space."""
    if not nums:
        raise ValueError("Expected a nonempty array")
    current = best = nums[0]
    for i in range(1, len(nums)):
        current = min(nums[i], current + nums[i])
        best = min(best, current)
    return best


def max_product_subarray(nums):
    """Maximum nonempty contiguous product. O(n) time and O(1) variables."""
    if not nums:
        raise ValueError("Expected a nonempty array")
    low = high = best = nums[0]
    for i in range(1, len(nums)):
        # A negative factor can turn the smallest product into the largest.
        x = nums[i]
        candidates = (x, low * x, high * x)
        low, high = min(candidates), max(candidates)
        best = max(best, high)
    return best


def max_circular_subarray(nums):
    """Maximum nonempty sum with at most one wrap. O(n) time, O(1) extra space."""
    best = max_subarray(nums)
    if best < 0:
        # Removing the full array would incorrectly allow the empty sum.
        return best
    return max(best, sum(nums) - min_subarray(nums))


def equal_range(nums, target):
    """First and last matching indices in sorted input. O(log n) time, O(1) space."""
    def bound(upper):
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < target or (upper and nums[mid] == target):
                lo = mid + 1
            else:
                hi = mid
        return lo

    first = bound(False)
    if first == len(nums) or nums[first] != target:
        return -1, -1
    return first, bound(True) - 1


def search_rotated(nums, target):
    """Find a target in a rotated strictly increasing list. O(log n) time, O(1) space."""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        # At least one half remains sorted across the rotation.
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        elif nums[mid] < target <= nums[hi]:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def peak_index(nums):
    """Find a local maximum (ties allowed), or -1 if empty. O(log n) time, O(1) space."""
    if not nums:
        return -1
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_matrix(matrix, target):
    """Search a rectangular, row-major sorted matrix. O(log(rows*cols)) time, O(1) space."""
    if not matrix or not matrix[0]:
        return False
    cols = len(matrix[0])
    lo, hi = 0, len(matrix) * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        row, col = divmod(mid, cols)
        value = matrix[row][col]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


def remove_sorted_duplicates(nums):
    """Compact adjacent duplicates in place and return the unique prefix length. O(n)/O(1)."""
    write = 0
    for item in nums:
        if write == 0 or item != nums[write - 1]:
            nums[write] = item
            write += 1
    return write


def rotate_right(nums, steps):
    """Return a rotated copy. Negative steps rotate left. O(n) time and space."""
    if not nums:
        return []
    steps %= len(nums)
    return nums[-steps:] + nums[:-steps]


def merge_sorted(left, right):
    """Merge ascending lists, preserving ties. O(n+m) time and output space."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def majority_element(nums):
    """Find a strict majority in a sequence or return None. O(n) time and O(1) space."""
    candidate, votes = None, 0
    for item in nums:
        if votes == 0:
            candidate = item
        votes += 1 if candidate == item else -1
    # The voting pass alone cannot tell whether a majority exists.
    if sum(item == candidate for item in nums) > len(nums) // 2:
        return candidate
    return None


def second_largest(nums):
    """Second distinct largest number, or None. O(n) time and O(1) space."""
    first = second = None
    for value in nums:
        if first is None or value > first:
            second, first = first, value
        elif value != first and (second is None or value > second):
            second = value
    return second


def product_except_self(nums):
    """Return products without division. O(n) time and O(1) space beyond output."""
    result = []
    prefix = 1
    for value in nums:
        result.append(prefix)
        prefix *= value
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        result[i] *= suffix
        suffix *= nums[i]
    return result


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
        self.assertFalse(contains_duplicate(iter([1, 2, 3])))

    def test_duplicate_stops_at_first_repeat(self):
        values = iter([1, 2, 1, 3])
        self.assertTrue(contains_duplicate(values))
        self.assertEqual(next(values), 3)


if __name__ == "__main__":
    unittest.main()
