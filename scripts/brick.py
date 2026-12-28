#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Write LDraw models whose groups move, and reuse the mechanisms in library/.

Needs only Python 3.10 or newer, so it also runs in a web app's sandbox.

    python3 scripts/brick.py show gripper            groups and parts of a library module, with positions
    python3 scripts/brick.py show work/x/model.mpd   the same for any model
    python3 scripts/brick.py parts model.mpd         parts list as CSV

In a design file:

    from brick import Model, rot, spin, slide
    m = Model("Toll gate", author="Your name")
    m.part("frame", "32524", 71, at=(0, 0, 0), turn=rot("z", 90))
    m.part("gate", "32525", 4, at=(0, -20, 40))
    m.use("gripper", at=(0, -200, 0), name="claw")
    m.move("gate", lambda t: spin("z", -80 * t, through=(0, -20, 0)))
    m.save("work/toll-gate", inputs={"gate": "hand"})

LDraw units: X right, -Y up, Z towards the back, 20 = one stud, 8 = one plate, 24 = one brick,
1 = 0.4 mm. Angles are degrees. `turn` is the part's rotation, `at` its origin.
"""
import argparse
import csv
import json
import math
import os
import re
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TOOLS = Path(os.getenv("BRICK_TOOLS", REPO / ".tools")).expanduser().resolve()
LDRAW = Path(os.getenv("LDRAW_DIR", TOOLS / "ldraw")).expanduser()
UNIT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
STAY = (UNIT, (0.0, 0.0, 0.0))


# --- positions: a pose is (rotation, position); points move as rotation @ point + position

def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def apply(pose, point):
    r, p = pose
    return tuple(sum(r[i][k] * point[k] for k in range(3)) + p[i] for i in range(3))


def then(first, *rest):
    """Do the first movement, then the next ones."""
    for pose in rest:
        first = (mul(pose[0], first[0]), apply(pose, first[1]))
    return first


def about(axis, degrees):
    """Rotation about "x", "y", "z" or any direction (x, y, z), by the right-hand rule."""
    if isinstance(axis, str):
        axis = UNIT["xyz".index(axis.lower())]
    n = math.sqrt(sum(v * v for v in axis))
    x, y, z = (v / n for v in axis)
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    return tuple(tuple(round(v, 12) for v in row) for row in (
        (c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s),
        (y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s),
        (z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c))))


def rot(*pairs):
    """rot("x", 90, "y", 45): turn about the model's X axis, then about its Y axis."""
    out = UNIT
    for axis, degrees in zip(pairs[::2], pairs[1::2]):
        out = mul(about(axis, degrees), out)
    return out


def spin(axis, degrees, through=(0, 0, 0)):
    """Turn about a line: its direction, the angle, and any point on it."""
    r = about(axis, degrees)
    q = apply((r, (0, 0, 0)), through)
    return r, tuple(a - b for a, b in zip(through, q))


def slide(x=0, y=0, z=0):
    return UNIT, (x, y, z)


def between(a, b, f):
    """Part of the way from pose a to pose b: a steady turn about the axis that takes one to the other."""
    turn = mul(b[0], tuple(zip(*a[0])))
    axis = turn[2][1] - turn[1][2], turn[0][2] - turn[2][0], turn[1][0] - turn[0][1]
    size = math.sqrt(sum(v * v for v in axis))
    angle = math.degrees(math.atan2(size, turn[0][0] + turn[1][1] + turn[2][2] - 1))
    if size < 1e-3:                     # no turn, or half a turn, which has no single way round
        return (a if f < 0.5 else b)[0], tuple(p + (q - p) * f for p, q in zip(a[1], b[1]))
    axis = tuple(v / size for v in axis)
    shift = tuple(q - p for p, q in zip(apply((turn, (0, 0, 0)), a[1]), b[1]))
    along = sum(p * q for p, q in zip(shift, axis))
    flat = tuple(p - along * q for p, q in zip(shift, axis))
    side = tuple(axis[i - 2] * flat[i - 1] - axis[i - 1] * flat[i - 2] for i in range(3))
    half = math.tan(math.radians(angle / 2))
    through = tuple((p + q / half) / 2 for p, q in zip(flat, side))
    return then(a, spin(axis, angle * f, through), (UNIT, tuple(f * along * v for v in axis)))


