#!/usr/bin/env bash
# The CI job `PR closes an issue`. Reads BODY, LABELS (comma separated), AUTHOR, HEAD_REF,
# HEAD_REPO and GITHUB_REPOSITORY. Dependabot's pull requests and the generated release pull
# request have no issue to close.
set -euo pipefail

if [[ "${AUTHOR:-}" == "dependabot[bot]" ]]; then
  echo "Dependabot pull request: no issue needed."
  exit 0
fi
if [[ "${HEAD_REF:-}" == "release/next" && "${HEAD_REPO:-}" == "${GITHUB_REPOSITORY:-}" ]]; then
  echo "Release pull request: no issue needed."
  exit 0
fi
if echo "${LABELS:-}" | tr ',' '\n' | grep -x 'no-issue' >/dev/null; then
  echo "no-issue label present: skipping the link check."
  exit 0
fi
if echo "${BODY:-}" | grep -iE '(close|closes|closed|fix|fixes|fixed|resolve|resolves|resolved) +#[0-9]+' >/dev/null; then
  echo "PR links an issue."
  exit 0
fi
echo "::error::PR body must close an issue (e.g. 'Closes #123') so it auto-closes on merge. Add the keyword or apply the 'no-issue' label."
exit 1
