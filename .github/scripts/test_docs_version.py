import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from docs_version import bump


class VersionBumpTests(unittest.TestCase):
    def test_patch_for_documentation(self):
        self.assertEqual(bump((0, 1, 0), ["docs: improve onboarding"]), (0, 1, 1))

    def test_feature_with_scope(self):
        messages = iter(["docs: improve guide", "feat(projects): add guide"])
        self.assertEqual(bump((0, 1, 2), messages), (0, 2, 0))

    def test_breaking_change_takes_precedence(self):
        self.assertEqual(
            bump((0, 2, 3), ["feat: add guide", "docs!: remove old process"]),
            (1, 0, 0),
        )
        self.assertEqual(
            bump((1, 2, 3), ["docs: revise policy\n\nBREAKING CHANGE: new rules"]),
            (2, 0, 0),
        )

    def test_body_text_does_not_count_as_feature_header(self):
        self.assertEqual(
            bump((1, 2, 3), ["docs: improve guide\n\nfeat: example"]), (1, 2, 4)
        )


class GitVersionTests(unittest.TestCase):
    def test_initial_release_and_later_feature(self):
        script = Path(__file__).with_name("docs_version.py").resolve()
        with tempfile.TemporaryDirectory() as directory:
            def git(*args):
                return subprocess.check_output(
                    ["git", "-C", directory, *args], text=True, stderr=subprocess.PIPE
                ).strip()

            git("init")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.com")
            git("commit", "--allow-empty", "-m", "docs: initial")
            before = git("rev-parse", "HEAD")

            def version(head):
                env = dict(os.environ, BEFORE=before, HEAD_SHA=head)
                return subprocess.check_output(
                    ["python3", str(script)], cwd=directory, env=env, text=True
                ).strip()

            self.assertEqual(version(before), "v0.1.0")
            git("tag", "v0.1.0")
            self.assertEqual(version(before), "v0.1.0")
            git("commit", "--allow-empty", "-m", "feat: add a project guide")
            self.assertEqual(version(git("rev-parse", "HEAD")), "v0.2.0")


if __name__ == "__main__":
    unittest.main()
