# SPDX-License-Identifier: AGPL-3.0-or-later
import sys
import unittest
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from hub import analyze, compiled_info

GOOD = """
from pybricks.hubs import MoveHub as H
from pybricks.pupdevices import Remote as Pad, Motor as M
from pybricks.parameters import Port as P
hub = H()
m = M(P.A)
pad = Pad(timeout=2000)
keys = pad.buttons.pressed()
# Do not use motor.control.limits on this target.
m.brake()
"""


class TestPybricks(unittest.TestCase):
    def test_compile_record(self):
        source = GOOD.encode()
        raw = b"M\x06\0\0"
        wrapped = len(raw).to_bytes(4, "little") + b"__main__\0" + raw
        for blob in (raw, wrapped):
            info = compiled_info(source, blob)
            self.assertEqual(info["program_sha256"], sha256(source).hexdigest())
            self.assertEqual(info["compiled_sha256"], sha256(blob).hexdigest())
            self.assertEqual((info["abi"], info["bytes"]), (6, len(blob)))
        for bad in (b"", b"M\x06", b"M\x05\0\0", wrapped[:-4], wrapped + b"extra"):
            with self.assertRaises(ValueError):
                compiled_info(source, bad)

    def test_remote(self):
        r=analyze(GOOD,"MoveHub",True)
        self.assertEqual((r["ports"],r["problems"],r["review"]),(["A"],[],[]))

    def test_wrong_hub(self):
        self.assertTrue(analyze(GOOD,"CityHub")["problems"])
        with self.assertRaises(ValueError):
            analyze(GOOD,"UnknownHub")

    def test_actual_target(self):
        for tail in ["m.control.limits(20,50,10)","ctrl=m.control","m=M(P.F)","hub.imu.heading()",
                     "x=1.0","x=21/2","x/=2","getattr(m,'control')", "from pybricks.tools import hub_menu"]:
            with self.subTest(tail=tail):
                self.assertTrue(analyze(GOOD+tail,"MoveHub")["problems"])
        self.assertFalse(analyze(GOOD.replace("MoveHub","TechnicHub")+"m.control.limits(20,50,10)",
                                 "TechnicHub",True)["problems"])

    def test_port_and_alias(self):
        s="import pybricks.hubs as hh\nimport pybricks.parameters as pp\nh=hh.CityHub()\nport=pp.Port.C"
        self.assertTrue(analyze(s,"CityHub")["problems"])
        self.assertFalse(analyze(s.replace("Port.C","Port.A"),"CityHub")["problems"])

    def test_no_user_code(self):
        self.assertFalse(analyze(GOOD+"raise ValueError('must not run')","MoveHub",True)["problems"])

    def test_button_read_missing(self):
        s=GOOD.replace("pad.buttons.pressed()","None")
        self.assertTrue(analyze(s,"MoveHub",True)["problems"])
        self.assertFalse(analyze(s,"MoveHub",False)["problems"])
        self.assertTrue(analyze(GOOD.replace("pad.buttons","hub.buttons"),"MoveHub",True)["problems"])

    def test_library_signatures(self):
        class Motor:
            def __init__(self,port):
                raise AssertionError("must not instantiate the class")
            def brake(self):
                raise AssertionError("must not run the method")
        api={"pybricks.pupdevices":SimpleNamespace(Motor=Motor,Remote=lambda timeout=10000:None)}
        self.assertFalse(analyze(GOOD,"MoveHub",True,api)["problems"])
        for bad in ("m.brake(wrong=1)","m.braake()","m=M()","pad=Pad(bad=True)",
                    "from pybricks.pupdevices import Missing"):
            with self.subTest(bad=bad):
                self.assertTrue(analyze(GOOD+bad,"MoveHub",True,api)["problems"])

    def test_extra_import(self):
        self.assertTrue(analyze(GOOD+"import mymodule","MoveHub")["review"])
