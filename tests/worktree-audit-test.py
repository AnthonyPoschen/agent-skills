import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
import unittest


AUDIT = Path(__file__).resolve().parents[1] / "skills/git/scripts/worktree-audit.py"


class WorktreeAudit(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.env = dict(HOME=str(self.home), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1",
                        GIT_COMMITTER_DATE=f"{int(time.time()) - 30 * 86400} +0000")
        self.repo = self.home / "git/demo"
        self.trees = self.home / "worktree/demo"
        self.repo.mkdir(parents=True)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Tester")
        self.git("config", "user.email", "test@example.invalid")
        (self.repo / "file").write_text("first\n")
        (self.repo / ".gitignore").write_text("cache/\n")
        (self.repo / ".gitattributes").write_text("file filter=fixture\n")
        self.git("add", ".")
        self.git("commit", "-qm", "seed")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, env=self.env, text=True).strip()

    def audit(self, *args, cwd=None):
        result = subprocess.run([sys.executable, AUDIT, *args], cwd=cwd or self.repo,
                                env=self.env, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        return {Path(row["path"]): row for row in rows}

    def test_full_inventory_without_writes(self):
        clean = self.trees / "topic/done"
        current = self.trees / "current"
        detached = self.home / "two words\nmore"
        missing = self.trees / "gone"
        self.git("worktree", "add", "-qb", "topic/done", clean)
        self.git("worktree", "add", "-qb", "current", current)
        self.git("worktree", "add", "-qd", detached)
        self.git("worktree", "add", "-qb", "gone", missing)
        self.git("worktree", "lock", "--reason", "active\nowner", current)
        missing.rename(self.home / "moved")
        self.git("-C", detached, "commit", "-qm", "private", "--allow-empty")
        (current / "file").write_text("edits")
        self.git("-C", current, "add", "file")
        (current / "file").write_text("first\n")
        (current / "new\nfile").touch()
        (current / "cache").mkdir()
        (current / "cache/build").touch()
        self.git("config", "filter.fixture.clean", 'touch "$HOME/wrote"; cat')
        os.utime(clean / "file", (100, 100))

        def snapshot():
            return {p: p.lstat().st_ctime_ns for p in self.home.rglob("*")}

        self.env["GIT_INDEX_FILE"] = str(self.repo / ".git/index")
        before = snapshot()
        rows = self.audit(cwd=current)
        self.assertEqual(snapshot(), before)
        self.assertEqual(set(rows), {clean, current, detached, missing})
        self.assertEqual(rows[clean]["decision"], "review")
        self.assertEqual(rows[clean]["branch"], "topic/done")
        self.assertEqual(rows[clean]["base"], "refs/heads/main")
        self.assertIs(rows[clean]["ancestor"], True)
        self.assertEqual(rows[clean]["unique_commits"], 0)
        self.assertEqual(rows[clean]["commit_age_days"], 30)
        self.assertGreater(rows[clean]["size_kib"], 0)
        self.assertTrue(rows[current]["locked"])
        self.assertEqual([rows[current][key] for key in ("tracked", "untracked", "ignored")], [1, 1, 1])
        self.assertIsNone(rows[detached]["branch"])
        self.assertEqual(rows[detached]["head"], self.git("-C", detached, "rev-parse", "HEAD"))
        self.assertIs(rows[detached]["ancestor"], False)
        self.assertEqual(rows[detached]["unique_commits"], 1)
        self.assertTrue(rows[missing]["prunable"])
        self.assertIsNone(rows[missing]["tracked"])
        for path in (current, detached, missing):
            self.assertEqual(rows[path]["decision"], "hold")

    def test_idle_appearance_does_not_override_a_lock_or_another_layout(self):
        locked = self.trees / "held"
        other = self.home / "another location"
        self.git("worktree", "add", "-qb", "held", locked)
        self.git("worktree", "add", "-qb", "other", other)
        self.git("worktree", "lock", locked)
        rows = self.audit()
        self.assertEqual(rows[locked]["decision"], "hold")
        self.assertEqual(rows[other]["decision"], "hold")

    def test_unknown_base_and_unreadable_status(self):
        tree = self.trees / "task"
        self.git("worktree", "add", "-qb", "task", tree)
        row = self.audit("--base", "missing")[tree]
        self.assertIsNone(row["ancestor"])
        self.assertIsNone(row["unique_commits"])
        self.assertEqual(row["decision"], "hold")
        index = Path(self.git("-C", tree, "rev-parse", "--git-path", "index"))
        index.write_bytes(b"invalid index")
        row = self.audit("--base", "main")[tree]
        self.assertIs(row["ancestor"], True)
        self.assertIsNone(row["ignored"])
        self.assertEqual(row["decision"], "hold")

    def test_redirected_registration_stays_unknown(self):
        tree = self.trees / "task"
        self.git("worktree", "add", "-qb", "task", tree)
        moved = self.home / "elsewhere"
        tree.rename(moved)
        tree.symlink_to(moved)
        row = self.audit()[tree]
        self.assertIsNone(row["size_kib"])
        self.assertIsNone(row["tracked"])
        self.assertEqual(row["decision"], "hold")


if __name__ == "__main__":
    unittest.main()
