"""Run with python -m unittest discover -s tests -v from the repository root."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills" / "project-kickoff"
SCRIPT = SKILL / "scripts" / "init_docs.py"
NAMES = {"PRD.md", "ARCHITECTURE.md", "STATUS.md"}


class InitDocsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "本地 项目"
        self.root.mkdir()
        self.docs = self.root / "docs"

    def invoke(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), str(self.root), *args],
            cwd=self.root.parent,
            capture_output=True,
            encoding="utf-8",
        )
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result

    def test_preview_does_not_write(self):
        result = self.invoke()
        self.assertEqual(list(self.root.iterdir()), [])
        for name in NAMES:
            self.assertIn(name, result.stdout)

    def test_create_from_packaged_templates(self):
        self.invoke("--write")
        self.assertEqual({p.name for p in self.root.iterdir()}, {"docs"})
        self.assertEqual({p.name for p in self.docs.iterdir()}, NAMES)
        for name in NAMES:
            original = (SKILL / "assets" / name).read_text(encoding="utf-8")
            self.assertEqual((self.docs / name).read_text(encoding="utf-8"), original)

    def test_partial_project_keeps_local_edits_even_on_rerun(self):
        self.docs.mkdir()
        original = self.docs / "PRD.md"
        original.write_bytes(b"locally edited\r\n")
        self.invoke("--write")
        self.assertEqual({p.name for p in self.docs.iterdir()}, NAMES)
        status = self.docs / "STATUS.md"
        status.write_bytes(b"current work")
        self.invoke("--write")
        self.assertEqual(original.read_bytes(), b"locally edited\r\n")
        self.assertEqual(status.read_bytes(), b"current work")

    def test_path_conflict_does_not_create_partial_documents(self):
        self.docs.mkdir()
        (self.docs / "STATUS.md").mkdir()
        self.invoke("--write", success=False)
        self.assertEqual(list(self.docs.iterdir()), [self.docs / "STATUS.md"])

    def test_missing_project_is_not_created(self):
        self.root = self.root / "missing"
        self.invoke("--write", success=False)
        self.assertFalse(self.root.exists())

    def test_linked_docs_cannot_write_outside_project(self):
        other = self.root.parent / "other"
        other.mkdir()
        if sys.platform == "win32":
            # Junctions do not require Windows developer mode or administrator rights.
            subprocess.run(
                ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                 "New-Item -ItemType Junction -Path docs -Target (Get-Item ../other).FullName "
                 "-ErrorAction Stop | Out-Null"],
                cwd=self.root,
                check=True,
            )
            self.addCleanup(self.docs.rmdir)
        else:
            self.docs.symlink_to(other, target_is_directory=True)
        self.invoke("--write", success=False)
        self.assertEqual(list(other.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
