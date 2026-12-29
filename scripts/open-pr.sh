#!/usr/bin/env bash
# Open one reviewed DSA change as a PR. No looping, dummy changes or auto-merge.
set -euo pipefail
die() { printf 'Error: %s\n' "$*" >&2; exit 1; }
repo='Harsh496-rajput/priv'
base='main'
mode='open'
if [[ "${1:-}" == '--check' ]]; then mode='check'; shift; fi
[[ $# -eq 2 ]] || die 'Usage: bash scripts/open-pr.sh [--check] "PR title" "Summary of real change"'
title=$1
body=$2
[[ -n "$title" && -n "$body" ]] || die 'Title and explanation are required'
command -v git >/dev/null || die 'Install Git'
command -v python >/dev/null || die 'Install Python 3'
cd "$(git rev-parse --show-toplevel)"
branch=$(git symbolic-ref --quiet --short HEAD) || die 'Check out a feature branch'
[[ "$branch" != "$base" && "$branch" != 'master' ]] || die 'Never push main or master'
[[ -z "$(git status --porcelain)" ]] || die 'Review and commit intended files first'
remote=$(git remote get-url origin)
push_remote=$(git remote get-url --push --all origin)
case "$remote" in
  "https://github.com/$repo"|"https://github.com/$repo.git"|"git@github.com:$repo.git"|"git@github.com:$repo") ;;
  *) die 'Origin is not the expected DSA repository' ;;
esac
case "$push_remote" in
  "https://github.com/$repo"|"https://github.com/$repo.git"|"git@github.com:$repo.git"|"git@github.com:$repo") ;;
  *) die 'Push origin differs from the expected repository' ;;
esac
if [[ "$mode" == 'open' ]]; then
  command -v gh >/dev/null || die 'Install GitHub CLI'
  login=$(gh api user --jq '.login')
  [[ "${login,,}" == 'harsh496-rajput' ]] || die 'Wrong GitHub account'
  git fetch origin "$base"
fi
git rev-parse --verify "origin/$base" >/dev/null || die 'Fetch origin/main first'
git merge-base --is-ancestor "origin/$base" HEAD || die 'Update branch with latest main and resolve conflicts'
if git diff --quiet "origin/$base"...HEAD; then
  die 'No real file changes compared with main'
fi
git diff --check "origin/$base"...HEAD
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s dsa -p '*.py' -v
[[ -z "$(git status --porcelain)" ]] || die 'Tests changed working files; inspect before opening PR'
git --no-pager diff --stat "origin/$base"...HEAD
if [[ "$mode" == 'check' ]]; then
  printf 'Validated locally; no push or pull request created.\n'
  exit
fi
printf 'Review the full diff yourself. Type OPEN to push the feature branch and create one PR: '
read -r approval
[[ "$approval" == 'OPEN' ]] || die 'Cancelled'
git push --set-upstream origin "HEAD:refs/heads/$branch"
sleep 2
url=$(gh pr create --repo "$repo" --base "$base" --head "$branch" --title "$title" --body "$body")
printf 'Opened %s\n' "$url"
printf 'Review the PR and its checks, then merge separately.\n'
