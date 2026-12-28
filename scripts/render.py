#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Ray-traced pictures and video of a design, with soft light and real shadows.

    python3 scripts/render.py work/toll-gate                     images/render.png
    python3 scripts/render.py work/toll-gate --angle 60 15       from another side: degrees around, degrees above
    python3 scripts/render.py work/toll-gate --at 0.5            half-way through the movement
    python3 scripts/render.py work/toll-gate --video --orbit 15  render.mp4, one full movement

Needs ./setup.sh --render. Everything runs on this computer. It uses the graphics chip where Mitsuba can
(Metal on a Mac, CUDA on an NVIDIA card) and the processor everywhere else, which takes longer.
--size sets the picture in pixels. --quality sets the rays for each pixel: less is faster, more has less grain.
viewer.py makes quick pictures of the same views. Use this for the ones people will look at closely.
"""
import argparse
import math
import os
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402
import viewer  # noqa: E402

UP = ((1, 0, 0), (0, -1, 0), (0, 0, -1))          # LDraw has -Y up, the picture has +Y up


@contextmanager
def quietly():
    """Mitsuba warns about every way of rendering this computer does not have."""
    loud = os.dup(2)
    with open(os.devnull, "w") as nowhere:
        os.dup2(nowhere.fileno(), 2)
    try:
        yield
    finally:
        os.dup2(loud, 2)
        os.close(loud)


def load_mitsuba():
    """Mitsuba, numpy and the first way of rendering that really works here."""
    with quietly():
        try:
            import numpy as np
            import mitsuba as mi
        except Exception as e:                      # without a system library it fails with a NameError
            raise ImportError("Mitsuba does not start") from e
        return mi, np, choose(mi)


def choose(mi):
    ready = set(mi.variants())
    for name in ("metal_ad_rgb", "cuda_ad_rgb", "llvm_ad_rgb", "scalar_rgb"):
        if name in ready:
            try:
                mi.set_variant(name)
                mi.render(mi.load_dict({"type": "scene", "integrator": {"type": "path"}, "light": {"type": "constant"}, "ball": {"type": "sphere"},
                                        "sensor": {"type": "perspective", "film": {"type": "hdrfilm", "width": 8, "height": 8}}}), spp=1).numpy()
                return name
            except Exception:
                continue
    raise ImportError("no way of rendering works")


def linear(colour):
    v = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v]


def material(colour):
    surface = {"type": "twosided", "inside": {
        "type": "principled", "base_color": {"type": "rgb", "value": linear(colour["hex"])}, "specular": 0.5,
        "roughness": 0.75 if colour["rubber"] else 0.3, "metallic": 0.55 if colour["metal"] else 0.0}}
    return {"type": "mask", "opacity": 0.45, "inside": surface} if colour["alpha"] < 1 else surface


def smooth(np, faces):
    """Corners and their normals. Faces that meet at less than 35 degrees share a normal, so round parts look round."""
    faces = np.asarray(faces, float).reshape(-1, 3, 3)
    normal = np.cross(faces[:, 1] - faces[:, 0], faces[:, 2] - faces[:, 0])
    size = np.linalg.norm(normal, axis=1)
    faces, normal = faces[size > 1e-9], normal[size > 1e-9] / size[size > 1e-9, None]
    points, normal = faces.reshape(-1, 3), np.repeat(normal, 3, axis=0)
    _, corner = np.unique(np.round(points * 50).astype(np.int64), axis=0, return_inverse=True)
    order = np.argsort(corner.ravel(), kind="stable")
    ends = np.flatnonzero(np.diff(corner.ravel()[order])) + 1
    out = normal.copy()
    for at in np.split(order, ends):
        near = normal[at]
        total = ((near @ near.T) > 0.82) @ near
        out[at] = total / np.maximum(np.linalg.norm(total, axis=1, keepdims=True), 1e-9)
    return points, out


def write_ply(np, path, points, normals):
    data = np.zeros(len(points), dtype=[(n, "<f4") for n in ("x", "y", "z", "nx", "ny", "nz")])
    for i, n in enumerate("xyz"):
        data[n], data["n" + n] = points[:, i], normals[:, i]
    faces = np.zeros(len(points) // 3, dtype=[("n", "u1"), ("i", "<i4", 3)])
    faces["n"], faces["i"] = 3, np.arange(len(points)).reshape(-1, 3)
    head = ["ply", "format binary_little_endian 1.0", f"element vertex {len(points)}", *(f"property float {n}" for n in data.dtype.names),
            f"element face {len(faces)}", "property list uchar int vertex_indices", "end_header", ""]
    path.write_bytes("\n".join(head).encode() + data.tobytes() + faces.tobytes())


class Studio:
    def __init__(self, mi, np, model, only, folder):
        self.mi, self.np, self.model = mi, np, model
        shapes, colours, done, pieces = viewer.Shapes(model.printed_parts), viewer.palette(), {}, {}
        grey = {"hex": "#999999", "alpha": 1, "rubber": False, "metal": False}
        for group, rows in model.groups.items():
            for _, number, colour, at, turn in rows if not only or group in only else ():
                if number not in done:
                    by_colour = {}
                    for own, *points in shapes.read(number + ".dat")[0]:
                        by_colour.setdefault(own, []).append(points)
                    done[number] = {own: smooth(np, faces) for own, faces in by_colour.items()}
                turn = np.array(turn, float)
                for own, (points, normals) in done[number].items():
                    pieces.setdefault((group, str(colour) if own in ("16", "24") else own), []).append((points @ turn.T + at, normals @ turn.T))
        self.meshes, self.corners = [], {}
        for i, ((group, colour), parts) in enumerate(pieces.items()):
            points, normals = (np.vstack(x) for x in zip(*parts))
            write_ply(np, folder / f"{i}.ply", points, normals)
            self.meshes.append((group, str(folder / f"{i}.ply"), material(colours.get(colour, grey))))
            self.corners.setdefault(group, []).append(np.array(np.meshgrid(*zip(points.min(axis=0), points.max(axis=0)))).reshape(3, -1).T)
        times = [k / 12 for k in range(13)] if model.motion else [0]
        self.reach = np.vstack([corners @ m[:3, :3].T + m[:3, 3] for t in times for g in self.corners for m in [self.pose(g, t)] for corners in self.corners[g]])

    def pose(self, group, t):
        turn, at = self.model.poses[group](t)
        m = self.np.eye(4)
        m[:3, :3], m[:3, 3] = self.np.array(UP) @ self.np.array(turn), self.np.array(UP) @ self.np.array(at)
        return m

    def shot(self, t, around, above, width, height, rays, seed=0):
        mi, np, T = self.mi, self.np, self.mi.ScalarTransform4f
        az, el = math.radians(around), math.radians(above)
        toward = np.array([math.sin(az) * math.cos(el), math.sin(el), math.cos(az) * math.cos(el)])
        right = np.array([math.cos(az), 0, -math.sin(az)])
        up = np.cross(toward, right)
        low, high = self.reach.min(axis=0), self.reach.max(axis=0)
        middle, size, slope = (low + high) / 2, float(np.linalg.norm(high - low)), math.tan(math.radians(12))
        for _ in range(4):                          # stand back until every position fits, and centre what is seen
            p = self.reach - middle
            away = 1.06 * max((p @ toward + abs(p @ up) / slope).max(), (p @ toward + abs(p @ right) / (slope * width / height)).max())
            x, y = (p @ right) / (away - p @ toward), (p @ up) / (away - p @ toward)
            middle = middle + ((x.max() + x.min()) * right + (y.max() + y.min()) * up) / 2 * away
        side = az - math.radians(55)
        lamp = middle + size * np.array([math.sin(side) * 0.8, 1.15, math.cos(side) * 0.8])
        rgb = lambda *v: {"type": "rgb", "value": list(v)}
        scene = {
            "type": "scene", "integrator": {"type": "path", "max_depth": 7},
            "sky": {"type": "constant", "radiance": rgb(0.66, 0.69, 0.72)},
            "floor": {"type": "rectangle", "bsdf": {"type": "diffuse", "reflectance": rgb(0.8, 0.82, 0.84)},
                      "to_world": T().translate([float(middle[0]), float(low[1] - 0.5), float(middle[2])]).rotate([1, 0, 0], -90).scale([size * 30] * 3)},
            "lamp": {"type": "rectangle", "emitter": {"type": "area", "radiance": rgb(10, 9.6, 9)},
                     "to_world": T().look_at(origin=lamp.tolist(), target=middle.tolist(), up=[0, 1, 0.01]).scale([size * 0.3] * 3)},
            "camera": {"type": "perspective", "fov": 24, "fov_axis": "y", "near_clip": 1.0, "far_clip": 1e6, "sampler": {"type": "independent"},
                       "to_world": T().look_at(origin=(middle + toward * away).tolist(), target=middle.tolist(), up=up.tolist()),
                       "film": {"type": "hdrfilm", "width": width, "height": height, "pixel_format": "rgb"}}}
        for i, (group, file, look) in enumerate(self.meshes):
            scene[f"part{i}"] = {"type": "ply", "filename": file, "to_world": T(self.pose(group, t)), "bsdf": look}
        return mi.util.convert_to_bitmap(mi.render(mi.load_dict(scene), spp=rays, seed=seed))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", help="folder with model.mpd, or a library module's name")
    ap.add_argument("--out", type=Path, help="folder for the results (default: next to the model)")
    ap.add_argument("--angle", nargs=2, type=float, default=(35, 22), metavar=("AROUND", "ABOVE"))
    ap.add_argument("--at", type=float, default=0, metavar="T", help="how far the movement has got, from 0 to 1")
    ap.add_argument("--only", nargs="+", metavar="GROUP")
    ap.add_argument("--size", nargs=2, type=int, metavar=("WIDTH", "HEIGHT"), help="default 1600 1200, video 1280 720")
    ap.add_argument("--quality", type=int, metavar="RAYS", help="default 256, video 64")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--seconds", type=float, default=6, help="length of the video (default 6)")
    ap.add_argument("--orbit", type=float, default=0, help="degrees the camera swings to each side in the video")
    a = ap.parse_args()
    if not (brick.LDRAW / "parts/3001.dat").is_file():
        sys.exit("The renderer needs the LDraw part library. Run ./setup.sh first")
    python = brick.TOOLS / "python/bin/python"
    try:
        mi, np, way = load_mitsuba()
    except ImportError:
        if not python.exists() or Path(sys.prefix).resolve() == (brick.TOOLS / "python").resolve():
            sys.exit("Ray-traced pictures need ./setup.sh --render. It also says what is missing")
        return subprocess.run([str(python), str(Path(__file__).resolve()), *sys.argv[1:]]).returncode
    source = brick.source_folder(a.model)
    folder = a.out or (source if source.is_dir() else source.parent)
    model = brick.load(source)
    wrong = [g for g in a.only or [] if g not in model.groups]
    if wrong:
        sys.exit(f"No group named {', '.join(wrong)}. Groups: {', '.join(model.groups)}")
    if a.video and not model.motion:
        sys.exit("Nothing moves in this model, so there is no video to make")
    device = {"metal_ad_rgb": "graphics chip (Metal)", "cuda_ad_rgb": "graphics card (CUDA)"}.get(way, "processor")
    width, height = a.size or ((1280, 720) if a.video else (1600, 1200))
    start = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        studio = Studio(mi, np, model, a.only, tmp)
        if a.video:
            out, count, loop = folder / "render.mp4", round(30 * a.seconds), model.motion.get("repeat") == "loop"
            for i in range(count):
                x = i / count
                t = x if loop else min(1, max(0, (1 - math.cos(2 * math.pi * x)) / 2 * 1.08 - 0.04))       # as in viewer.py
                studio.shot(t, a.angle[0] + a.orbit * math.sin(2 * math.pi * x), a.angle[1], width, height, a.quality or 64, i).write(str(tmp / f"{i:04d}.png"))
                if i == 4:
                    print(f"{count} pictures on the {device}, about {(time.time() - start) / 5 * count / 60:.0f} minutes", flush=True)
            folder.mkdir(parents=True, exist_ok=True)
            viewer.ffmpeg("-framerate", 30, "-i", tmp / "%04d.png", "-c:v", "libx264", "-crf", 16, "-pix_fmt", "yuv420p", "-movflags", "+faststart", out)
        else:
            out = folder / "images/render.png"
            out.parent.mkdir(parents=True, exist_ok=True)
            studio.shot(a.at, *a.angle, width, height, a.quality or 256).write(str(out))
    print(f"{out}: {width} x {height}, {time.time() - start:.0f} seconds on the {device}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        sys.exit(f"Error: {e}")
