#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check a design: do the parts hold together, and does it move without coming apart or colliding?

    python3 scripts/check.py work/toll-gate                 every check, through the whole movement
    python3 scripts/check.py work/toll-gate --quick         without collisions, for use while designing
    python3 scripts/check.py work/toll-gate --stand         also let it stand on the ground for 5 seconds
    python3 scripts/check.py work/toll-gate --before old.mpd   also compare the number of parts

The folder holds model.mpd and, if something moves, motion.json (scripts/brick.py writes both).
Results are printed and saved in report.json. Exit code: 0 nothing to fix, 1 something to fix, 2 could not run.
Without the tools from setup.sh only the basic check runs, and the report lists the checks that did not.
"""
import argparse
import hashlib
import itertools
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

NOVA, MECHA = brick.TOOLS / "ldraw-nova", brick.TOOLS / "ldraw-mecha"
WORKER = brick.TOOLS / "python/bin/python"
SHADOW = NOVA / "data/offLibShadow"
CHECKS = {
    "basic": "Basic: part positions, duplicates, movement file",
    "assembly": "Assembly: parts exist, pins and axles are seated, nothing is loose",
    "motion": "Motion: joints stay together, gears turn at the right ratio, everything that moves is driven",
    "collisions": "Collisions: no part cuts into another at any position",
    "stand": "Standing: stays put for 5 seconds on a flat floor",
}


class Report:
    def __init__(self):
        self.fix, self.look, self.done, self.skipped, self.facts = [], [], [], {}, {}

    def add(self, serious, check, text):
        (self.fix if serious else self.look).append(f"[{check}] {text}")


def folder_of(source):
    path = brick.source_folder(source)
    return path if path.is_dir() else path.parent, path / "model.mpd" if path.is_dir() else path


def times_of(motion):
    n = len(motion["positions"])
    return [k / (n if motion["repeat"] == "loop" else max(1, n - 1)) for k in range(n)]


# --- basic: no tools needed

def basic(model, report):
    seen = Counter()
    for group, number, colour, p, r in model.placed(0):
        try:
            brick.proper(r, f"{group}: {number}")
        except ValueError as e:
            report.add(True, "basic", str(e))
        seen[number, tuple(round(v, 1) + 0.0 for v in p), tuple(round(v, 2) + 0.0 for row in r for v in row)] += 1
    for (number, at, _), n in seen.items():
        if n > 1:
            report.add(True, "basic", f"{n} x {number} in exactly the same place, at {at}")
    if not model.motion:
        report.look.append("[basic] No motion.json next to the model, so nothing moves and only the resting position is checked")
        return
    names, groups = model.motion["groups"], list(model.groups)
    if len(names) != len(groups):
        report.add(True, "basic", f"motion.json has {len(names)} groups, the model has {len(groups)}")
        return
    for group in groups:
        for k, t in enumerate(times_of(model.motion)):
            brick.proper(model.poses[group](t)[0], f"{group} at position {k}")


# --- the worker runs in .tools/python, with ldraw-nova and ldraw-mecha on its path

def worker(file, quick, exact):
    import numpy as np
    sys.path[:0] = [str(NOVA), str(MECHA)]
    os.environ.setdefault("LDRAW_DIR", str(brick.LDRAW))
    from ldraw_tools.common import get_parts
    from ldraw_tools.connectivity import inspect_connections
    from ldraw_tools.validation import validate_file
    from ldraw_tools import connection_adapter, connectivity, geometry, technic_review
    all_contacts = connection_adapter.connection_contacts

    def connection_contacts(inspection):
        """Leaves out a pin or axle whose end only touches the hole of the part beside it."""
        for c in all_contacts(inspection):
            long = [getattr(end, "length", 0) or 0 for end in (c.first, c.second)]
            along = abs((c.second.position - c.first.position).dot(c.first.axis))
            if not (all(long) and "hole" in f"{c.first.kind} {c.second.kind}" and along > sum(long) / 2 - 0.5):
                yield c
    for module in (connection_adapter, connectivity, geometry, technic_review):
        module.connection_contacts = lambda inspection: tuple(connection_contacts(inspection))
    report = Report()
    model = brick.load(file)
    rows = list(model.placed(0))
    names = list(model.groups)
    group = [names.index(g) for g, *_ in rows]
    times = times_of(model.motion) if model.motion else [0.0]
    label = lambda i: rows[i][1] if rows[i][0] in ("", rows[i][1]) else f"{rows[i][1]} in {rows[i][0]}"

    own = model.printed_parts
    missing = sorted({n for _, n, *_ in rows if n not in own and not (brick.LDRAW / "parts" / (n + ".dat")).is_file()})
    if missing:
        report.add(True, "assembly", "not in the LDraw library: " + ", ".join(missing))
        return report
    moved = sorted({n for _, n, *_ in rows if "~Moved to" in first_line(n)})
    for n in moved:
        report.look.append(f"[assembly] {n} is {first_line(n).split()[-1]} in the LDraw library now. It is the same part, so keep the number your supplier lists")

    # poses[k][g] = 4x4 matrix that takes group g from its resting position to position k
    def matrix(pose):
        m = np.eye(4)
        m[:3, :3], m[:3, 3] = pose
        return m
    raw = np.array([[matrix(model.poses[g](t)) for g in names] for t in times])
    poses = np.array([[raw[k, g] @ np.linalg.inv(raw[0, g]) for g in range(len(names))] for k in range(len(times))])
    moving = {g for g in range(len(names)) if np.abs(poses[:, g] - np.eye(4)).max() > 1e-3}
    report.facts.update(parts=len(rows), groups=len(names), moving_groups=len(moving), positions=len(times))

    # The tools read an exact copy: rotations rounded to five decimals make them drop good connections
    file = Path(exact) / "model.mpd"
    write_exact(np, rows, names, own, file)

    # --- assembly
    parts = get_parts(shadows=[str(SHADOW)])
    document, issues = validate_file(str(file), parts)
    if document is None:
        raise RuntimeError("ldraw-nova cannot read the model: " + "; ".join(i["message"] for i in issues[:3]))
    inspection = inspect_connections(document, parts)
    contacts = list(connection_contacts(inspection))
    order = {o.index: i for i, o in enumerate(inspection.occurrences)}
    if len(order) != len(rows):
        raise RuntimeError(f"ldraw-nova read {len(order)} parts, the model has {len(rows)}")
    notes = defaultdict(list)
    for d in geometry.analyze_geometry(document, parts)["diagnostics"]:
        if d["code"].startswith("technic."):
            notes[d["code"], d["severity"] == "error"].append(d)
    for (code, serious), found in notes.items():
        for d in found[:4]:
            who = " and ".join(label(order[i]) for i in d.get("instances", [])[:3])
            report.add(serious, "assembly", (who + ": " if who else "") + d["message"])
        if len(found) > 4:
            report.add(serious, "assembly", f"{len(found) - 4} more of the kind above ({code})")
    edges = [(order[c.first_occurrence.index], order[c.second_occurrence.index], c) for c in contacts]
    linked = defaultdict(set)
    for a, b, _ in edges:
        linked[a].add(b)
        linked[b].add(a)

    # --- gears
    meshes, gears = gear_pairs(np, file, rows, report)
    for m in meshes:
        linked[m["a"]].add(m["b"])
        linked[m["b"]].add(m["a"])

    pieces = components(range(len(rows)), linked)
    unknown = {i for i, o in enumerate(inspection.occurrences) if not o.connections}
    blind = Counter(rows[i][1] for i in unknown)
    if blind:
        report.look.append("[assembly] no connection data for these parts, so check them by eye: " +
                           ", ".join(f"{n} x {p}" for p, n in blind.most_common(8)))
    pieces = sorted((p for p in pieces if not set(p) <= unknown), key=len, reverse=True)
    def kind(i):                                              # link 01, link 02 ... are one finding
        name = re.sub(r" \d+$", "", rows[i][0])
        return rows[i][1] if name in ("", rows[i][1]) else f"{rows[i][1]} in {name}"
    alone = Counter(", ".join(kind(i) for i in p[:4]) + (f" and {len(p) - 4} more" if len(p) > 4 else "") for p in pieces[1:])
    for text, n in alone.most_common(10):
        report.look.append("[assembly] nothing found that joins this to the rest: " + (f"{n} times " if n > 1 else "") + text)
    if len(alone) > 10:
        report.look.append(f"[assembly] {len(alone) - 10} more separate pieces")
    report.facts["separate_pieces"] = len(pieces)
    report.done.append("assembly")

    # --- motion
    if model.motion:
        apart = {frozenset(names.index(g) for g in pair) for pair in model.motion.get("separates", [])}
        held = check_joints(np, edges, rows, group, poses, moving, label, names, apart, report)
        ratios = check_gears(np, meshes, gears, group, poses, moving, label, report)
        report.facts.update(joints_between_groups=held, gear_pairs=len(meshes), gear_pairs_that_turn=ratios)
        check_drive(edges, meshes, group, moving, names, model.motion.get("inputs"), report)
        fast = {}
        for g in moving:
            turn = poses[1:, g, :3, :3] @ poses[:-1, g, :3, :3].transpose(0, 2, 1)
            most = math.degrees(math.acos(np.clip((np.trace(turn, axis1=1, axis2=2).min() - 1) / 2, -1, 1)))
            if most > 30.5:
                fast[names[g]] = most
        if fast:
            worst = max(fast.values())
            report.look.append(f"[motion] turns up to {worst:.0f} degrees from one position to the next, so a collision in between can be missed: "
                               f"{', '.join(list(fast)[:6])}. Save more positions, such as steps={math.ceil(len(times) * worst / 15)}")
        report.done.append("motion")
    else:
        report.skipped["motion"] = "the model has no motion.json"

    if quick:
        report.skipped["collisions"] = "left out by --quick"
    else:
        accepted = {frozenset(pair): why for *pair, why in (model.motion or {}).get("accepted_overlaps", [])}
        check_collisions(np, file, rows, group, poses, moving, edges, times, meshes, gears, accepted, report)
        report.done.append("collisions")
    return report


def write_exact(np, rows, names, own, file):
    """The model at rest, part by part in the order of rows, with true rotations. One submodel per group."""
    out = ["0 FILE main.ldr", "0 Name: main.ldr"]
    used = [g for g in names if any(r[0] == g for r in rows)]
    out += [f"1 16 0 0 0 1 0 0 0 1 0 0 0 1 group{names.index(g)}.ldr" for g in used] + ["0 NOFILE"]
    for g in used:
        out.append(f"0 FILE group{names.index(g)}.ldr")
        for _, number, colour, at, turn in (r for r in rows if r[0] == g):
            u, _, v = np.linalg.svd(np.array(turn, float))
            out.append(f"1 {colour} " + " ".join(f"{x:.9f}" for x in (*at, *(u @ v).ravel())) + f" {number}.dat")
        out.append("0 NOFILE")
    for name in {r[1] for r in rows} & set(own):
        out += brick.own_shape(name, own[name])
    file.write_text("\n".join(out) + "\n", encoding="utf-8")


def is_motor(number):
    """The shaft socket of a motor, or of a hub with motors inside, turns in reality but is drawn as part of its body."""
    words = first_line(number).lower()
    return "motor" in words or "electric" in words and "hub" in words


def first_line(number):
    path = brick.LDRAW / "parts" / (number + ".dat")
    if not path.is_file():
        return "0 3D-printed part"
    with path.open(encoding="utf-8", errors="replace") as f:
        return f.readline()


def components(nodes, linked):
    left, out = set(nodes), []
    while left:
        stack, seen = [min(left)], set()
        while stack:
            i = stack.pop()
            if i not in seen:
                seen.add(i)
                stack.extend(linked[i] - seen)
        left -= seen
        out.append(sorted(seen))
    return out


def bevel_pairs(np, rows):
    """Bevel gears at a right angle: each centre lies 5 LDU beyond the other gear's pitch radius from where the axes cross."""
    gears = {}
    for i, (_, number, _, at, turn) in enumerate(rows):
        words = re.match(r"0 .*?(\d+) Tooth.*Bevel", first_line(number))
        if words:
            gears[i] = dict(teeth=int(words[1]), center=np.array(at, float), axis=np.array(turn, float)[:, 2])
    pairs = []
    for i, j in itertools.combinations(gears, 2):
        a, b = gears[i], gears[j]
        line = b["center"] - a["center"]
        u, w = -(line @ a["axis"]) * a["axis"], (line @ b["axis"]) * b["axis"]           # from the crossing to each gear
        if abs(a["axis"] @ b["axis"]) < 0.02 and np.linalg.norm(line - (w - u)) < 0.5 and \
                abs(np.linalg.norm(u) - b["teeth"] * 1.25 - 5) < 0.75 and abs(np.linalg.norm(w) - a["teeth"] * 1.25 - 5) < 0.75:
            pairs.append(dict(a=i, b=j, bevel=(u / np.linalg.norm(u), w / np.linalg.norm(w))))
    return pairs, gears


