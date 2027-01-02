# SPDX-License-Identifier: AGPL-3.0-or-later
"""Movements, motors and the CyberBrick check. Needs no installed tools."""
import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import brick  # noqa: E402
import cyberbrick  # noqa: E402
import motor  # noqa: E402

LIBRARY = sorted((brick.REPO / "library").glob("*/module.json"))
CONFIG = {
    "sender": {"channels": [
        {"data": {"mid_value": 2048, "deadzone": 200}, "controls": [{"receiver": 1, "actuator": "PWM1", "direction": "positive"}]},
        {"data": {"mid_value": 2050, "deadzone": 200}, "controls": [{"receiver": 1, "actuator": "MOTOR1", "direction": "negative"}]},
        {}, {}, {}, {},
        {"event": [{"type": "down", "receiver": 1, "actuator": "PWM2", "set_value": [120]},
                   {"type": "up", "receiver": 1, "actuator": "LED1", "set_value": [3]}]}]},
    "receiver_1": {
        "PWM1": {"type": "angle", "initial_value": 90, "speed": 100, "min_value": 73, "max_value": 107, "bias": 0},
        "PWM2": {"type": "angle", "initial_value": 90, "speed": 100, "min_value": 0, "max_value": 180, "bias": 0},
        "PWM3": {}, "PWM4": {}, "MOTOR1": {"bias": 0, "min_value": 60, "max_value": 80}, "MOTOR2": {},
        "LED1": {"data": [{"effect": 3, "sequence_number": 1, "mode": "blink", "RGB": "0xFF0000"}]}}}
PROGRAM = """
import rc_module
from bbl.servos import ServosController
from bbl import MotorsController as Motors
servos, motors = ServosController(), Motors()
arm = ServosController()
drive = Motors()
rc_module.rc_slave_init()
while True:
    data = rc_module.rc_slave_data()
    if data:
        arm.set_angle(1, 90)
        drive.set_speed(1, data[0] - 2048)
    else:
        drive.stop(1)
"""


class TestMovements(unittest.TestCase):
    def drive(self, name):
        return {e["group"]: e for e in motor.drives(brick.REPO / "library" / name)}

    def test_library_says_what_the_recording_says(self):
        self.assertTrue(LIBRARY)
        for path in LIBRARY:
            with self.subTest(module=path.parent.name):
                saved = json.loads(path.read_text(encoding="utf-8"))["drive"]
                self.assertEqual(saved, motor.keep(motor.drives(path.parent), saved))
                self.assertNotIn("other", [e["moves"] for e in saved])

    def test_turn_slide_and_wheel(self):
        finger = self.drive("gripper")["outer finger"]
        self.assertEqual((finger["moves"], finger["degrees"], finger["axis"]), ("turns", 34, [0, 1, 0]))
        plate = self.drive("pantograph")["top plate"]
        self.assertEqual((plate["moves"], plate["mm"]), ("slides", 59.9))
        # a quarter of a wheel, shown again and again, is a wheel that goes on
        self.assertEqual(self.drive("crawler-track")["wheel 1"]["moves"], "keeps turning")
        # a leg that swings there and back in a loop is not
        self.assertEqual(self.drive("walking-leg")["hip"]["moves"], "turns")

    def test_part_on_a_moving_part(self):
        arm = self.drive("sampling-arm")
        self.assertEqual([arm[n].get("carried_by") for n in ("upper arm", "forearm", "wrist", "outer finger")],
                         [None, "upper arm", "forearm", "wrist"])
        self.assertEqual(len(self.drive("four-post-lift")["handle front left"]["in_step_with"]), 3)


