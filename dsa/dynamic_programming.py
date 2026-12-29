"""Dynamic programming practice, questions 156–159, 161–165, 172."""
import unittest
from functools import lru_cache


def climbing_stairs(n):
    """Count 1/2-step paths to n (0 has one empty path). O(n) time/O(1) space."""
    if n < 0:
        raise ValueError('Expected nonnegative n')
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a+b
    return a


def fibonacci(n):
    """Memoized F(n). O(n) time/space; recursion depth limits large n."""
    if n < 0:
        raise ValueError('Expected nonnegative n')
    @lru_cache(maxsize=None)
    def solve(i):
        return i if i < 2 else solve(i-1) + solve(i-2)
    return solve(n)


def min_cost_stairs(cost):
    """Start at step 0 or 1 and reach beyond last step. O(n) time/O(1) space."""
    prev2, prev1 = 0, 0
    for i in range(2, len(cost)+1):
        prev2, prev1 = prev1, min(prev1+cost[i-1], prev2+cost[i-2])
    return prev1


def house_robber(values):
    """Maximum nonadjacent value sum; choosing none is allowed. O(n) time/O(1) space."""
    prev2, prev1 = 0, 0
    for value in values:
        prev2, prev1 = prev1, max(prev1, prev2+value)
    return prev1


def _coins(coins, amount):
    coins = tuple(coins)
    if amount < 0 or any(c <= 0 for c in coins):
        raise ValueError('Use positive coin values and nonnegative amount')
    return sorted(set(coins))


def coin_change_min(coins, amount):
    """Unlimited coins; minimum count or -1. O(amount*k) time/O(amount) space."""
    coins = _coins(coins, amount)
    dp = [0] + [amount+1]*amount
    for i in range(1, amount+1):
        for coin in coins:
            if coin > i:
                break
            dp[i] = min(dp[i], dp[i-coin]+1)
    return dp[amount] if dp[amount] <= amount else -1


def coin_change_combinations(coins, amount):
    """Count unordered combinations of unlimited coins. O(amount*k) time/O(amount) space."""
    coins = _coins(coins, amount)
    dp = [1] + [0]*amount
    for coin in coins:
        for i in range(coin, amount+1):
            dp[i] += dp[i-coin]
    return dp[amount]


def lis_length(values):
    """Longest strictly increasing subsequence. O(n²) time/O(n) space."""
    dp = [1]*len(values)
    for i, value in enumerate(values):
        for j in range(i):
            if values[j] < value:
                dp[i] = max(dp[i], dp[j]+1)
    return max(dp, default=0)


def lcs_length(first, second):
    """Longest common subsequence length. O(n*m) time/O(m) space."""
    prev = [0]*(len(second)+1)
    for a in first:
        curr = [0]
        for j, b in enumerate(second, 1):
            curr.append(prev[j-1]+1 if a == b else max(prev[j], curr[j-1]))
        prev = curr
    return prev[-1]


def edit_distance(first, second):
    """Levenshtein insert/delete/replace distance. O(n*m) time/O(m) space."""
    prev = list(range(len(second)+1))
    for i, a in enumerate(first, 1):
        curr = [i]
        for j, b in enumerate(second, 1):
            curr.append(min(prev[j]+1, curr[j-1]+1, prev[j-1]+(a != b)))
        prev = curr
    return prev[-1]


def knapsack(weights, values, capacity):
    """0/1 knapsack using a descending capacity scan. O(n*capacity) time/O(capacity) space."""
    if len(weights) != len(values) or capacity < 0 or any(w <= 0 for w in weights):
        raise ValueError('Expected paired items, positive weights and nonnegative capacity')
    dp = [0]*(capacity+1)
    for w, v in zip(weights, values):
        for c in range(capacity,w-1,-1):
            dp[c] = max(dp[c],dp[c-w]+v)
    return dp[capacity]


class DPTests(unittest.TestCase):
    def test_stairs(self):
        self.assertEqual([climbing_stairs(n) for n in range(6)], [1,1,2,3,5,8])
        with self.assertRaises(ValueError):
            climbing_stairs(-1)

    def test_fibonacci(self):
        self.assertEqual([fibonacci(n) for n in range(7)], [0,1,1,2,3,5,8])
        self.assertEqual(fibonacci(100),354224848179261915075)

    def test_cost(self):
        self.assertEqual(min_cost_stairs([10,15,20]),15)
        self.assertEqual(min_cost_stairs([]),0)

    def test_robber(self):
        self.assertEqual(house_robber([2,7,9,3,1]),12)
        self.assertEqual(house_robber([]),0)
        self.assertEqual(house_robber([-3,-2]),0)

    def test_coin_min(self):
        self.assertEqual(coin_change_min([1,2,5],11),3)
        self.assertEqual(coin_change_min([2],3),-1)
        self.assertEqual(coin_change_min([],0),0)
        with self.assertRaises(ValueError):
            coin_change_min([0],2)

    def test_coin_combos(self):
        self.assertEqual(coin_change_combinations([1,2,5],5),4)
        self.assertEqual(coin_change_combinations([1,1,2],2),2)
        self.assertEqual(coin_change_combinations([],0),1)

    def test_lis(self):
        self.assertEqual(lis_length([10,9,2,5,3,7,101,18]),4)
        self.assertEqual(lis_length([2,2]),1)
        self.assertEqual(lis_length([]),0)

    def test_lcs(self):
        self.assertEqual(lcs_length('abcde','ace'),3)
        self.assertEqual(lcs_length('abc','def'),0)
        self.assertEqual(lcs_length('','xyz'),0)

    def test_edit(self):
        self.assertEqual(edit_distance('horse','ros'),3)
        self.assertEqual(edit_distance('kitten','sitting'),3)
        self.assertEqual(edit_distance('','abc'),3)

    def test_knapsack(self):
        self.assertEqual(knapsack([1,3,4,5],[1,4,5,7],7),9)
        self.assertEqual(knapsack([2],[3],4),3)
        self.assertEqual(knapsack([],[],0),0)
        with self.assertRaises(ValueError):
            knapsack([0],[3],4)


if __name__ == '__main__':
    unittest.main()
