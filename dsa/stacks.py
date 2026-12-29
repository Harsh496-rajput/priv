"""Stack and queue practice, questions 85, 86, 87, 88, 89, 90, 93, 96."""
from collections import deque
import unittest


def valid_parentheses(text):
    """Check a string consisting only of brackets. O(n) time/space."""
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for ch in text:
        if ch in '([{':
            stack.append(ch)
        elif ch not in pairs or not stack or stack.pop() != pairs[ch]:
            return False
    return not stack


def eval_rpn(tokens):
    """Evaluate integer RPN, dividing toward zero. O(n) time/space."""
    stack = []
    for token in tokens:
        if token not in ('+', '-', '*', '/'):
            stack.append(int(token))
            continue
        if len(stack) < 2:
            raise ValueError('Missing operand')
        b, a = stack.pop(), stack.pop()
        if token == '+':
            result = a + b
        elif token == '-':
            result = a - b
        elif token == '*':
            result = a * b
        else:
            result = (abs(a) // abs(b)) * (-1 if (a < 0) != (b < 0) else 1)
        stack.append(result)
    if len(stack) != 1:
        raise ValueError('Invalid expression')
    return stack[0]


def daily_temperatures(temperatures):
    """Days until strictly warmer, or zero. O(n) time/space."""
    answer, stack = [0] * len(temperatures), []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer


def next_greater(values):
    """Next strictly greater value to right, or None. O(n) time/space."""
    answer, stack = [None] * len(values), []
    for i in range(len(values) - 1, -1, -1):
        while stack and stack[-1] <= values[i]:
            stack.pop()
        if stack:
            answer[i] = stack[-1]
        stack.append(values[i])
    return answer


def next_smaller(values):
    """Next strictly smaller value to right, or None. O(n) time/space."""
    answer, stack = [None] * len(values), []
    for i in range(len(values) - 1, -1, -1):
        while stack and stack[-1] >= values[i]:
            stack.pop()
        if stack:
            answer[i] = stack[-1]
        stack.append(values[i])
    return answer


def stock_span(prices):
    """Consecutive days ending today with price <= today's. O(n) time/space."""
    stack, answer = [], []
    for price in prices:
        span = 1
        while stack and stack[-1][0] <= price:
            span += stack.pop()[1]
        stack.append((price, span))
        answer.append(span)
    return answer


def sliding_window_max(values, k):
    """Return maximum of each k-element window. O(n) time, O(k) extra space."""
    if k <= 0 or k > len(values):
        raise ValueError('Invalid window size')
    queue, answer = deque(), []
    for i, value in enumerate(values):
        while queue and queue[0] <= i - k:
            queue.popleft()
        while queue and values[queue[-1]] <= value:
            queue.pop()
        queue.append(i)
        if i >= k - 1:
            answer.append(values[queue[0]])
    return answer


def simplify_path(path):
    """Canonicalize an absolute Unix path lexically, not symlinks. O(n) time/space."""
    if not path.startswith('/'):
        raise ValueError('Expected absolute path')
    stack = []
    for part in path.split('/'):
        if part in ('', '.'):
            continue
        if part == '..':
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return '/' + '/'.join(stack)


class StackTests(unittest.TestCase):
    def test_brackets(self):
        self.assertTrue(valid_parentheses('{([])}'))
        self.assertTrue(valid_parentheses(''))
        for invalid in ('([)]', ']', '(', 'a'):
            self.assertFalse(valid_parentheses(invalid))

    def test_rpn(self):
        self.assertEqual(eval_rpn(['2', '1', '+', '3', '*']), 9)
        self.assertEqual(eval_rpn(['-7', '3', '/']), -2)
        self.assertEqual(eval_rpn(['2', '5', '-']), -3)
        with self.assertRaises(ValueError):
            eval_rpn(['2', '+'])
        with self.assertRaises(ZeroDivisionError):
            eval_rpn(['4', '0', '/'])

    def test_temperatures(self):
        self.assertEqual(daily_temperatures([73,74,75,71,69,72,76,73]), [1,1,4,2,1,1,0,0])
        self.assertEqual(daily_temperatures([70,70]), [0,0])
        self.assertEqual(daily_temperatures([]), [])

    def test_greater(self):
        self.assertEqual(next_greater([2,1,2,4,3]), [4,2,4,None,None])
        self.assertEqual(next_greater([2,2]), [None,None])

    def test_smaller(self):
        self.assertEqual(next_smaller([4,5,2,10,8]), [2,2,None,8,None])
        self.assertEqual(next_smaller([2,2]), [None,None])

    def test_span(self):
        self.assertEqual(stock_span([100,80,60,70,60,75,85]), [1,1,1,2,1,4,6])
        self.assertEqual(stock_span([1,1,1]), [1,2,3])

    def test_window(self):
        self.assertEqual(sliding_window_max([1,3,-1,-3,5,3,6,7],3), [3,3,5,5,6,7])
        self.assertEqual(sliding_window_max([2,2],1), [2,2])
        with self.assertRaises(ValueError):
            sliding_window_max([1], 0)

    def test_path(self):
        self.assertEqual(simplify_path('/a/./b/../../c/'), '/c')
        self.assertEqual(simplify_path('/../'), '/')
        self.assertEqual(simplify_path('/a//.../'), '/a/...')
        with self.assertRaises(ValueError):
            simplify_path('relative')


if __name__ == '__main__':
    unittest.main()