def meet(a, ra, b, rb, side=1):
    """Where two links join, in their plane: the point at distance ra from a and rb from b. side 1 or -1 picks which one."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy)
    along = (ra * ra - rb * rb + d * d) / (2 * d) if d else 0
    if not d or abs(along) > ra:
        raise ValueError(f"links of {ra:g} and {rb:g} cannot join across {d:.1f}")
    across = side * math.sqrt(ra * ra - along * along)
    return a[0] + (along * dx - across * dy) / d, a[1] + (along * dy + across * dx) / d


def proper(r, where):
    square = mul(r, tuple(zip(*r)))
    det = sum(r[0][i] * (r[1][(i + 1) % 3] * r[2][(i + 2) % 3] - r[1][(i + 2) % 3] * r[2][(i + 1) % 3])
              for i in range(3))
    if any(abs(square[i][j] - UNIT[i][j]) > 2e-3 for i in range(3) for j in range(3)) or det < 0:
        raise ValueError(f"{where}: the rotation stretches or mirrors the part. Use rot() or the opposite-hand part")
    return r


# --- part and colour names

def part_name(number):
    path = LDRAW / "parts" / (number + ".dat")
    if path.is_file():
        with path.open(encoding="utf-8", errors="replace") as f:
            name = " ".join(f.readline()[2:].split()).lstrip("~=_ ")
        return part_name(name.split()[-1]) if name.startswith("Moved to ") else name
    return _known()[0].get(number, "")


def colours():
    """Colour number to name."""
    path, out = LDRAW / "LDConfig.ldr", {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            m = re.match(r"0 !COLOUR (\S+)\s+CODE\s+(\d+)", line)
            if m:
                out[int(m[2])] = m[1].replace("_", " ")
    return out or _known()[1]


def _known(cache=[]):
    """Without the LDraw library: the names already used in this repository's parts lists."""
    if not cache:
        names, tints = {}, {}
        for path in [*REPO.glob("library/*/parts.csv"), *REPO.glob("examples/*/parts.csv")]:
            for row in csv.DictReader(path.read_text(encoding="utf-8-sig").splitlines()):
                if row.get("part") and row.get("name"):
                    names[row["part"]] = row["name"]
                if row.get("colour") and (row.get("colour_id") or "").isdigit():
                    tints[int(row["colour_id"])] = row["colour"]
        cache.append((names, tints))
    return cache[0]


# --- models

