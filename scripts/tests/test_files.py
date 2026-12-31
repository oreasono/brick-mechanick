# SPDX-License-Identifier: AGPL-3.0-or-later
"""The scripts that need no installed tools: building, printed parts, STL, wiring, driving and the order list."""
import csv
import io
import json
import math
import struct
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import brick  # noqa: E402
import drive  # noqa: E402
import order  # noqa: E402
import power  # noqa: E402
import stl  # noqa: E402


def box(x, y, z):
    p = [(a * x, b * y, c * z) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    quads = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return [t for a, b, c, d in quads for t in ((p[a], p[b], p[c]), (p[a], p[c], p[d]))]


def write_stl(path, faces):
    path.write_bytes(bytes(80) + struct.pack("<I", len(faces)) +
                     b"".join(struct.pack("<12f2x", 0, 0, 0, *(v for p in f for v in p)) for f in faces))


class TestFiles(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(redirect_stdout(io.StringIO()))

    def test_library_module_survives_a_round_trip(self):
        m = brick.Model("Two claws")
        m.use("gripper", at=(0, 0, 0), name="left")
        m.use("gripper", at=(400, 0, 0), name="right", time=lambda t: 1 - t)
        m.save(self.tmp, inputs={})
        again, one = brick.load(self.tmp), brick.load(brick.source_folder("gripper"))
        self.assertEqual(sum(again.bom().values()), 2 * sum(one.bom().values()))
        for t in (0, 1):
            for a, b in zip(m.placed(t), again.placed(t)):
                self.assertLess(max(abs(x - y) for x, y in zip(a[3], b[3])), 0.001)

    def test_positions_between_the_saved_ones(self):
        a = brick.spin("z", 10, through=(50, 20, 0))
        b = brick.then(brick.spin("z", 50, through=(50, 20, 0)), brick.slide(z=8))
        want = brick.then(brick.spin("z", 20, through=(50, 20, 0)), brick.slide(z=2))
        got = brick.between(a, b, 0.25)
        for x, y in zip((*got[0], got[1]), (*want[0], want[1])):
            self.assertLess(max(abs(p - q) for p, q in zip(x, y)), 1e-6)
        m = brick.Model("Twice as fine")
        m.use("chain-drive", name="chain")
        m.save(self.tmp, steps=144, repeat="loop")
        spins = [brick.load(self.tmp).poses["chain: rear gear"](k / 144) for k in range(144)]
        self.assertGreater(len({tuple(round(v, 4) for row in turn for v in row) for turn, _ in spins}), 90)

    def test_stl(self):
        facts, fix = stl.inspect(box(8, 16, 4))
        self.assertEqual((facts["size_mm"], fix), ([8, 16, 4], []))
        self.assertAlmostEqual(facts["volume_cm3"], 0.512)
        self.assertTrue(stl.inspect(box(8, 16, 4)[1:])[1])
        self.assertTrue(stl.inspect([f[::-1] for f in box(8, 16, 4)])[1])
        self.assertTrue(stl.inspect(box(0.008, 0.016, 0.004))[1])

    def test_printed_part(self):
        write_stl(self.tmp / "hook.stl", box(8, 16, 4))
        m = brick.Model("Hook")
        m.printed("print-hook", self.tmp / "hook.stl")
        m.part("hook", "print-hook", 4, (0, 0, 0))
        m.save(self.tmp / "out", steps=2)
        again = brick.load(self.tmp / "out")
        self.assertEqual(again.bom(), {("print-hook", 4): 1})
        points = [p for f in again.printed_parts["print-hook"] for p in f]
        self.assertEqual([min(p[i] for p in points) for i in range(3)], [0, -10, 0])     # Z up becomes -Y, 2.5 LDU a mm
        self.assertEqual([max(p[i] for p in points) for i in range(3)], [20, 0, 40])
        with (self.tmp / "out/parts.csv").open() as f:
            self.assertEqual(next(csv.DictReader(f))["name"], "3D-printed part")

    def test_order(self):
        pages = [{"total": 2, "parts": [{"part_id": "3001", "alias_ids": ["3001a"], "color_codes": [4, 1]}]},
                 {"total": 2, "parts": [{"part_id": "3002", "alias_ids": [], "color_codes": [4]}]}]
        rows = order.compare({("3001a", 4): 2, ("3002", 1): 1, ("9999", 4): 1, ("print-x", 4): 1}, order.catalogue(pages), {"print-x"})
        self.assertEqual({r[0]: r[4] for r in rows},
                         {"3001a": "match", "3002": "other_colour", "9999": "not_listed", "print-x": "printed"})
        with self.assertRaises(ValueError):
            order.catalogue(pages[:1])

    def test_reuse_keeps_exact_colours_and_quantities(self):
        old = {("3001", 1): 4, ("3002", 4): 2}
        new = {("3001", 1): 3, ("3002", 1): 2}
        self.assertEqual(order.inventory_delta(old, new),
                         {"reuse_max": {("3001", 1): 3}, "additional": {("3002", 1): 2},
                          "unused": {("3001", 1): 1, ("3002", 4): 2}})
        self.assertEqual(order.inventory_delta({}, new)["additional"], new)
        for n in (-1, True, 0.5):
            with self.assertRaises(ValueError):
                order.inventory_delta(old, {("3001", 1): n})

    def test_coverage_counts_pieces_and_design_numbers(self):
        # Two catalogue numbers for one design alias, with several colours and quantities.
        stock = order.catalogue([{"total": 2, "parts": [
            {"part_id": "A", "alias_ids": ["3001a"], "color_codes": [4]},
            {"part_id": "B", "alias_ids": ["3001A"], "color_codes": [4, 15]}]}])
        rows = order.compare({("3001a", 4): 2, ("3001a", 1): 7, ("9999", 4): 1,
                              ("9999", 14): 2, ("print-x", 4): 5}, stock, {"print-x"})
        self.assertEqual(order.coverage(rows), {"listed_pieces": 9, "total_pieces": 12,
                         "listed_numbers": 1, "total_numbers": 2, "printed_pieces": 5})
        self.assertIn("3 x 9999 not listed", order.summary(rows, True))
        self.assertIn("0/0 (n/a)", order.summary([r for r in rows if r[4] == "printed"], True))
        self.assertEqual(order.coverage([])["total_pieces"], 0)

    def test_colour_option_preserves_the_order_file(self):
        model = brick.Model("Order example")
        model.part("base", "3001", 1, at=(0, 0, 0))
        model.part("base", "3001", 4, at=(0, 24, 0))
        model.save(self.tmp, inputs={})
        page = self.tmp / "catalogue.json"
        page.write_text(json.dumps({"total": 1, "parts": [{"part_id": "3001", "color_codes": [4]}]}),
                        encoding="utf-8-sig")
        args = ["order.py", str(self.tmp), "--pages", str(page)]
        with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()) as stdout:
            self.assertEqual(order.main(), 0)
        self.assertIn("by part number and colour\nmatch: 1 parts, other_colour: 1 parts", stdout.getvalue())
        expected = (self.tmp / "order.csv").read_bytes()
        self.assertIn(b"other_colour", expected)
        for option in ("--ignore-colour", "--ignore-color"):
            with patch.object(sys, "argv", args + [option]), redirect_stdout(io.StringIO()) as stdout:
                self.assertEqual(order.main(), 0)
            self.assertIn("2/2 (100.0%)", stdout.getvalue())
            self.assertIn("1/1 (100.0%)", stdout.getvalue())
            self.assertIn("Only in another colour: 1 pieces", stdout.getvalue())
            self.assertEqual((self.tmp / "order.csv").read_bytes(), expected)

    def test_catalogue_pages_in_any_order(self):
        # "page-*.json" hands over page 10 before page 2
        pages = {f"page-{k + 1}": {"total": 12, "next_offset": k + 1 if k < 11 else None,
                                   "parts": [{"part_id": str(k), "color_codes": [4]}]} for k in range(12)}
        self.assertNotEqual(sorted(pages), list(pages))
        self.assertEqual(len(order.catalogue([pages[name] for name in sorted(pages)])), 12)
        for name in pages:
            with self.subTest(missing=name), self.assertRaises(ValueError):
                order.catalogue([page for other, page in pages.items() if other != name])

    def test_inconsistent_catalogue_cannot_report_full_coverage(self):
        first = {"total": 2, "offset": 0, "next_offset": 1, "parts": [{"part_id": "3001"}]}
        last = {"total": 2, "offset": 1, "next_offset": None, "parts": [{"part_id": "3002"}]}
        self.assertEqual(len(order.catalogue([first, last])), 2)
        for change in ({"offset": 0}, {"total": 3}, {"parts": first["parts"]}, {"next_offset": 2}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                order.catalogue([first, dict(last, **change)])
        with self.assertRaises(ValueError):
            order.catalogue([first, dict(last, next_offset=2), dict(last, offset=2, parts=[])])

    def wiring(self, **motor):
        return {"box": {"part": "1", "kind": "battery", "volts": 9, "max_ma": 900, "source": "data sheet",
                        "ports": {"A": {"plug": "PF", "for": ["motor"], "max_ma": 800, "at": [0, 0, 0]}}},
                "motor": {"part": "2", "kind": "motor", "from": "box A", "plug": "PF", "volts_ok": [4.5, 9], "peak_ma": 700,
                          "cable_mm": 200, "at": [300, 0, 0], "torque_ncm": 3, "needs_ncm": 2, "source": "measured", **motor}}

    def test_power(self):
        bom = {("1", 0): 1, ("2", 0): 1}
        self.assertEqual(power.check(self.wiring(), bom)[0], [])
        for change in (dict(peak_ma=850), dict(plug="PU"), dict(needs_ncm=5), dict(needs_ncm=None), dict(cable_mm=125),
                       dict(volts_ok=[3, 5]), dict(source=""), dict(part="7"), {"from": "box B"}, dict(kind="light")):
            self.assertTrue(power.check(self.wiring(**change), bom)[0], change)

    def run_of(self, commands, slip=1.0):
        frames, x = [], 0.0
        for d in commands:
            frames.append({"key": {1: "forward", -1: "back", 0: ""}[d], "drive": d, "body_mm": x,
                           "wheel_deg": [math.degrees(x / 20) * slip]})
            x += d * 3
        return {"wheel_radius_mm": [20], "keys": {"forward": 1, "back": -1}, "frames": frames}

    def test_drive(self):
        good = [0, 1, 1, 0, -1, -1, 0, 0]
        self.assertEqual(drive.check(self.run_of(good)), [])
        self.assertTrue(drive.check(self.run_of(good, slip=1.2)))
        self.assertTrue(drive.check(self.run_of([0, 1, -1, 0, 0])))
        self.assertTrue(drive.check(self.run_of([0, 1, 1, 0, 0])))
        self.assertTrue(drive.check(self.run_of([1, 1, 0, -1, 0])))
        ghost = self.run_of(good)
        ghost["frames"][1]["key"] = ""
        self.assertTrue(drive.check(ghost))


if __name__ == "__main__":
    unittest.main()
