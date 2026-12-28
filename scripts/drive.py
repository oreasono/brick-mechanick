#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Compare remote-control commands with how the wheels and the vehicle move.

    python3 scripts/drive.py work/buggy/drive.json

drive.json is a recording, made by running the control program's logic against a simple model of the vehicle:
    {"fps": 30, "wheel_radius_mm": [21.6, 21.6], "keys": {"forward": 1, "back": -1},
     "frames": [{"key": "", "drive": 0, "body_mm": 0.0, "wheel_deg": [0.0, 0.0]}, ...]}
key: the button held down. drive: what the program sends to the motors, -1, 0 or 1. Positive always means forward.

It must start and end at rest, move only while a matching button is held, stop before it reverses, and roll without slipping.
Exit code: 0 nothing to fix, 1 something to fix.
"""
import json
import math
import sys
from pathlib import Path

LIMIT = 0.05        # mm between two frames


def check(run):
    frames, radii, keys = run["frames"], run["wheel_radius_mm"], run["keys"]
    problems = []
    if len(frames) < 4:
        return ["fewer than 4 frames"]
    for i, f in enumerate(frames):
        if len(f["wheel_deg"]) != len(radii):
            return [f"frame {i}: {len(f['wheel_deg'])} wheels, but {len(radii)} wheel radii"]
        if f["drive"] and keys.get(f["key"]) != f["drive"]:
            problems.append(f"frame {i}: the motors run {f['drive']:+d} but the button is {f['key'] or 'released'}")
    for name, f in (("first", frames[0]), ("last", frames[-1])):
        if f["drive"] or f["key"] in keys:
            problems.append(f"the {name} frame is not at rest")
    for i, (a, b) in enumerate(zip(frames, frames[1:])):
        moved = b["body_mm"] - a["body_mm"]
        if a["drive"] and moved * a["drive"] < -LIMIT:
            problems.append(f"frame {i}: moves against the command")
        if not a["drive"] and abs(moved) > LIMIT:
            problems.append(f"frame {i}: moves {moved:.2f} mm without a command")
        if a["drive"] * b["drive"] < 0:
            problems.append(f"frame {i}: reverses without stopping")
        for k, r in enumerate(radii):
            rolled = math.radians(b["wheel_deg"][k] - a["wheel_deg"][k]) * r
            if abs(rolled - moved) > LIMIT:
                problems.append(f"frame {i}: wheel {k + 1} rolls {rolled:.2f} mm while the vehicle moves {moved:.2f} mm")
    directions = {f["drive"] for f in frames} - {0}
    missing = [k for k, d in keys.items() if d not in directions]
    if missing:
        problems.append("never tried: " + ", ".join(missing))
    return problems


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    run = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    problems = check(run)
    travel = [f["body_mm"] for f in run["frames"]]
    print(f"{len(travel)} frames, from {min(travel):.0f} to {max(travel):.0f} mm")
    print("ok: the wheels and the vehicle follow the commands" if not problems else "To fix")
    for p in problems[:15]:
        print("  " + p)
    if len(problems) > 15:
        print(f"  and {len(problems) - 15} more")
    return 1 if problems else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"Error: {type(e).__name__} {e}")
