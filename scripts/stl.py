#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check an STL file before it is printed: size, closed surface, volume.

    python3 scripts/stl.py work/crane/prints/hook.stl

Sizes are read as millimetres. To use the part in a design, add it with m.printed("print-hook", "prints/hook.stl")
and place it like any other part. It then takes part in the collision check, the pictures and the parts list.
Exit code: 0 ready to print, 1 something to fix.
"""
import math
import struct
import sys
from collections import Counter
from pathlib import Path


def triangles(data):
    """[(a, b, c)] of a binary or text STL."""
    if len(data) >= 84 and len(data) == 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
        return [(v[3:6], v[6:9], v[9:12]) for v in struct.iter_unpack("<12f2x", data[84:])]
    points = [tuple(map(float, row.split()[1:4])) for row in data.decode("ascii", errors="replace").splitlines()
              if row.strip().lower().startswith("vertex")]
    if not points or len(points) % 3:
        raise ValueError("this is not a complete STL file")
    return list(zip(points[::3], points[1::3], points[2::3]))


def inspect(faces):
    edges, volume, flat = Counter(), 0.0, 0
    key = lambda p: tuple(round(x, 4) + 0.0 for x in p)
    for a, b, c in faces:
        u, v = [q - p for p, q in zip(a, b)], [q - p for p, q in zip(a, c)]
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        flat += math.hypot(*n) < 1e-9
        volume += sum(p * q for p, q in zip(a, n)) / 6
        a, b, c = key(a), key(b), key(c)
        for p, q in ((a, b), (b, c), (c, a)):
            if p != q:
                edges[p, q] += 1
    points = [p for f in faces for p in f]
    low, high = ([pick(p[i] for p in points) for i in range(3)] for pick in (min, max))
    fix = []
    open_edges = sum(1 for (p, q), n in edges.items() if edges[q, p] != n)
    if open_edges:
        fix.append(f"the surface is not closed: {open_edges} edges have no partner, or some faces point the wrong way")
    if volume <= 0:
        fix.append("the surface is inside out")
    size = [h - l for l, h in zip(low, high)]
    if max(size) < 2 or max(size) > 400:
        fix.append(f"{max(size):.3g} mm is an unlikely size. Is the file in millimetres?")
    return {"size_mm": size, "low_mm": low, "volume_cm3": volume / 1000, "faces": len(faces), "flat_faces": flat}, fix


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    facts, fix = inspect(triangles(Path(sys.argv[1]).read_bytes()))
    print(" x ".join(f"{x:.2f}" for x in facts["size_mm"]) + f" mm, {facts['volume_cm3']:.2f} cm3, {facts['faces']} faces, "
          "lowest corner at " + ", ".join(f"{x:.2f}" for x in facts["low_mm"]))
    print("ok: closed and ready to print" if not fix else "To fix")
    for row in fix:
        print("  " + row)
    return 1 if fix else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        sys.exit(f"Error: {e}")
