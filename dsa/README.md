# Python DSA Practice Hub

Goal: 200 distinct practice problems, organized by topic. Each solution should include complexity notes and executable tests.

## Available problems (90/200)

- Two sum
- Binary search
- First and last occurrence
- Search rotated sorted array
- Find peak element
- Search a sorted matrix
- Maximum subarray
- Minimum subarray sum
- Maximum product subarray
- Maximum circular subarray
- Move zeroes
- Contains duplicate
- Remove duplicates from a sorted array
- Rotate an array
- Merge sorted arrays
- Majority element
- Second largest distinct element
- Product except self

- String and hashing: [10 solutions and tests](./strings.py) (questions 31–37, 41–43)

- Stack and queue: [8 solutions and tests](./stacks.py) (questions 85–90, 93, 96)

- Dynamic programming: [10 solutions and tests](./dynamic_programming.py) (questions 156–159, 161–165, 172)

- Linked list: [10 solutions and tests](./linked_lists.py) (questions 61–65, 67, 68, 70, 71, 73)

- Graph: [11 solutions and tests](./graphs.py) (questions 131–134, 137–139, 142–145)

- Binary tree: [13 solutions and tests](./trees.py) (questions 101–113)

- Backtracking and greedy: [10 solutions and tests](./greedy.py) (questions 186–188, 192–193, 196–200)

Run the array tests from the repository root:

```sh
python dsa/arrays.py
```

Run string and hashing tests: `python dsa/strings.py`.

Run stack and queue tests: `python dsa/stacks.py`.

Run dynamic programming tests: `python dsa/dynamic_programming.py`.

Run linked list tests: `python dsa/linked_lists.py`.

Run graph tests: `python dsa/graphs.py`.

Run binary tree tests: `python dsa/trees.py`.

Run backtracking and greedy tests: `python dsa/greedy.py`.

## Design and Analysis of Algorithms revision

Use this route for a quick hands-on DAA review. It covers implemented problems, not the entire syllabus.

| Technique | Practice in this repository | What to explain in a viva |
| --- | --- | --- |
| Divide and conquer | [Binary search](./arrays.py) | Sorted input, discarded half, O(log n) time |
| Greedy | [Activity selection](./greedy.py) | Earliest finishing activity; exchange argument; O(n log n) |
| Dynamic programming | [0/1 knapsack, LCS](./dynamic_programming.py) | State, recurrence, base case, order of updates |
| Graph traversal | [BFS and DFS](./graphs.py) | Queue vs stack; adjacency list O(V+E) |
| Shortest paths | [Dijkstra and Bellman–Ford](./graphs.py) | Nonnegative weights vs negative edges, reachable negative cycles |
| Backtracking | [N-Queens](./greedy.py) | Track columns and diagonals; undo each choice |

### Try these examples

Run from the repository root. Each assertion checks the expected answer and is a starting point for a manual dry run.

```python
from dsa.arrays import binary_search
from dsa.greedy import activity_selection, n_queens
from dsa.dynamic_programming import knapsack, lcs_length
from dsa.graphs import dijkstra, bellman_ford

assert binary_search([1, 4, 7, 10], 7) == 2
assert activity_selection([(1, 3), (2, 4), (3, 5), (5, 7)]) == [
    (1, 3), (3, 5), (5, 7)
]
assert knapsack([2, 3, 4], [3, 4, 5], 5) == 7
assert lcs_length("ABCBDAB", "BDCABA") == 4
assert dijkstra({"A": [("B", 4), ("C", 1)], "C": [("B", 2)]}, "A") == {
    "A": 0, "C": 1, "B": 3
}
assert bellman_ford(["A", "B", "C"], [("A", "B", 4), ("A", "C", 5),
                    ("B", "C", -2)], "A") == {"A": 0, "B": 4, "C": 2}
assert sorted(n_queens(4)) == [(1, 3, 0, 2), (2, 0, 3, 1)]
```

For knapsack, write the capacity table after each item and explain why scanning capacity backward prevents using the same item twice. For shortest paths, trace distance updates and distinguish an unreachable vertex from a negative cycle. For N-Queens, draw the search tree until the first solution and mark rejected branches.

Apply the same method to other problems: predict a result on paper, run the test, then explain the invariant and complexity. The repository does not yet cover every DAA topic.

## Planned curriculum

| Topic | Target |
| --- | ---: |
| Arrays and searching | 30 |
| Strings and hashing | 30 |
| Linked lists | 20 |
| Stacks and queues | 20 |
| Trees and heaps | 30 |
| Graphs | 25 |
| Dynamic programming | 30 |
| Backtracking and greedy algorithms | 15 |
| Total | 200 |

Targets are planned, not completed problems. No external dependencies are needed for these modules.
