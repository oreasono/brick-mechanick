#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Look up LDraw parts: size, and where the studs, holes, pins and axles are.

    python3 scripts/part.py 32316 3713           size and connection points
    python3 scripts/part.py --find beam 7        parts whose name has all these words

Positions are in the part's own axes: X right, -Y up, 20 = one stud, 1 = 0.4 mm. Needs the tools from ./setup.sh.
"""
import argparse
import math
import os
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402
import check  # noqa: E402

SHOW = ("stud", "stud_receptacle", "pin", "pin_hole", "axle", "axle_hole")


def find(words):
    words, found = [w.lower() for w in words], []
    for path in (brick.LDRAW / "parts").glob("*.dat"):
        name = check.first_line(path.stem)[2:].strip()
        have = name.lower().split()
        if not name.startswith(("~", "_", "=")) and all(w in have for w in words) and "sticker" not in have:
            found.append((len(name), path.stem, " ".join(name.split())))
    for _, number, name in sorted(found)[:40]:
        print(f"{number:12} {name}")
    print(f"{len(found)} found" + (", the 40 with the shortest names are listed" if len(found) > 40 else ""))


def places(at):
    """Positions as text. A full grid of more than four is written as ranges."""
    axes = [sorted({p[i] for p in at}) for i in range(3)]
    steps = [{round(b - a, 1) for a, b in zip(v, v[1:])} for v in axes]
    if len(at) > 4 and math.prod(map(len, axes)) == len(at) and all(len(s) < 2 for s in steps):
        return ", ".join(f"{n} {v[0]:g}" + (f" to {v[-1]:g} every {min(s):g}" if s else "") for n, v, s in zip("xyz", axes, steps))
    return "  ".join("(" + " ".join(f"{v:g}" for v in p) + ")" for p in sorted(at))


def describe(numbers):
    import tempfile
    sys.path[:0] = [str(check.NOVA)]
    from ldraw_tools.common import get_parts
    from ldraw_tools.connectivity import inspect_connections
    from ldraw_tools.validation import validate_file
    parts = get_parts(shadows=[str(check.SHADOW)])
    for number in numbers:
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "one.ldr"
            file.write_text(f"0 One part\n0 Name: one.ldr\n1 16 0 0 0 1 0 0 0 1 0 0 0 1 {number}.dat\n")
            document, _ = validate_file(str(file), parts)
            item = inspect_connections(document, parts).occurrences[0]
        b = item.local.bounds
        print(f"{number}  {brick.part_name(number)}")
        print("  from " + " ".join(f"{v:g}" for v in (b.min.x, b.min.y, b.min.z)) + "  to " + " ".join(f"{v:g}" for v in (b.max.x, b.max.y, b.max.z)))
        rows = defaultdict(set)
        for c in item.connections:
            if str(c.kind) in SHOW:
                axis = max("xyz", key=lambda n: abs(getattr(c.axis, n)))
                rows[str(c.kind), axis, round(c.length, 1)].add(tuple(round(getattr(c.position, n), 1) + 0.0 for n in "xyz"))
        low, high = (b.min.x, b.min.y, b.min.z), (b.max.x, b.max.y, b.max.z)
        for kind, axis, length in list(rows):
            i = "xyz".index(axis)
            if kind == "stud" and length > 8:                                    # tubes underneath
                del rows[kind, axis, length]
            elif kind.endswith("_hole"):                                         # hollows between studs, open on one side only
                inside = {p for p in rows[kind, axis, length] if low[i] + 1 < p[i] < high[i] - 1}
                if axis == "y":
                    rows["stud_receptacle", "y", 4.0] |= {p for p in rows[kind, axis, length] - inside if p[1] > 0}
                rows[kind, axis, length] = inside
                if not rows[kind, axis, length]:
                    del rows[kind, axis, length]
        studs = {p for (kind, *_), at in rows.items() if kind == "stud" for p in at}
        for key in [k for k in rows if k[0] == "stud_receptacle"]:                    # a hollow stud is not an underside
            rows[key] = {p for p in rows[key] if not any(max(abs(a - b) for a, b in zip(p, q)) <= 4 for q in studs)}
            under = {p for p in rows[key] if any(p[0] == q[0] and p[2] == q[2] for q in studs)}
            rows[key] = under or rows[key]                                        # places between the studs are left out
            if not rows[key]:
                del rows[key]
        for (kind, axis, length), at in sorted(rows.items(), key=lambda r: SHOW.index(r[0][0])):
            print(f"  {kind.replace('stud_receptacle', 'takes a stud').replace('_', ' ')}, along {axis}, {length:g} long: " +
                  places(at))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("part", nargs="+", help="part numbers, or words with --find")
    ap.add_argument("--find", action="store_true")
    a = ap.parse_args()
    if not (brick.LDRAW / "parts/3001.dat").is_file():
        sys.exit("The LDraw part library is not installed. Run ./setup.sh")
    if a.find:
        return find(a.part)
    for n in list(a.part):
        name = check.first_line(n) if (brick.LDRAW / "parts" / (n + ".dat")).is_file() else ""
        if "Moved to" in name:
            new = name.split()[-1]
            print(f"{n} is now called {new}")
            a.part[a.part.index(n)] = new
        elif not name:
            print(f"{n} is not in the LDraw library. Search with --find")
            a.part.remove(n)
    if not a.part:
        return 1
    if Path(sys.prefix).resolve() != (brick.TOOLS / "python").resolve():
        env = dict(os.environ, BRICK_TOOLS=str(brick.TOOLS), LDRAW_DIR=str(brick.LDRAW), PYTHONDONTWRITEBYTECODE="1")
        return subprocess.run([str(check.WORKER), str(Path(__file__).resolve()), *a.part], env=env).returncode
    describe(a.part)


if __name__ == "__main__":
    sys.exit(main())