class Model:
    def __init__(self, title, author="", licence=""):
        self.title, self.author, self.licence = title, author, licence
        self.groups = {}      # name -> list of (step, part, colour, position, rotation), as the group is built
        self.poses = {}       # name -> function of t (0 to 1) giving where the group is
        self.steps = [""]     # building steps, in order
        self.credits = []
        self.printed_parts = {}      # name -> [(a, b, c)] in LDU, for 3D-printed parts

    def step(self, title=""):
        """Start the next building step. Parts added from here on belong to it."""
        if any(row[0] == len(self.steps) - 1 for rows in self.groups.values() for row in rows):
            self.steps.append(title)
        else:
            self.steps[-1] = title

    def part(self, group, number, colour, at, turn=UNIT):
        number = str(number).removesuffix(".dat")
        proper(turn, f"{group}: {number}")
        self.groups.setdefault(group, []).append((len(self.steps) - 1, number, int(colour), tuple(map(float, at)), turn))
        self.poses.setdefault(group, lambda t: STAY)

    def printed(self, name, file):
        """Add a 3D-printed part from an STL file in millimetres with Z up. Then place it with part(group, name, ...).

        The STL's X, Y and Z become the model's X, Z and -Y (up), and its origin becomes the part's origin.
        """
        import stl
        if not re.fullmatch(r"[a-z][a-z0-9-]*", name) or (LDRAW / "parts" / (name + ".dat")).is_file():
            raise ValueError(f"{name}: use small letters, digits and hyphens, starting with a letter")
        faces = stl.triangles(Path(file).read_bytes())
        _, problems = stl.inspect(faces)
        if problems:
            raise ValueError(f"{file}: " + "; ".join(problems))
        self.printed_parts[name] = [tuple((x * 2.5, -z * 2.5, y * 2.5) for x, y, z in f) for f in faces]

    def use(self, source, at=(0, 0, 0), turn=UNIT, name=None, time=None, drop=None):
        """Add a library module, or any model.mpd with its motion.json. Returns the new groups' names.

        time: how far the module's own movement is at t, for example lambda t: 1 - t to run it backwards.
        drop: function (group, part number, position) that is true for parts to leave out.
        """
        folder = source_folder(source)
        other = load(folder)
        proper(turn, name or other.title)
        prefix, place = (name or other.title) + ": ", (turn, tuple(map(float, at)))
        base = len(self.steps) - 1
        for step in range(1, len(other.steps)):
            self.steps.append(other.steps[step])
        for group, rows in other.groups.items():
            kept = [(base + s, p, c, x, r) for s, p, c, x, r in rows if not (drop and drop(group, p, x))]
            if not kept:
                continue
            self.groups[prefix + group] = kept
            pose = other.poses[group]
            self.poses[prefix + group] = lambda t, pose=pose: then(pose(time(t) if time else t), place)
        self.printed_parts.update(other.printed_parts)
        self.credits.append(f"{other.title} by {other.author or 'unknown'}" +
                            (f", {other.licence}" if other.licence else ""))
        return [prefix + g for g in other.groups if prefix + g in self.groups]

    def move(self, groups, movement):
        """movement(t) is a spin(), slide() or then(...) in the model's own axes, on top of what the group already does."""
        for group in [groups] if isinstance(groups, str) else groups:
            if group not in self.groups:
                raise ValueError(f"No group named {group!r}. Groups: {', '.join(self.groups)}")
            before = self.poses[group]
            self.poses[group] = lambda t, before=before: then(before(t), movement(t))

    def placed(self, t=0.0):
        """(group, part, colour, position, rotation) of every part at time t."""
        for group, rows in self.groups.items():
            pose = self.poses[group](t)
            for _, number, colour, at, turn in rows:
                r, p = then((turn, at), pose)
                yield group, number, colour, p, r

    def bom(self):
        return Counter((n, c) for rows in self.groups.values() for _, n, c, _, _ in rows)

    def save(self, folder, steps=36, repeat="there and back", inputs=None, separates=(), accept=()):
        """Write model.mpd, motion.json and parts.csv.

        repeat: "there and back" when t = 1 is the far end, "loop" when t = 1 is the start again.
        inputs: the groups a person or a motor moves, such as {"crank": "hand"} or {"axle": "motor"}.
        separates: pairs of groups whose joint opens on purpose, such as [("lock pin", "gate")].
        accept: overlaps that are right although the part shapes say otherwise, each with its reason,
                such as [("72040", "43093", "the pin sits in the cone's peg hole")].
        """
        if repeat not in ("there and back", "loop"):
            raise ValueError('repeat is "there and back" or "loop"')
        for group in [*(inputs or {}), *(g for pair in separates for g in pair)]:
            if group not in self.groups:
                raise ValueError(f"no group named {group!r}. Groups: {', '.join(self.groups)}")
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        times = [k / (steps if repeat == "loop" else steps - 1) for k in range(steps)]
        table = [[_twelve(proper_pose(self.poses[g](t), g)) for g in self.groups] for t in times]
        motion = {"unit": "LDU, 1 LDU = 0.4 mm", "axes": "LDraw: X right, -Y up", "repeat": repeat,
                  "format": "positions[step][group] = 9 rotation numbers, row by row, then x y z",
                  "groups": list(self.groups), "positions": table}
        if inputs:
            motion["inputs"] = inputs
        if separates:
            motion["separates"] = [list(pair) for pair in separates]
        if accept:
            motion["accepted_overlaps"] = [list(row) for row in accept]
        (folder / "motion.json").write_text(json.dumps(motion, ensure_ascii=False), encoding="utf-8")
        (folder / "model.mpd").write_bytes(self.mpd(table[0]).encode())
        write_parts(self.bom(), folder / "parts.csv", self.printed_parts)
        print(f"{folder}: {sum(self.bom().values())} parts, {len(self.bom())} part and colour types, "
              f"{len(self.groups)} groups, {steps} positions")

    def mpd(self, rest):
        slug = _slug(self.title)
        files, used = {}, set()
        for group in self.groups:
            name = base = f"{slug}-{_slug(group)}"
            n = 1
            while name in used:
                n += 1
                name = f"{base}-{n}"
            used.add(name)
            files[group] = name + ".ldr"
        out = [f"0 FILE {slug}.ldr", f"0 {self.title}", f"0 Name: {slug}.ldr", f"0 Author: {self.author}"]
        if self.licence:
            out.append(f"0 // Licence: {self.licence}")
        out += [f"0 // Uses {c}" for c in self.credits]
        out += ["0 // Each group is one submodel. motion.json holds the full movement", "0 BFC CERTIFY CCW"]
        for group, numbers in zip(self.groups, rest):
            out.append(f"1 16 {_line(numbers)} {files[group]}")
        out.append("0 NOFILE")
        for group, rows in self.groups.items():
            out += [f"0 FILE {files[group]}", f"0 {group}", f"0 Name: {files[group]}", "0 BFC CERTIFY CCW"]
            for s, title in enumerate(self.steps):
                if s:
                    out.append("0 STEP")
                mine = [row for row in rows if row[0] == s]
                if title and mine:
                    out.append(f"0 // Step: {title}")
                out += [f"1 {c} {_line(_twelve((r, p)))} {n}.dat" for _, n, c, p, r in mine]
            out.append("0 NOFILE")
        used = {n for rows in self.groups.values() for _, n, *_ in rows}
        for name in self.printed_parts:
            if name in used:
                out += own_shape(name, self.printed_parts[name])
        return "\r\n".join(out) + "\r\n"


