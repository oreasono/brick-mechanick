#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""How far does each driven part of a design go, and which motor can move it?

    python3 scripts/motor.py gripper                         # a library module
    python3 scripts/motor.py work/tipper --bricks-only       # no 3D-printed holder
    python3 scripts/motor.py work/tipper --reads-angle       # the program must know where the part is
    python3 scripts/motor.py work/tipper --ncm 2             # turning force the part needs, in N cm
    python3 scripts/motor.py work/tipper --system cyberbrick

The movement comes from motion.json, the motors from electronics/*.json. This is a first choice on paper: it
compares travel, position, mounting and, with --ncm, torque. It does not know the load or the room in your machine.
--save writes the movements into module.json as "drive". What the recording cannot show stays as you wrote it there:
"keeps turning" for a part that can turn for ever although the animation shows only some of it.
"""
import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

ELECTRONICS = brick.REPO / "electronics"
PINION = 8          # mm across the pitch circle of an 8-tooth gear, for moving something with a rack
CLOSE = 0.15        # LDU, how far an axis may wander


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def back(pose):
    r = tuple(zip(*pose[0]))
    return r, tuple(-v for v in brick.apply((r, (0, 0, 0)), pose[1]))


def turned(r):
    """A rotation as its axis times the sine, and its angle in degrees."""
    v = (r[2][1] - r[1][2]) / 2, (r[0][2] - r[2][0]) / 2, (r[1][0] - r[0][1]) / 2
    return v, math.degrees(math.atan2(math.hypot(*v), (r[0][0] + r[1][1] + r[2][2] - 1) / 2))


def movement(own, carrier, loop):
    """One group's way as seen from the group that carries it: about one line, along one line, or None."""
    # where a point of the group goes, if the carrier had stayed where it was at the start
    way = [brick.then(back(own[0]), g, back(c), carrier[0]) for g, c in zip(own, carrier)]
    far = max(way, key=lambda p: math.hypot(*p[1]))
    if all(turned(r)[1] < 0.05 for r, _ in way):
        length = math.hypot(*far[1])
        if length < 0.05:
            return {"still": True}
        line = tuple(v / length for v in far[1])
        places = [dot(p, line) for _, p in way]
        if any(math.hypot(*(a - s * b for a, b in zip(p, line))) > CLOSE for (_, p), s in zip(way, places)):
            return None
        return {"along": line, "travel": max(places) - min(places), "places": places}
    steps = [turned(brick.mul(b[0], tuple(zip(*a[0])))) for a, b in zip(way, way[1:])]
    v = max(steps, key=lambda s: s[1])[0]
    line = tuple(x / math.hypot(*v) for x in v)
    if max(line, key=abs) < 0:
        line = tuple(-x for x in line)
    at, places = 0.0, [0.0]
    for v, angle in steps:
        if angle > 150 or angle > 0.05 and math.hypot(*(a - dot(v, line) * b for a, b in zip(v, line))) > 0.002:
            return None
        at += math.copysign(angle, dot(v, line))
        places.append(at)
    # a loop that ends far from where it began goes on: a wheel, shown until the picture repeats
    goes_on = loop and abs(at) > 3 * max(angle for _, angle in steps)
    # the point that stays: best seen where the turn is nearest to half a turn
    r, p = max(way, key=lambda q: turned(q[0])[1])
    v, angle = turned(r)
    flat = tuple(a - dot(p, line) * b for a, b in zip(p, line))
    if dot(v, line) < 0:
        angle = -angle
    half = math.tan(math.radians(angle / 2))
    point = tuple((a + b / half) / 2 for a, b in zip(flat, cross(line, flat)))
    if any(math.dist(brick.apply(q, point), point) > CLOSE for q in way):
        return None
    return {"about": line, "through": point, "travel": max(places) - min(places), "places": places,
            "goes_on": goes_on}


def drives(folder):
    """One entry for each group that a hand or a motor moves."""
    motion = json.loads((Path(folder) / "motion.json").read_text(encoding="utf-8"))
    names, loop = motion["groups"], motion["repeat"] == "loop"
    poses = {name: [((tuple(q[0:3]), tuple(q[3:6]), tuple(q[6:9])), tuple(q[9:])) for q in column]
             for name, column in zip(names, zip(*motion["positions"]))}
    still = [brick.STAY] * len(motion["positions"])
    # how many joints each group is away from the parts that stand still
    found = {name: (None, way) for name in names if (way := movement(poses[name], still, loop))}
    near = list(found)
    while near:
        new = {}
        for name in names:
            for carrier in near if name not in found else ():
                way = movement(poses[name], poses[carrier], loop)
                if way and "still" not in way and name not in new:
                    new[name] = carrier, way
        found.update(new)
        near = list(new)
    out, places = [], {}
    for name, by in motion["inputs"].items():
        carrier, way = found.get(name, (None, {}))
        entry = {"group": name, "by": by, "moves": "other"}
        if "along" in way:
            entry.update(moves="slides", axis=tidy(way["along"], 4), mm=round(way["travel"] * 0.4, 1))
        elif "about" in way:
            entry.update(moves="keeps turning" if way["goes_on"] else "turns", axis=tidy(way["about"], 4),
                         through=tidy(way["through"], 1))
            if not way["goes_on"]:
                entry["degrees"] = round(way["travel"], 1)
        if carrier:
            entry["carried_by"] = carrier
        if way.get("travel"):
            places[name] = [abs(p - way["places"][0]) / way["travel"] for p in way["places"]]
        out.append(entry)
    for entry in out:
        mine = places.get(entry["group"])
        same = [n for n, p in places.items() if n != entry["group"] and max(abs(a - b) for a, b in zip(mine or p, p)) < 0.01]
        if mine and same:
            entry["in_step_with"] = same
    return out


def tidy(values, digits):
    return [round(v, digits) + 0.0 for v in values]


def keep(new, old):
    """A part that was marked as able to turn for ever stays so."""
    marked = {e["group"] for e in old if e["moves"] == "keeps turning"}
    for e in new:
        if e["group"] in marked and e["moves"] == "turns":
            e["moves"] = "keeps turning"
            del e["degrees"]
    return new


def devices(system=None):
    """Every device with its numbers in one place. The files keep each number under the source that says it."""
    out = []
    for path in sorted(ELECTRONICS.glob("*.json"), key=lambda p: (p.stem != "powered-up", p.stem)):
        data = json.loads(path.read_text(encoding="utf-8"))
        for d in data["devices"] if system in (None, data["system"]) else ():
            facts = {k: v for k, v in d.items() if k != "says"}
            for says in d["says"].values():
                facts.update(says)
            out.append({"system": data["system"], "maker": data["name"], **facts})
    return sorted(out, key=lambda d: d["mount"] != "bricks")


def why_not(entry, motor, bricks_only=False, reads_angle=False, ncm=None):
    """The reasons why this motor cannot do this movement. None of them: it is worth a try."""
    out = []
    if entry["moves"] == "other":
        return ["it does not move about or along one line, so a motor cannot take hold of it directly"]
    if entry["moves"] == "keeps turning":
        if motor["angle"] not in (None, "any"):
            out.append(f"stops at {motor['angle']}°, this keeps turning")
    else:
        degrees = entry["degrees"] if "degrees" in entry else entry["mm"] / (math.pi * PINION) * 360
        if motor["angle"] is None:
            out.append("cannot stop at a chosen place by itself")
        elif motor["angle"] != "any" and degrees > motor["angle"] - motor.get("angle_tolerance_deg", 0):
            out.append(f"turns {motor['angle']}°, this needs {degrees:.0f}°")
    if reads_angle and not motor.get("reads_angle"):
        out.append("the program cannot read its angle")
    if bricks_only and motor["mount"] != "bricks":
        out.append("needs a 3D-printed holder")
    if ncm and "work_ncm" in motor and motor["work_ncm"] < 2 * ncm:
        out.append(f"gives {motor['work_ncm']:g} N cm at work, plan with half of it")
    return out


def said(entry):
    """The movement in words."""
    if entry["moves"] == "other":
        return "moves in a way that is not one turn or one slide"
    line = next((f"along {n}" for n, v in zip("xyz", entry["axis"]) if abs(v) > 0.9999), f"along {entry['axis']}")
    if entry["moves"] == "slides":
        turns = entry["mm"] / (math.pi * PINION)
        return f"slides {entry['mm']:g} mm {line}: with a rack, {turns:.1f} turns of an 8-tooth gear"
    how = "keeps turning" if entry["moves"] == "keeps turning" else f"turns {entry['degrees']:g}°"
    return f"{how} about a line {line} through {' '.join(f'{v:g}' for v in entry['through'])}"


def choose(entries, motors, **wishes):
    return [{**e, "motors": [{"id": m["id"], "system": m["system"], "why_not": why_not(e, m, **wishes)} for m in motors]}
            for e in entries]


def main(args):
    folder = brick.source_folder(args.design)
    entries = drives(folder)
    facts = folder / "module.json"
    if facts.exists():
        data = json.loads(facts.read_text(encoding="utf-8"))
        entries = keep(entries, data.get("drive", []))
        if args.save:
            after = {}
            for key, value in data.items():
                if key != "drive":
                    after[key] = value
                if key == "groups":
                    after["drive"] = entries
            facts.write_text(json.dumps(after, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    everything = devices(args.system)
    motors = [d for d in everything if d["kind"] == "motor"]
    result = choose(entries, motors, bricks_only=args.bricks_only, reads_angle=args.reads_angle, ncm=args.ncm)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return
    by_id = {m["id"]: m for m in motors}
    for e in result:
        print(f"\n{e['group']} ({e['by']}): {said(e)}")
        if "carried_by" in e:
            print(f"  It sits on {e['carried_by']}, which moves too: the motor rides along, or the shaft passes through that joint.")
        if "in_step_with" in e:
            print(f"  In step with {', '.join(e['in_step_with'])}: gears can let one motor drive them together.")
        for m in e["motors"]:
            d = by_id[m["id"]]
            notes = m["why_not"] or [
                (f"{d['work_ncm']:g} N cm at work" if "work_ncm" in d else "working torque not published")
                + (f", {d['stall_ncm']:g} stalled" if "stall_ncm" in d else ""),
                "joins bricks directly" if d["mount"] == "bricks" else "needs a 3D-printed holder and shaft adapter"]
            print(f"  {'no ' if m['why_not'] else 'yes'}  {d['id']:<14} {d['name']}: {'; '.join(notes)}")
    need = len(result)
    print(f"\nPorts for {need} motor{'s' * (need != 1)}:")
    for h in everything:
        if h["kind"] == "hub" and (h["mount"] == "bricks" or not args.bricks_only):
            ports = {k: v for k, v in h["ports"].items() if k != "LED"}
            print(f"  {'yes' if sum(ports.values()) >= need else 'no '}  {h['id']} {h['name']}: "
                  + ", ".join(f"{v} {k}" for k, v in ports.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("design", help="a design folder or the name of a library module")
    parser.add_argument("--system", choices=sorted(p.stem for p in ELECTRONICS.glob("*.json")))
    parser.add_argument("--bricks-only", action="store_true", help="leave out motors that need a 3D-printed holder")
    parser.add_argument("--reads-angle", action="store_true", help="the program must be able to read the motor's angle")
    parser.add_argument("--ncm", type=float, help="turning force the part needs, in N cm")
    parser.add_argument("--json", action="store_true", help="print the result as JSON")
    parser.add_argument("--save", action="store_true", help='write the movements into module.json as "drive"')
    main(parser.parse_args())