def gear_pairs(np, file, rows, report):
    from ldraw_mechanisms.geometry import gear_meshes
    from ldraw_mechanisms.source import Document
    manifest = Document(file).manifest(None)
    ids = {n["id"]: i for i, n in enumerate(n for n in manifest["nodes"] if n["kind"] == "part")}
    found = gear_meshes(manifest, distance_tolerance=0.5, angle_tolerance=1.0, normalize=True)
    gears = {ids[g["id"]]: g for g in [*found["gears"], *found["worms"]]}
    bevels, bevel_gears = bevel_pairs(np, rows)
    other = Counter(rows[ids[u["id"]]][1] for u in found["unsupported"] if ids[u["id"]] not in bevel_gears)
    if other:
        report.look.append("[motion] the ratio of these gears is not checked, work it out by hand: " +
                           ", ".join(f"{n} x {p} ({first_line(p)[2:].strip()})" for p, n in sorted(other.items())))
    return [dict(m, a=ids[m["a"]], b=ids[m["b"]]) for m in found["meshes"]] + bevels, {**bevel_gears, **gears}


def check_joints(np, edges, rows, group, poses, moving, label, names, apart, report):
    """A pin or axle in a hole of another group must stay on the hole's line, and must not slide out."""
    vec = lambda v: np.array([v.x, v.y, v.z] if hasattr(v, "x") else list(v), dtype=float)
    count, bad, keyed = 0, {}, set()
    for i, j, c in edges:
        gi, gj = group[i], group[j]
        if gi == gj or not {gi, gj} & moving or {gi, gj} in apart:
            continue
        count += 1
        p, q, axis, other = vec(c.first.position), vec(c.second.position), vec(c.first.axis), vec(c.second.axis)
        kinds = {c.first.kind.value, c.second.kind.value} if hasattr(c.first.kind, "value") else {str(c.first.kind), str(c.second.kind)}
        relative = np.linalg.inv(poses[:, gi]) @ poses[:, gj]          # group j as seen from group i
        q_now = relative[:, :3, :3] @ q + relative[:, :3, 3]
        axis_now = relative[:, :3, :3] @ other
        gap = q_now - p
        along = gap @ axis
        ball = any(w in str(k).lower() for k in kinds for w in ("ball", "generic"))     # free to tilt
        aside = np.linalg.norm(gap - np.outer(along, axis), axis=1) if not ball else np.linalg.norm(gap - gap[0], axis=1)
        tilt = np.degrees(np.arccos(np.clip(np.abs(axis_now @ axis), -1, 1))) if not ball else np.zeros(len(gap))
        slip = np.abs(along - along[0])
        reach = (getattr(c.first, "length", 0) or 0) / 2 + (getattr(c.second, "length", 0) or 0) / 2
        out = np.abs(along) > reach if reach else slip > 1
        wrong = (aside > 0.75) | (tilt > 1.5) | ((not ball) & out)
        if kinds == {"axle", "axle_hole"} and not (is_motor(rows[i][1]) or is_motor(rows[j][1])):
            turned = max(abs(about_axis(np, r[:3, :3], axis / np.linalg.norm(axis))) for r in relative)
            if turned > 3 and (gi, gj) not in keyed:
                keyed.add((gi, gj))
                report.add(True, "motion", f"an axle turns {turned:.0f} degrees inside a cross-shaped hole: {label(i)} and {label(j)}. "
                                           "Put them in one group, or use a part with a round hole")
        if wrong.any():
            k = int(np.argmax(wrong))
            worst = max(float(aside.max()), 0)
            key = tuple(sorted((names[gi], names[gj])))
            if key not in bad or worst > bad[key][0]:
                bad[key] = (worst, k, i, j, float(tilt.max()))
    for (a, b), (worst, k, i, j, tilt) in sorted(bad.items(), key=lambda x: -x[1][0]):
        report.add(True, "motion", f"{a} and {b} come apart at position {k}: {label(i)} and {label(j)} " +
                   (f"move {worst:.1f} LDU apart" if worst > 0.75 else f"tilt {tilt:.0f} degrees" if tilt > 1.5 else "slide out of each other"))
    return count


