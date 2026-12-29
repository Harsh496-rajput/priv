# priv — Python DSA practice

A work-in-progress Python data structures and algorithms practice repository.

- [200-question practice sheet](dsa/QUESTIONS.md): topic-wise problem prompts, not a complete solution set.
- [Practice roadmap](dsa/README.md): implemented problems and planned curriculum.
- [Array solutions and unit tests](dsa/arrays.py): five starter algorithms with complexity notes.
- [Dynamic programming solutions and tests](dsa/dynamic_programming.py): 10 problems (questions 156–159, 161–165, 172).
- [Stack and queue solutions and tests](dsa/stacks.py): 8 problems (questions 85–90, 93, 96).
- [String and hashing solutions and tests](dsa/strings.py): 10 problems (questions 31–37, 41–43).

- [Linked list solutions and tests](dsa/linked_lists.py): 10 problems (questions 61–65, 67, 68, 70, 71, 73).

- [Graph solutions and tests](dsa/graphs.py): 11 problems (questions 131–134, 137–139, 142–145).

- [Binary tree solutions and tests](dsa/trees.py): 13 problems (questions 101–113).

- [Backtracking and greedy solutions and tests](dsa/greedy.py): 10 problems (questions 186–188, 192–193, 196–200).

## Run the starter tests

From the repository root, using Python 3:

```sh
python dsa/arrays.py
```

Run string and hashing tests: `python dsa/strings.py`.

Run linked list tests: `python dsa/linked_lists.py`.

Run graph tests: `python dsa/graphs.py`.

Run binary tree tests: `python dsa/trees.py`.

Run backtracking and greedy tests: `python dsa/greedy.py`.

Run the complete suite with `python -m unittest discover -s dsa -p '*.py'`.

No third-party packages are required for these tests.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the tested feature-branch and pull-request workflow.