def own_shape(name, faces):
    """A 3D-printed part as a section of the model file, in the way LDraw writes part shapes."""
    number = lambda v: f"{v:.4f}".rstrip("0").rstrip(".") if abs(v) > 5e-5 else "0"
    return [f"0 FILE {name}.dat", f"0 3D-printed part {name}", f"0 Name: {name}.dat", "0 BFC CERTIFY CCW",
            *("3 16 " + " ".join(number(v) for p in f for v in p) for f in faces), "0 NOFILE"]


def proper_pose(pose, group):
    proper(pose[0], f"{group}, movement")
    return pose


def _slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "model"


def _twelve(pose):
    r, p = pose
    return [round(v, 6) + 0.0 for row in r for v in row] + [round(v, 5) + 0.0 for v in p]


def _line(n):
    return " ".join(f"{v:.6f}".rstrip("0").rstrip(".") if v else "0" for v in n[9:] + n[:9])


def source_folder(source):
    """A library module's name, a folder with model.mpd, or an .mpd file."""
    path = REPO / "library" / str(source)
    path = path if (path / "model.mpd").is_file() else Path(source)
    if path.is_dir() and not (path / "model.mpd").is_file():
        raise ValueError(f"{path} has no model.mpd")
    if not path.exists():
        names = ", ".join(sorted(p.parent.name for p in REPO.glob("library/*/model.mpd")))
        raise ValueError(f"{source} is neither a file, a folder nor a library module. Modules: {names}")
    return path


