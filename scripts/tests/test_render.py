# SPDX-License-Identifier: AGPL-3.0-or-later
"""A very small ray-traced picture, when Mitsuba is there."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts"))
import brick  # noqa: E402


@unittest.skipUnless(list((brick.TOOLS / "python").glob("lib/python*/site-packages/mitsuba")), "needs ./setup.sh --render")
class TestRender(unittest.TestCase):
    def test_picture(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, str(REPO / "scripts/render.py"), "gripper", "--out", tmp, "--at", "1",
                                  "--size", "64", "48", "--quality", "4"], capture_output=True, text=True)
            self.assertEqual((run.returncode, run.stderr), (0, ""))
            self.assertGreater((Path(tmp) / "images/render.png").stat().st_size, 1000)


if __name__ == "__main__":
    unittest.main()
