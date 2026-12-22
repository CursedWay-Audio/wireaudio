"""The workflow rules of the engineering baseline."""
import re
import unittest
from pathlib import Path

WORKFLOWS = sorted((Path(__file__).parent.parent / ".github" / "workflows").glob("*.yml"))


class WorkflowTests(unittest.TestCase):
    def test_every_action_is_pinned_to_a_commit(self):
        unpinned = [
            f"{path.name}: {ref}"
            for path in WORKFLOWS
            for ref in re.findall(r"^\s*(?:- )?uses:\s*(\S+)", path.read_text(), re.M)
            if not ref.startswith("./") and not re.search(r"@[0-9a-f]{40}$", ref)
        ]
        self.assertEqual(unpinned, [])

    def test_every_workflow_sets_permissions_at_the_top(self):
        missing = [p.name for p in WORKFLOWS if not re.search(r"^permissions:", p.read_text(), re.M)]
        self.assertEqual(missing, [])

    def test_no_workflow_runs_on_pull_request_target(self):
        using = [p.name for p in WORKFLOWS if re.search(r"^\s*pull_request_target:", p.read_text(), re.M)]
        self.assertEqual(using, [])


if __name__ == "__main__":
    unittest.main()