def about_axis(np, r, axis):
    """Signed angle of a rotation about an axis, in degrees."""
    s = np.array([r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]]) / 2
    return math.degrees(math.atan2(float(s @ axis), float((np.trace(r) - 1) / 2)))


def check_gears(np, meshes, gears, group, poses, moving, label, report):
    turning = 0
    for m in meshes:
        a, b = m["a"], m["b"]
        ga, gb = group[a], group[b]
        if ga == gb or not {ga, gb} & moving:
            continue
        A, B = gears[a], gears[b]
        ca, cb = np.append(A["center"], 1.0), np.append(B["center"], 1.0)
        axis_a, axis_b = np.array(A["axis"], float), np.array(B["axis"], float)
        worst, at, used = 0.0, 0, False
        for k in range(1, len(poses)):
            before, after = poses[k - 1], poses[k]
            u = before[ga][:3, :3] @ axis_a
            v = before[gb][:3, :3] @ axis_b
            ra = about_axis(np, after[ga][:3, :3] @ before[ga][:3, :3].T, u)
            rb = about_axis(np, after[gb][:3, :3] @ before[gb][:3, :3].T, v)
            if abs(ra) + abs(rb) > 0.01:
                used = True
            if "bevel" in m:
                # turn of each gear as seen from the frame that carries both axles, each about the line from the crossing to it
                old, new = ([p[g][:3, :3] @ d for g, d in ((ga, m["bevel"][0]), (gb, m["bevel"][1]))] for p in (before, after))
                frame = np.column_stack((*new, np.cross(*new))) @ np.column_stack((*old, np.cross(*old))).T
                turns = [about_axis(np, frame.T @ after[g][:3, :3] @ before[g][:3, :3].T, d) for g, d in zip((ga, gb), old)]
                error = turns[0] * A["teeth"] + turns[1] * B["teeth"]
                period = 360 * math.gcd(A["teeth"], B["teeth"])
                error = abs((error + period / 2) % period - period / 2) / max(A["teeth"], B["teeth"])
            elif "teeth" in A and "teeth" in B:
                if u @ v < 0:
                    v, rb = -v, -rb
                line0 = (before[gb] @ cb - before[ga] @ ca)[:3]
                line1 = (after[gb] @ cb - after[ga] @ ca)[:3]
                carrier = math.degrees(math.atan2(float(np.cross(line0, line1) @ u), float(line0 @ line1)))
                error = (ra - carrier) * A["teeth"] + (rb - carrier) * B["teeth"]
                period = 360 * math.gcd(A["teeth"], B["teeth"])          # whole turns between two positions look alike
                error = abs((error + period / 2) % period - period / 2) / max(A["teeth"], B["teeth"])
            else:
                first = "teeth" not in A                                 # the worm is part a
                worm, wheel, along, about = (ra, rb, u, v) if first else (rb, ra, v, u)
                gear, starts = (B, A.get("starts", 1)) if first else (A, B.get("starts", 1))
                out = ((before[ga] @ ca - before[gb] @ cb) * (1 if first else -1))[:3]           # from the gear to the worm
                # a right-hand thread: turned forwards, it pushes the teeth it touches back along its own axis
                expected = -worm * starts / gear["teeth"] * np.sign(np.cross(about, out) @ along)
                period = 360 * starts / gear["teeth"]
                error = abs((wheel - expected + period / 2) % period - period / 2)
            if error > worst:
                worst, at = error, k
        turning += used
        if worst > 1.0:
            report.add(True, "motion", f"gears slip between positions {at - 1} and {at}: {label(a)} and {label(b)}, "
                                       f"{worst:.1f} degrees off the ratio and direction of their teeth")
    return turning


