#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check the power, ports, wiring and declared loads of a motorised design.

    python3 scripts/power.py work/tipper

Reads wiring.json next to the model. Look the numbers up in a data sheet or a measurement and name it in "source":
this script compares them, it does not know them.
    {"battery": {"part": "88015", "kind": "battery", "volts": 9, "max_ma": 1200, "source": "...",
                 "ports": {"A": {"plug": "PF", "for": ["motor", "light"], "max_ma": 800, "at": [0, -48, 0]}}},
     "motor":   {"part": "8883", "kind": "motor", "from": "battery A", "plug": "PF", "volts_ok": [4.5, 9], "peak_ma": 800,
                 "cable_mm": 200, "path": [[20, -60, 0]], "at": [60, -48, 0],
                 "torque_ncm": 3.6, "needs_ncm": 1.5, "source": "..."}}
kind: battery, hub, receiver, switch, motor, light or sensor. at and path are in the model's coordinates (LDU).
"for" lists what the port may feed. path holds the points the cable is led through, in order.
Exit code: 0 nothing to fix, 1 something to fix.
"""
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

GIVES = ("battery", "hub", "receiver", "switch")
SLACK = 0.9         # keep a tenth of the cable spare


def check(devices, bom):
    fix, facts, used, load = [], [], {}, Counter()
    have = Counter()
    for (number, _), n in bom.items():
        have[number] += n
    for number, n in Counter(str(d["part"]) for d in devices.values()).items():
        if have[number] < n:
            fix.append(f"{number}: wiring.json lists {n}, the model has {have[number]}")
    for name, d in devices.items():
        if not str(d.get("source", "")).strip():
            fix.append(f"{name}: no source for its numbers")
        if d["kind"] not in (*GIVES, "motor", "light", "sensor"):
            fix.append(f"{name}: unknown kind {d['kind']}")
        if "from" not in d:
            if d["kind"] not in ("battery", "hub"):
                fix.append(f"{name}: has no power, add \"from\"")
            continue
        up, _, port = d["from"].rpartition(" ")
        if up not in devices or port not in devices[up].get("ports", {}):
            fix.append(f"{name}: there is no {d['from']}")
            continue
        p = devices[up]["ports"][port]
        if d["from"] in used:
            fix.append(f"{d['from']} is used by both {used[d['from']]} and {name}")
        used[d["from"]] = name
        if d["kind"] not in p["for"]:
            fix.append(f"{name}: {d['from']} is not for a {d['kind']}")
        if d["plug"] != p["plug"]:
            fix.append(f"{name}: a {d['plug']} plug does not fit the {p['plug']} port {d['from']}")
        volts, (low, high) = supply(devices, up), d["volts_ok"]
        if volts is not None and not low <= volts <= high:
            fix.append(f"{name}: gets {volts} V, needs {low} to {high} V")
        if d["peak_ma"] > p["max_ma"]:
            fix.append(f"{name}: draws up to {d['peak_ma']} mA, {d['from']} gives {p['max_ma']} mA")
        points = [p["at"], *d.get("path", []), d["at"]]
        length = 0.4 * sum(math.dist(a, b) for a, b in zip(points, points[1:]))
        facts.append(f"{name}: cable path {length:.0f} mm of {d['cable_mm']} mm")
        if length > d["cable_mm"] * SLACK:
            fix.append(f"{name}: the cable is {d['cable_mm']} mm, its path at least {length:.0f} mm plus a tenth to spare")
        if d["kind"] == "motor" and d.get("needs_ncm") is None:
            fix.append(f"{name}: say how much torque the mechanism needs (needs_ncm)")
        elif d["kind"] == "motor" and d["needs_ncm"] > d["torque_ncm"]:
            fix.append(f"{name}: needs {d['needs_ncm']} N·cm, has {d['torque_ncm']} N·cm")
        if d["kind"] in ("motor", "light", "sensor"):
            node, seen = name, set()
            while "from" in devices.get(node, {}) and node not in seen:
                seen.add(node)
                node = devices[node]["from"].rpartition(" ")[0]
                load[node] += d["peak_ma"]
            if node in seen:
                fix.append(f"{name}: the wiring goes round in a circle")
    for name, total in load.items():
        limit = devices[name].get("max_ma")
        if limit is None:
            fix.append(f"{name}: say how much current it can give in total (max_ma)")
        elif total > limit:
            fix.append(f"{name}: everything at once draws {total} mA, it gives {limit} mA")
        else:
            facts.append(f"{name}: up to {total} of {limit} mA")
    return fix, facts


def supply(devices, name):
    seen = set()
    while name in devices and name not in seen:
        seen.add(name)
        if "volts" in devices[name]:
            return devices[name]["volts"]
        name = devices[name].get("from", "").rpartition(" ")[0]
    return None


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    source = brick.source_folder(sys.argv[1])
    folder = source if source.is_dir() else source.parent
    devices = json.loads((folder / "wiring.json").read_text(encoding="utf-8"))
    fix, facts = check(devices, brick.load(source).bom())
    for row in facts:
        print("  " + row)
    print("To fix" if fix else "ok: power, ports, cables and declared loads agree")
    for row in fix:
        print("  " + row)
    return 1 if fix else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"Error: {type(e).__name__} {e}")
