#!/usr/bin/env bash
set -euo pipefail

# Run from a clean checkout of a trusted publishing branch. Only a validated,
# fast-forward update is allowed; never overwrite a concurrent main commit.
test "$(git rev-parse --is-inside-work-tree)" = true
test -z "$(git status --porcelain)" || { echo 'Working tree must be clean.' >&2; exit 1; }
git fetch --no-tags origin main
base=$(git rev-parse refs/remotes/origin/main)
head=$(git rev-parse HEAD)
git merge-base --is-ancestor "$base" "$head" || { echo 'Publishing branch must include the current main branch.' >&2; exit 1; }
test "$base" != "$head" || { echo 'No changes to publish.' >&2; exit 1; }

echo "Validating publishing tree $head against main $base"
python3 scripts/check_site.py

# All branch changes are represented by one commit on the verified main parent.
tree=$(git rev-parse "$head^{tree}")
commit=$(printf '%s\n' 'Publish validated article and assets' | git -c user.name='github-actions[bot]' -c user.email='41898282+github-actions[bot]@users.noreply.github.com' commit-tree "$tree" -p "$base")
git push origin "$commit:refs/heads/main"
echo "Published validated tree as $commit"
