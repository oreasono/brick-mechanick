# SPDX-License-Identifier: AGPL-3.0-or-later
"""The checks must pass a good gear pair and catch each way of breaking it. Needs the tools from ./setup.sh."""
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS))
import check  # noqa: E402
from brick import Model, mul, rot, slide, spin  # noqa: E402

ALONG_X = ((0, 0, 1), (1, 0, 0), (0, 1, 0))      # a beam lying along X with its holes along Z
AXLE_Z = ((0, 1, 0), (0, 0, 1), (1, 0, 0))       # an axle along Z


def gears(ratio=-1 / 3, apart=0, block=False, inputs=True, shift=0, phase=22.5):
    """8 teeth drive 24, on two axles in a beam."""
    m = Model("Gear pair", author="Test")
    m.part("frame", "32524", 71, (0, 0, 0), ALONG_X)
    if block:
        m.part("frame", "3005", 4, (40, -20, 20))
    half = rot("z", phase)              # every gear has a tooth on its own X axis: turn one shaft by half a tooth
    m.part("small", "3705", 0, (0, 0, 10), mul(half, AXLE_Z))
    m.part("small", "3647", 71, (0, 0, 20), half)
    m.part("big", "3705", 0, (40 + shift, 0, 10), AXLE_Z)
    m.part("big", "3648b", 71, (40 + shift, 0, 20))
    m.move("small", lambda t: spin("z", 360 * t))
    m.move("big", lambda t: spin("z", 360 * ratio * t, through=(40, 0, 0)))
    if apart:
        m.move("big", lambda t: slide(y=-apart * t))
    return m, {"small": "hand"} if inputs else None


def worm(way):
    """A worm lying along X above a 24-tooth gear: five turns move the gear by 75 degrees."""
    m = Model("Worm", author="Test")
    m.part("worm", "4716", 0, (0, -40, 0), rot("y", 90))
    m.part("gear", "3648b", 71, (0, 0, 0))
    m.move("worm", lambda t: spin("x", 360 * 5 * t, through=(0, -40, 0)))
    m.move("gear", lambda t: spin("z", way * 75 * t))
    return m, {"worm": "hand"}


@unittest.skipUnless(check.WORKER.is_file(), "the tools from ./setup.sh are not installed")
class TestCheck(unittest.TestCase):
    def run_check(self, *flags, build=gears, steps=19, **what):
        with tempfile.TemporaryDirectory() as tmp:
            m, inputs = build(**what)
            with redirect_stdout(io.StringIO()):
                m.save(tmp, steps=steps, inputs=inputs)
            run = subprocess.run([sys.executable, str(SCRIPTS / "check.py"), tmp, *flags], capture_output=True, text=True)
            self.assertIn(run.returncode, (0, 1), run.stderr)
            report = json.loads((Path(tmp) / "report.json").read_text())
            self.assertEqual(run.returncode == 1, bool(report["fix"]))
            return " | ".join(report["fix"]), report

    def test_good(self):
        fix, report = self.run_check()
        self.assertEqual(fix, "")
        self.assertEqual(set(report["done"]), {"basic", "assembly", "motion", "collisions"})

    def test_wrong_ratio(self):
        self.assertIn("[motion]", self.run_check("--quick", ratio=-1 / 2)[0])

    def test_wrong_direction(self):
        self.assertIn("[motion]", self.run_check("--quick", ratio=1 / 3)[0])

    def test_comes_apart(self):
        self.assertIn("[motion]", self.run_check("--quick", apart=30)[0])

    def test_nothing_drives_it(self):
        self.assertIn("does not say what drives", " ".join(self.run_check("--quick", inputs=False)[1]["look"]))

    def test_clash(self):
        self.assertIn("[collisions]", self.run_check(block=True)[0])

    def test_teeth_on_teeth(self):
        self.assertRegex(self.run_check(phase=0)[0], r"\[collisions\].*turn all of small by -?22.5 degrees")

    def test_worm_direction(self):
        self.assertEqual(self.run_check("--quick", build=worm, steps=121, way=-1)[0], "")
        self.assertIn("gears slip", self.run_check("--quick", build=worm, steps=121, way=1)[0])

    def test_loose(self):
        self.assertIn("[assembly]", self.run_check("--quick", shift=7)[0])


if __name__ == "__main__":
    unittest.main()