def load(source):
    """Read an MPD. Every line of its main model becomes one group."""
    path = Path(source)
    path = path / "model.mpd" if path.is_dir() else path
    sections, order, current = {}, [], None
    for row in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        row = row.strip()
        if row.upper().startswith("0 FILE "):
            current = row[7:].strip().lower()
            sections[current] = []
            order.append(current)
        elif row.upper() == "0 NOFILE":
            current = None
        else:
            if current is None:
                if order or not row:
                    continue
                current = path.name.lower()
                sections[current] = []
                order.append(current)
            sections[current].append(row)
    if not order:
        raise ValueError(f"{path} is empty")
    head = sections[order[0]]
    info = lambda key: next((r[len(key):].strip() for r in head if r.startswith(key)), "")
    model = Model(next((r[2:].strip() for r in head if r.startswith("0 ")), path.stem),
                  info("0 Author:"), info("0 // Licence:").split(". ")[0])

    for name in [s for s in order[1:] if s.endswith(".dat")]:
        rows = [r.split() for r in sections.pop(name)]
        order.remove(name)
        if any(r[0] in ("1", "4") for r in rows if r):
            raise ValueError(f"{path}: {name} is an embedded part that is not made of plain triangles")
        model.printed_parts[name.removesuffix(".dat")] = [
            tuple(tuple(map(float, r[k:k + 3])) for k in (2, 5, 8)) for r in rows if r and r[0] == "3"]

    def lines(section):
        step = 0
        for row in sections[section]:
            if row.upper() == "0 STEP":
                step += 1
            elif row.startswith("0 // Step: "):
                yield step, None, row[11:], None, None
            elif row.startswith("1 "):
                v = row.split(maxsplit=14)
                n = [float(x) for x in v[2:14]]
                yield step, v[14].strip().lower(), int(v[1]), tuple(n[:3]), (tuple(n[3:6]), tuple(n[6:9]), tuple(n[9:12]))
            elif row[:2] in ("2 ", "3 ", "4 ", "5 "):
                raise ValueError(f"{path}: {section} draws its own surfaces. Only parts from the LDraw library are supported")

    def parts(section, colour, depth=0):
        if depth > 20:
            raise ValueError(f"{path}: submodels refer to each other in a circle")
        for step, ref, c, at, turn in lines(section):
            if ref is None:
                while len(model.steps) <= step:
                    model.steps.append("")
                if depth == 0:
                    model.steps[step] = c
                continue
            c = colour if c == 16 else c
            if ref in sections:
                for _, n, cc, p, r in parts(ref, c, depth + 1):
                    r, p = then((r, p), (turn, at))
                    yield step, n, cc, p, r
            else:
                yield step, ref.removesuffix(".dat"), c, at, turn

    names, rest = Counter(), []
    for step, ref, c, at, turn in lines(order[0]):
        if ref is None:
            continue
        inside = ref in sections
        name = next((r[2:].strip() for r in sections[ref] if r.startswith("0 ")), ref) if inside else ref.removesuffix(".dat")
        names[name] += 1
        name = name if names[name] == 1 else f"{name} {names[name]}"
        rows = list(parts(ref, c)) if inside else [(0, name.split(" ")[0], c, (0, 0, 0), UNIT)]
        model.groups[name] = [(step + s, n, cc, p, r) for s, n, cc, p, r in rows]
        rest.append((name, (turn, at)))
    last = max((row[0] for rows in model.groups.values() for row in rows), default=0)
    model.steps += [""] * (last + 1 - len(model.steps))
    file = path.parent / "motion.json"
    motion = json.loads(file.read_text(encoding="utf-8")) if file.is_file() else {}
    table = motion.get("positions")
    if table and len(motion.get("groups", [])) == len(rest):
        n = len(table)
        loop = motion.get("repeat") == "loop"

        def pose(i):
            def at_time(t):
                x = t % 1 * n if loop else min(1, max(0, t)) * (n - 1)
                k = round(x)
                saved = lambda k: ((tuple(table[k][i][:3]), tuple(table[k][i][3:6]), tuple(table[k][i][6:9])), tuple(table[k][i][9:]))
                if abs(x - k) < 1e-6:
                    return saved(k % n)
                k = math.floor(x)
                return between(saved(k), saved((k + 1) % n), x - k)
            return at_time
        for i, (name, _) in enumerate(rest):
            model.poses[name] = pose(i)
        model.motion = motion
    else:
        for name, still in rest:
            model.poses[name] = lambda t, still=still: still
        model.motion = None
    return model


def write_parts(bom, path, printed=()):
    tint = colours()
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["part", "name", "colour_id", "colour", "quantity"])
        for (n, c), q in sorted(bom.items()):
            w.writerow([n, "3D-printed part" if n in printed else part_name(n), c, tint.get(c, ""), q])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["show", "parts"])
    ap.add_argument("model", help="library module, folder with model.mpd, or .mpd file")
    ap.add_argument("--out", type=Path, help="for parts: CSV file to write")
    a = ap.parse_args()
    model = load(source_folder(a.model))
    if a.command == "parts":
        target = a.out or Path("parts.csv")
        write_parts(model.bom(), target, model.printed_parts)
        print(f"{target}: {sum(model.bom().values())} parts")
        return
    tint = colours()
    print(f"{model.title}: {sum(model.bom().values())} parts, {len(model.groups)} groups. Positions in LDU at the start of the movement")
    if model.motion:
        print(f"Movement: {len(model.motion['positions'])} positions, {model.motion['repeat']}")
    seen = None
    for group, number, colour, p, r in model.placed(0):
        if group != seen:
            still = not model.motion or all(model.poses[group](k / 40) == model.poses[group](0) for k in range(41))
            print(f"\n{group}" + ("" if still else "  (moves)"))
            seen = group
        axes = " ".join("%s>%s" % (n, "".join("%+.2g%s" % (r[i][j], "xyz"[i]) if abs(abs(r[i][j]) - 1) > 1e-3 else
                                              ("+" if r[i][j] > 0 else "-") + "xyz"[i]
                                              for i in range(3) if abs(r[i][j]) > 1e-3)) for j, n in enumerate("xyz"))
        print(f"  {number:9} {part_name(number)[:44]:44} {tint.get(colour, colour)!s:20} "
              f"at {p[0]:8.2f} {p[1]:8.2f} {p[2]:8.2f}   {axes}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as e:
        sys.exit(str(e))