def check_drive(edges, meshes, group, moving, names, inputs, report):
    """Every moving group needs something that holds it, and a chain of joints or gears back to an input."""
    touch, chain = defaultdict(set), defaultdict(set)
    for a, b in [(i, j) for i, j, _ in edges] + [(m["a"], m["b"]) for m in meshes]:
        ga, gb = group[a], group[b]
        if ga != gb:
            touch[ga].add(gb)
            touch[gb].add(ga)
            if ga in moving and gb in moving:
                chain[ga].add(gb)
                chain[gb].add(ga)
    alone = [names[g] for g in sorted(moving) if not touch[g]]
    if alone:
        report.look.append("[motion] moves, but no pin, axle, stud or gear joins it to another group: " + ", ".join(alone[:8]) +
                           (f" and {len(alone) - 8} more" if len(alone) > 8 else ""))
    if inputs:
        reached, stack = set(), [names.index(i) for i in inputs]
        while stack:
            g = stack.pop()
            if g not in reached:
                reached.add(g)
                stack.extend(chain[g] - reached)
        lost = [names[g] for g in sorted(moving - reached)]
        if lost:
            report.look.append(f"[motion] moves, but no joint or gear leads to it from {', '.join(inputs)}: " + ", ".join(lost[:8]))
        still = [i for i in inputs if names.index(i) not in moving]
        if still:
            report.add(True, "motion", "named as an input but does not move: " + ", ".join(still))
    elif moving:
        report.look.append('[motion] motion.json does not say what drives the movement. Pass inputs={"group": "hand" or "motor"} to save()')


