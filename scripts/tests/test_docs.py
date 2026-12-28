# SPDX-License-Identifier: AGPL-3.0-or-later
"""The example in the guide must work as printed, and pass every check when the tools are there."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import check  # noqa: E402


class TestDocs(unittest.TestCase):
    def test_example(self):
        text = (REPO / "docs/parts-and-joints.md").read_text(encoding="utf-8")
        code = next(c for c in re.findall(r"```python\n(.*?)```", text, re.S) if "m.save" in c)
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "work/barrier"
            folder.mkdir(parents=True)
            (Path(tmp) / "scripts").symlink_to(REPO / "scripts")
            (folder / "design.py").write_text(code, encoding="utf-8")
            for command in ("design.py", ""):
                run = subprocess.run([sys.executable, *([str(folder / command)] if command else [str(REPO / "scripts/check.py"), str(folder)])],
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
            if check.WORKER.is_file():
                self.assertNotIn("Look at", run.stdout)

    def test_links(self):
        for page in [*REPO.glob("*.md"), *REPO.glob("docs/*.md")]:
            for target in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
                if "://" not in target:
                    self.assertTrue((page.parent / target).exists(), f"{page.name}: {target}")


if __name__ == "__main__":
    unittest.main()
