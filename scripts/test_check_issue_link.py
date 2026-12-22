"""Tests for scripts/check-issue-link.sh, the body of the CI job `PR closes an issue`."""
import os
import subprocess
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parent / "check-issue-link.sh"
REPO = "CursedWay-Audio/wireaudio"


def run_check(body="", labels="", author="someone", head_ref="feature", head_repo=REPO):
    env = dict(
        os.environ,
        BODY=body,
        LABELS=labels,
        AUTHOR=author,
        HEAD_REF=head_ref,
        HEAD_REPO=head_repo,
        GITHUB_REPOSITORY=REPO,
    )
    return subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True).returncode


class CheckIssueLinkTests(unittest.TestCase):
    def test_a_closing_keyword_passes(self):
        self.assertEqual(run_check(body="Text\n\nCloses #5"), 0)

    def test_a_body_without_one_fails(self):
        self.assertEqual(run_check(body="Refs #5"), 1)

    def test_the_no_issue_label_passes(self):
        self.assertEqual(run_check(labels="bug,no-issue"), 0)

    def test_dependabot_needs_no_issue(self):
        self.assertEqual(run_check(author="dependabot[bot]"), 0)

    def test_the_generated_release_pull_request_needs_no_issue(self):
        self.assertEqual(run_check(head_ref="release/next"), 0)

    def test_a_fork_cannot_borrow_the_release_branch_name(self):
        self.assertEqual(run_check(head_ref="release/next", head_repo="x/wireaudio"), 1)


if __name__ == "__main__":
    unittest.main()