class TestMotors(unittest.TestCase):
    def setUp(self):
        self.motors = {d["id"]: d for d in motor.devices() if d["kind"] == "motor"}

    def test_every_number_has_a_source(self):
        for path in motor.ELECTRONICS.glob("*.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            for d in data["devices"]:
                with self.subTest(device=d["id"]):
                    self.assertTrue(d["says"] and set(d["says"]) <= set(data["sources"]))
                    self.assertFalse([k for k in d if k not in ("id", "name", "name_zh", "kind", "port", "mount", "ldraw", "pybricks", "says")])
                    for page in ("README.md", "README.zh-CN.md") if d["kind"] in ("motor", "hub") else ():
                        self.assertIn(f"| {d['id']}", (motor.ELECTRONICS / page).read_text(encoding="utf-8"))
            self.assertEqual({s for d in data["devices"] for s in d["says"]}, set(data["sources"]))
            self.assertTrue(all(s["url"].startswith("https://") for s in [*data["sources"].values(), *data["shops"]]))

    def test_which_motor_suits(self):
        turn, far = {"moves": "turns", "degrees": 34}, {"moves": "turns", "degrees": 175}
        wheel, slide = {"moves": "keeps turning"}, {"moves": "slides", "mm": 60}
        servo, geared, lego = self.motors["PG001"], self.motors["LA024"], self.motors["88018"]
        for entry, good, bad in ((turn, (servo, lego), (geared,)), (far, (lego,), (servo, geared)),
                                 (wheel, (geared, lego), (servo,)), (slide, (lego,), (servo, geared))):
            for m in good:
                self.assertEqual(motor.why_not(entry, m), [], (entry, m["id"]))
            for m in bad:
                self.assertTrue(motor.why_not(entry, m), (entry, m["id"]))
        self.assertTrue(motor.why_not(turn, servo, bricks_only=True))
        self.assertTrue(motor.why_not(turn, servo, reads_angle=True))
        self.assertFalse(motor.why_not(turn, lego, bricks_only=True, reads_angle=True, ncm=1.5))
        self.assertTrue(motor.why_not(turn, lego, ncm=2))


class TestCyberBrick(unittest.TestCase):
    def broken(self, change):
        data = copy.deepcopy(CONFIG)
        change(data["sender"]["channels"], data["receiver_1"])
        return cyberbrick.check_config(data)[0]

    def test_good_config(self):
        fix, look, facts = cyberbrick.check_config(CONFIG)
        self.assertEqual((fix, look), ([], []))
        self.assertIn("34° of travel", facts[0])

    def test_bad_config(self):
        changes = [
            lambda c, r: r.pop("PWM3"),                                  # the others would move up
            lambda c, r: r["PWM1"].update(max_value=200),
            lambda c, r: r["PWM1"].update(min_value=120),
            lambda c, r: r["PWM1"].update(type="servo"),
            lambda c, r: r["PWM1"].update(speed=0),
            lambda c, r: r["PWM2"].update(bias=80),                      # 120 + 80 is refused by the board
            lambda c, r: r["MOTOR1"].update(max_value=2048),
            lambda c, r: c[0]["data"].pop("mid_value"),                  # a stick at rest would count as pushed
            lambda c, r: c[1]["controls"][0].update(receiver=2),
            lambda c, r: c[1]["controls"][0].update(actuator="MOTOR3"),
            lambda c, r: c[6]["event"][0].update(type="gt_mid"),
            lambda c, r: c[6]["event"][1].update(set_value=[4]),
            lambda c, r: r.update(CODE={"data": [{"effect": 1, "code": "import sys\nsys.exit()"}]})]
        for i, change in enumerate(changes):
            with self.subTest(change=i):
                self.assertEqual(len(self.broken(change)), 1)
        self.assertTrue(cyberbrick.check_config([])[0])

    def test_program(self):
        self.assertEqual(cyberbrick.check_program(PROGRAM)[0], [])
        for old, new in (("arm.set_angle(1, 90)", "arm.set_angle(1, 200)"), ("arm.set_angle(1, 90)", "arm.set_angle(5, 90)"),
                         ("drive.set_speed(1, data[0] - 2048)", "drive.set_speed(1, 4096)"), ("drive.stop(1)", "pass"),
                         ("arm.set_angle(1, 90)", "arm.set_angle(1, 90")):
            with self.subTest(new=new):
                self.assertTrue(cyberbrick.check_program(PROGRAM.replace(old, new))[0])
        self.assertTrue(cyberbrick.check_program("import rc_module\nd = rc_module.rc_slave_data()\nprint(d[0])")[0])


if __name__ == "__main__":
    unittest.main()
