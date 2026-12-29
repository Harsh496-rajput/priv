# Contributing to Python DSA practice

Use one focused pull request per independently useful change. Keep related algorithms, tests and documentation together; don't split changes merely to increase a contribution count.

## From your own clone (Git Bash on Windows)

1. Install Git, GitHub CLI (gh) and Python 3.10+. Sign in with your own account using `gh auth login`; do not paste tokens in chat or commit secrets.
2. Start from updated main and make one feature branch:

   ```bash
   git switch main
   git pull --ff-only origin main
   git switch -c practice/meaningful-change
   ```

3. Edit the relevant code and tests. Review `git diff` and stage only intended paths. Example:

   ```bash
   git add dsa/arrays.py
   git commit -m "Add boundary tests for binary search"
   bash scripts/open-pr.sh --check "Cover binary search boundaries" "Test absent and edge elements"
   ```

4. If the checks pass, use the helper without --check. It checks the account and remote, refuses main/master and empty changes, fetches main, runs all Python tests, and asks before pushing the feature branch. It creates exactly one PR.

   ```bash
   bash scripts/open-pr.sh "Cover binary search boundaries" "Test absent and edge elements"
   ```

5. Review the PR diff and all GitHub checks. Run the tests again if the head changes. If the repository has no remote CI configured, verify the local tests and review the diff before merging manually. Do not bypass required reviews, branch rules or failing checks.

   ```bash
   gh pr view --web
   gh pr checks
   gh pr merge --squash --match-head-commit "$(git rev-parse HEAD)"
   gh pr view --json state,mergedAt,url
   ```

6. A PR only counts as merged after GitHub reports MERGED and a merge time; opened or closed unmerged PRs do not count. Keep GitHub contributions authentic and only create PRs for independently useful work.

To see the account's merged PRs: [GitHub pull request search](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3AHarsh496-rajput).

The scripts use no API secrets and do not auto-create changes, loop over PRs, or force-push. If a rate limit or conflict is reported, stop and resolve it before continuing.
