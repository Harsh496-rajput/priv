"""Linked list practice, questions 61–65, 67, 68, 70, 71, 73."""
from dataclasses import dataclass
import unittest


@dataclass(eq=False)
class Node:
    value: int
    next: 'Node | None' = None


def reverse_list(head):
    """Reverse links in place. O(n) time, O(1) space."""
    previous = None
    while head:
        head.next, previous, head = previous, head, head.next
    return previous


def middle_node(head):
    """Return second middle for even length. O(n) time, O(1) space."""
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow


def cycle_entry(head):
    """Return first cycle node or None, using Floyd's algorithm. O(n)/O(1)."""
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            start = head
            while start is not slow:
                start, slow = start.next, slow.next
            return start
    return None


def has_cycle(head):
    """Detect a cycle in O(n) time and O(1) space."""
    return cycle_entry(head) is not None


def merge_sorted(a, b):
    """Merge disjoint sorted lists by relinking. O(n+m) time, O(1) extra space."""
    dummy = tail = Node(0)
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def remove_nth_from_end(head, n):
    """Remove 1-based n-th from end, rejecting invalid n. O(n) time/O(1) space."""
    if n < 1:
        raise ValueError('n must be positive')
    dummy = Node(0, head)
    slow = fast = dummy
    for _ in range(n):
        fast = fast.next
        if fast is None:
            raise ValueError('n exceeds list length')
    while fast.next:
        slow, fast = slow.next, fast.next
    slow.next = slow.next.next
    return dummy.next


def deduplicate_sorted(head):
    """Retain one occurrence per distinct sorted value. O(n) time/O(1) space."""
    cur = head
    while cur and cur.next:
        if cur.value == cur.next.value:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return head


def intersection(a, b):
    """Find shared node by identity in acyclic lists. O(n+m) time/O(1) space."""
    p, q = a, b
    while p is not q:
        p = p.next if p else b
        q = q.next if q else a
    return p


def is_palindrome(head):
    """Check values without changing the list. O(n) time/O(n) space."""
    values = []
    while head:
        values.append(head.value)
        head = head.next
    return values == values[::-1]


def swap_pairs(head):
    """Swap adjacent nodes by relinking. O(n) time/O(1) space."""
    dummy = prev = Node(0, head)
    while prev.next and prev.next.next:
        a, b = prev.next, prev.next.next
        prev.next, a.next, b.next = b, b.next, a
        prev = a
    return dummy.next


def _list(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def _values(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


class LinkedTests(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(_values(reverse_list(_list([1,2,3]))), [3,2,1])
        self.assertIsNone(reverse_list(None))

    def test_middle(self):
        self.assertEqual(middle_node(_list([1,2,3,4])).value, 3)
        self.assertIsNone(middle_node(None))

    def test_cycle(self):
        self.assertFalse(has_cycle(_list([1,2])))
        node = Node(3); node.next = node
        self.assertTrue(has_cycle(node))
        self.assertIs(cycle_entry(node), node)
        head = Node(1, Node(2, node))
        self.assertIs(cycle_entry(head), node)

    def test_merge(self):
        self.assertEqual(_values(merge_sorted(_list([1,3]), _list([1,2]))), [1,1,2,3])
        self.assertIsNone(merge_sorted(None,None))

    def test_remove(self):
        self.assertEqual(_values(remove_nth_from_end(_list([1,2,3]), 3)), [2,3])
        self.assertIsNone(remove_nth_from_end(Node(1), 1))
        with self.assertRaises(ValueError):
            remove_nth_from_end(Node(1),2)

    def test_dedup(self):
        self.assertEqual(_values(deduplicate_sorted(_list([1,1,2,2,3]))), [1,2,3])
        self.assertIsNone(deduplicate_sorted(None))

    def test_intersection(self):
        common = Node(4,Node(5))
        self.assertIs(intersection(Node(1,common), Node(2,Node(3,common))),common)
        self.assertIsNone(intersection(Node(1),Node(1)))

    def test_palindrome(self):
        head = _list([1,2,1])
        self.assertTrue(is_palindrome(head))
        self.assertEqual(_values(head),[1,2,1])
        self.assertFalse(is_palindrome(_list([1,2])))
        self.assertTrue(is_palindrome(None))

    def test_swap(self):
        self.assertEqual(_values(swap_pairs(_list([1,2,3,4,5]))),[2,1,4,3,5])
        self.assertIsNone(swap_pairs(None))


if __name__ == '__main__':
    unittest.main()