def open_scene(file):
    global SCENE
    from ldraw_mujoco.interference import Scene
    SCENE = Scene(str(file), library=str(brick.LDRAW))
    return SCENE


def measure(jobs):
    """Depth of each (a, b, k, position and rotation of a, of b)."""
    from ldraw_mujoco.interference import TOLERANCE
    import numpy as np
    out = []
    for a, b, k, *where in jobs:
        for i, (r, p) in zip((a, b), where):
            SCENE.rotations[i], SCENE.positions[i] = r, p
            corners = SCENE.world(i, corners_of(np, SCENE.shapes[i]))
            SCENE.low[i], SCENE.high[i] = corners.min(axis=0), corners.max(axis=0)
        out.append((a, b, k, float(SCENE.depth(a, b, TOLERANCE)[0])))
    return out


def corners_of(np, s):
    return np.array([[x, y, z] for x in (s.low[0], s.high[0]) for y in (s.low[1], s.high[1]) for z in (s.low[2], s.high[2])])


def check_collisions(np, file, rows, group, poses, moving, edges, times, meshes, gears, accepted, report):
    from concurrent.futures import ProcessPoolExecutor
    from ldraw_mujoco.interference import TOLERANCE
    scene = open_scene(file)
    if len(scene.occurrences) != len(rows):
        raise RuntimeError(f"ldraw-mujoco read {len(scene.occurrences)} parts, the model has {len(rows)}")
    joined = {tuple(sorted((i, j))) for i, j, _ in edges}
    rot0, pos0 = np.array(scene.rotations), np.array(scene.positions)
    boxes = [corners_of(np, s) for s in scene.shapes]
    group = np.array(group)
    movers = np.isin(group, sorted(moving))

    def apart(a, b):
        """The boxes do not meet when seen along either part's own axes."""
        for i, j in ((a, b), (b, a)):
            seen = scene.local(i, scene.world(j, boxes[j]))
            s = scene.shapes[i]
            if (seen.min(axis=0) > s.high - TOLERANCE).any() or (seen.max(axis=0) < s.low + TOLERANCE).any():
                return True
        return False
    jobs, known = [], set()
    for k in range(len(poses)):
        for i in np.flatnonzero(movers) if k else []:
            m = poses[k, group[i]]
            scene.rotations[i], scene.positions[i] = m[:3, :3] @ rot0[i], m[:3, :3] @ pos0[i] + m[:3, 3]
            corners = scene.world(i, boxes[i])
            scene.low[i], scene.high[i] = corners.min(axis=0), corners.max(axis=0)
        for a, b in scene.overlapping():
            if k and (group[a] == group[b] or not (movers[a] or movers[b])) or apart(a, b):
                continue
            same = (a, b, *np.round(scene.rotations[a].T @ scene.rotations[b], 4).ravel(),
                    *np.round(scene.local(a, scene.positions[b][None])[0], 2))
            if same not in known:            # the same two parts in the same position relative to each other
                known.add(same)
                jobs.append((a, b, k, (scene.rotations[a].copy(), scene.positions[a].copy()),
                             (scene.rotations[b].copy(), scene.positions[b].copy())))
    report.facts["part_pairs_measured"] = len(jobs)
    n = min(4, max(1, (os.cpu_count() or 2) // 2), 1 + len(jobs) // 400)
    if n > 1:
        with ProcessPoolExecutor(n, initializer=open_scene, initargs=(file,)) as pool:
            found = [x for part in pool.map(measure, [jobs[i::n * 4] for i in range(n * 4)]) for x in part]
    else:
        found = measure(jobs)
    def label(i, k):
        x, y, z = (round(float(v)) for v in (poses[k, group[i]] @ [*rows[i][3], 1])[:3])
        return rows[i][1] + (f" in {rows[i][0]}" if rows[i][0] not in ("", rows[i][1]) else "") + f" at ({x} {y} {z})"

    def turn_that_fits(mesh):
        """Try other angles of one gear on its shaft. Returns the smallest turn in degrees that clears its teeth, or None."""
        i, other = (mesh["a"], mesh["b"]) if "teeth" not in gears[mesh["a"]] or gears[mesh["a"]]["teeth"] <= gears[mesh["b"]].get("teeth", 0) else (mesh["b"], mesh["a"])
        gear, pitch = gears[i], 360 / gears[i].get("teeth", 1)
        cases = [j for j in jobs if {j[0], j[1]} == {i, other}]
        cases, tries, trial = cases[::max(1, len(cases) // 6)][:6], [], []
        for n in range(24):
            degrees = (n if n < 12 else n - 24) * pitch / 24
            tries.append(degrees)
            for a, b, k, *where in cases:
                m, side = poses[k, group[i]], 0 if a == i else 1
                r = np.array(brick.about(tuple(m[:3, :3] @ np.array(gear["axis"], float)), degrees))
                centre = (m @ np.append(gear["center"], 1.0))[:3]
                turned = r @ where[side][0], centre + r @ (where[side][1] - centre)
                trial.append((a, b, n, *([turned, where[1]] if side == 0 else [where[0], turned])))
        depth = np.zeros(24)
        for _, _, n, d in measure(trial):
            depth[n] = max(depth[n], d)
        good = [n for n in range(24) if depth[n] <= max(TOLERANCE, depth.min() + 0.1)]
        # the middle of the range that fits, so that both sides have some room
        middle = min(good, key=lambda n: (-min(sum((n + s * q) % 24 in good for q in range(1, 6)) for s in (1, -1)), abs(tries[n])))
        return (tries[middle], rows[i][0]) if depth[middle] < 1.0 else (None, rows[i][0])

    toothed = {frozenset((m["a"], m["b"])): m for m in meshes}
    worst, hints = {}, 0
    for a, b, k, depth in found:
        if depth > TOLERANCE and (depth, -k) > worst.get((a, b), (0, 0)):
            worst[a, b] = (depth, -k)
    for (a, b), (depth, k) in sorted(worst.items(), key=lambda x: -x[1][0]):
        fits = (a, b) in joined
        if fits and (is_motor(rows[a][1]) or is_motor(rows[b][1])):
            continue
        where = f"at position {-k} of {len(times)} (t = {times[-k]:.2f})" if group[a] != group[b] and (movers[a] or movers[b]) else "at rest"
        text = f"{label(a, -k)} cuts {depth:.1f} LDU into {label(b, -k)}, {where}"
        reason = accepted.get(frozenset((rows[a][1], rows[b][1])))
        if reason:
            report.look.append(f"[collisions] accepted in motion.json ({reason}): {text}")
            continue
        mesh = toothed.get(frozenset((a, b)))
        if mesh and depth >= 1.0 and hints < 8:
            hints += 1
            degrees, name = turn_that_fits(mesh)
            text += (f". Tooth on tooth: turn all of {name or 'that shaft'} by {degrees:g} degrees about its axle at t = 0" if degrees is not None else
                     ". No other angle of the gear helps, so look at the distance between the axles, the direction and the ratio")
        report.add(depth >= (2.0 if fits and not mesh else 1.0), "collisions", text)


# --- savings and standing

def saving(model, report):
    """Where fewer, larger parts would do. Only plain bricks and plates lying flat, within one group and step."""
    sizes = {}
    for path in (brick.LDRAW / "parts").glob("3*.dat"):
        words = first_line(path.stem)[2:].split()
        if len(words) == 4 and words[0] in ("Brick", "Plate") and words[2] == "x" and words[1].isdigit() and words[3].isdigit():
            sizes[path.stem] = (words[0], int(words[1]), int(words[3]))
    by_size = {v: k for k, v in sizes.items()}
    tiles = defaultdict(list)
    for group, rows in model.groups.items():
        for step, number, colour, at, turn in rows:
            if number in sizes and abs(turn[1][1]) > 0.999:
                kind, w, d = sizes[number]
                along_x = abs(turn[0][0]) > 0.999
                if along_x or abs(turn[0][2]) > 0.999:
                    dx, dz = (d, w) if along_x else (w, d)
                    tiles[group, step, colour, kind, round(at[1], 1)].append((number, at[0] / 20, at[2] / 20, dx, dz))
    out = []
    for (group, _, colour, kind, y), items in tiles.items():
        used = set()
        for i, a in enumerate(items):
            for j in range(i + 1, len(items)):
                b = items[j]
                if {i, j} & used:
                    continue
                for axis in (0, 1):
                    o = 1 - axis
                    same = abs(a[1 + o] - b[1 + o]) < 0.01 and a[3 + o] == b[3 + o]
                    if same and abs(abs(a[1 + axis] - b[1 + axis]) - (a[3 + axis] + b[3 + axis]) / 2) < 0.01:
                        size = sorted((a[3 + axis] + b[3 + axis], a[3 + o]))
                        whole = by_size.get((kind, size[0], size[1]))
                        if whole:
                            used |= {i, j}
                            out.append(f"{group}: {a[0]} + {b[0]} -> {whole} ({kind} {size[0]} x {size[1]})")
                            break
    if out:
        report.facts["possible_savings"] = out[:20]


def stand(file, out, report):
    env = dict(os.environ, LDRAW_DIR=str(brick.LDRAW), PYTHONDONTWRITEBYTECODE="1")
    log = subprocess.run([str(brick.TOOLS / "python/bin/ldraw-mujoco"), "check", str(file.resolve()), "--library", str(brick.LDRAW),
                          "--shadow", str(SHADOW), "--output-dir", str(out.resolve())], env=env, capture_output=True, text=True)
    file = out / "check.json"
    if not file.is_file():
        report.skipped["stand"] = "ldraw-mujoco stopped: " + (log.stderr or log.stdout).strip()[-300:]
        return
    result = json.loads(file.read_text())
    hold = result["stages"].get("hold") or {}
    if "holds" not in hold:
        report.skipped["stand"] = f"ldraw-mujoco stopped earlier, at its {result.get('failed_stage')} check. Details: {file}"
        return
    report.done.append("stand")
    if not hold["holds"]:
        report.add(False, "stand", f"parts move while it stands still. Details: {file}")


# --- front end

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", help="folder with model.mpd, an .mpd file, or a library module's name")
    ap.add_argument("--quick", action="store_true", help="leave out collisions")
    ap.add_argument("--stand", action="store_true", help="also simulate it standing on a floor")
    ap.add_argument("--before", help="an earlier version, to compare the number of parts")
    ap.add_argument("--out", type=Path, help="report file (default: report.json next to the model)")
    ap.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.worker:
        with tempfile.TemporaryDirectory() as exact:
            a.worker.write_text(json.dumps(vars(worker(Path(a.model), a.quick, exact))), encoding="utf-8")
        return 0
    folder, file = folder_of(a.model)
    report = Report()
    model = brick.load(file)
    report.facts.update(name=folder.name if file.name == "model.mpd" else file.name, model=file.name, sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
                        parts=sum(model.bom().values()), part_and_colour_types=len(model.bom()))
    basic(model, report)
    report.done.append("basic")
    if a.before:
        old = sum(brick.load(folder_of(a.before)[1]).bom().values())
        report.facts.update(parts_before=old, parts_saved=old - report.facts["parts"])
    if not (WORKER.is_file() and (MECHA / "ldraw_mechanisms").is_dir() and (brick.LDRAW / "parts/3001.dat").is_file()):
        for name in ("assembly", "motion", "collisions"):
            report.skipped[name] = "its tools are not installed. Run ./setup.sh"
    elif not report.fix:
        saving(model, report)
        part = folder / ".check-worker.json" if a.out is None else a.out.with_suffix(".worker.json")
        env = dict(os.environ, BRICK_TOOLS=str(brick.TOOLS), LDRAW_DIR=str(brick.LDRAW), PYTHONDONTWRITEBYTECODE="1")
        run = subprocess.run([str(WORKER), str(Path(__file__).resolve()), str(file.resolve()), "--worker", str(part.resolve())]
                             + (["--quick"] if a.quick else []), env=env, capture_output=True, text=True)
        if run.returncode or not part.is_file():
            print((run.stderr or run.stdout).strip()[-2000:], file=sys.stderr)
            print("The checking tools stopped with the error above. Nothing beyond the basic check was checked.", file=sys.stderr)
            return 2
        more = json.loads(part.read_text())
        part.unlink()
        report.fix += more["fix"]
        report.look += more["look"]
        report.done += more["done"]
        report.skipped.update(more["skipped"])
        report.facts.update(more["facts"])
    if a.stand and WORKER.is_file() and not report.fix:
        stand(file.resolve(), (a.out.parent if a.out else folder).resolve() / "stand", report)
    elif "stand" not in report.done:
        report.skipped["stand"] = "fix the problems above first" if a.stand and report.fix else "add --stand to run it"
    for name in CHECKS:
        if name not in report.done and name not in report.skipped:
            report.skipped[name] = "fix the problems above first"
    out = a.out or folder / "report.json"
    out.write_text(json.dumps(vars(report), ensure_ascii=False, indent=1), encoding="utf-8")
    show(report, out)
    return 1 if report.fix else 0


def show(report, out):
    f = report.facts
    print(f"{f['name']}: {f['parts']} parts, {f['part_and_colour_types']} part and colour types" +
          (f", {f['parts_saved']} fewer than before" if f.get("parts_saved") else ""))
    for name, title in CHECKS.items():
        state = "not run" if name in report.skipped else next((word for word, rows in (("to fix ", report.fix), ("look at", report.look))
                                                                  if any(x.startswith(f"[{name}]") for x in rows)), "ok     ")
        print(f"  {state}  {title}" + (f" ({report.skipped[name]})" if name in report.skipped else ""))
    for title, rows in (("To fix", report.fix), ("Look at", report.look), ("Could use fewer parts", f.get("possible_savings", []))):
        if rows:
            print(f"\n{title}")
            for row in rows[:15]:
                print("  " + row)
            if len(rows) > 15:
                print(f"  and {len(rows) - 15} more in {out}")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as e:
        print(e, file=sys.stderr)
        sys.exit(2)
