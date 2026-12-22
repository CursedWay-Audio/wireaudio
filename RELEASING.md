# Releasing

Versions and `CHANGELOG.md` are generated from the Conventional Commit titles on `main`.

1. `release-pr.yml` runs daily and on demand (`gh workflow run release-pr.yml`; add
   `-f dry_run=true` to only print the plan). It runs `scripts/release-pr.sh`, which opens or
   updates the pull request `chore(release): vX.Y.Z` from the branch `release/next`.
2. Merging that pull request is the owner's decision.
3. `release-tag.yml` then tags the merge commit `vX.Y.Z`. Nothing builds or publishes
   artifacts from the tag.

The version stays below 1.0: `release-pr.sh` refuses a major version of 1 or more unless the
repository root holds a non-empty `STABLE` file.

Both workflows need the organisation secret `RELEASE_TOKEN` (contents and pull-request write)
to be available to this repository. Without it they print a warning and do nothing.
