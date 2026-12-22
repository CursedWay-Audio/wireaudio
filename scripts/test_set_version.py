"""Tests for scripts/set-version.sh: only the workspace version changes."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parent / "set-version.sh"
MANIFEST = """[workspace]
members = ["crates/a"]

[workspace.package]
version = "0.1.0"
edition = "2021"

[workspace.dependencies]
libc = { version = "0.2" }
"""


class SetVersionTests(unittest.TestCase):
    def run_script(self, *args):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bin").mkdir()
            (root / "Cargo.toml").write_text(MANIFEST)
            cargo = root / "bin" / "cargo"
            cargo.write_text('#!/usr/bin/env bash\necho "$*" >> cargo-calls\n')
            cargo.chmod(0o755)
            env = dict(os.environ, PATH=f"{root / 'bin'}{os.pathsep}{os.environ['PATH']}")
            result = subprocess.run(
                ["bash", str(SCRIPT), *args], cwd=root, env=env, capture_output=True, text=True
            )
            calls = root / "cargo-calls"
            return result, (root / "Cargo.toml").read_text(), calls.read_text() if calls.exists() else ""

    def test_sets_the_workspace_version_and_refreshes_the_lockfile(self):
        result, manifest, calls = self.run_script("0.2.0")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(manifest, MANIFEST.replace('"0.1.0"', '"0.2.0"'))
        self.assertEqual(calls, "update --workspace --quiet\n")

    def test_no_argument_changes_nothing(self):
        result, manifest, calls = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(manifest, MANIFEST)
        self.assertEqual(calls, "")


if __name__ == "__main__":
    unittest.main()
