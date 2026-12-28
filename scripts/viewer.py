#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Show a design: an offline page to turn and move it, plus pictures, video and building instructions.

    python3 scripts/viewer.py work/toll-gate                     viewer.html
    python3 scripts/viewer.py work/toll-gate --pictures          also images/cover.png, front, side, back, top, inside and moved
    python3 scripts/viewer.py work/toll-gate --angle 35 10       one picture from this side, to compare with a photo
    python3 scripts/viewer.py work/toll-gate --video             also motion.mp4 and preview.gif
    python3 scripts/viewer.py work/toll-gate --manual en ja      also manual.en.html and manual.ja.html

viewer.html needs only the LDraw library (./setup.sh) and opens in any browser, with no internet connection.
Pictures, video and manuals are taken from that page: ./setup.sh --video.
--angle takes degrees around the model (0 is the front, 90 the right side) and degrees above the ground.
--at sets how far the movement has got, from 0 to 1. The picture "moved" shows the far end.
--only shows some groups on their own, in pictures and video, such as --only "crank" "arm".
A manual shows one picture for each m.step() in the design. Step titles and the design's name are used as written.
For another language put translations in texts.<language>.json next to the model, as {"original": "translation"}.
"""
import argparse
import base64
import html
import json
import re
import struct
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

ASSETS = Path(__file__).resolve().parent / "assets"
SAME = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)), (0.0, 0.0, 0.0)


# --- part shapes from the LDraw library

class Shapes:
    def __init__(self, own):
        self.files = {name + ".dat": ([("16", *f) for f in faces], []) for name, faces in own.items()}
        self.own = own

    def find(self, name):
        name = name.replace("\\", "/").lower()
        for folder in ("parts", "p"):
            path = brick.LDRAW / folder / name
            if path.is_file():
                return path
        raise FileNotFoundError(f"{name} is not in the LDraw library at {brick.LDRAW}")

    def read(self, name):
        """[(colour, a, b, c)] and [(p, q)] of a file, with everything it refers to."""
        key = name.lower()
        if key in self.files:
            return self.files[key]
        faces, edges, flip, inside_out = [], [], False, False
        for row in self.find(name).read_text(encoding="utf-8", errors="replace").splitlines():
            v = row.split()
            if not v:
                continue
            if v[0] == "0":
                if v[1:2] == ["BFC"]:
                    if "INVERTNEXT" in v:
                        inside_out = True
                    elif "CW" in v:
                        flip = True
                    elif "CCW" in v:
                        flip = False
            elif v[0] == "1":
                n = [float(x) for x in v[2:14]]
                pose = (tuple(n[3:6]), tuple(n[6:9]), tuple(n[9:12])), tuple(n[:3])
                (a, b, c), (d, e, f), (g, h, i) = pose[0]
                mirrored = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g) < 0
                more, lines = self.read(" ".join(v[14:]))
                turn = mirrored != inside_out
                for colour, *points in more:
                    points = [brick.apply(pose, p) for p in points]
                    faces.append((v[1] if colour == "16" else colour, *(points[::-1] if turn else points)))
                edges += [(brick.apply(pose, p), brick.apply(pose, q)) for p, q in lines]
                inside_out = False
            elif v[0] in "234":
                n = [float(x) for x in v[2:]]
                p = [tuple(n[k:k + 3]) for k in range(0, 3 * int(v[0]), 3)]
                if v[0] == "2":
                    edges.append(tuple(p))
                else:
                    p = p[::-1] if flip else p
                    faces.append((v[1], p[0], p[1], p[2]))
                    if v[0] == "4":
                        faces.append((v[1], p[2], p[3], p[0]))
        self.files[key] = faces, edges
        return faces, edges

    def packed(self, number):
        faces, edges = self.read(number + ".dat")
        far = max((abs(x) for _, *points in faces for p in points for x in p), default=1.0)
        scale = max(0.01, far / 32000)
        pack = lambda points: base64.b64encode(struct.pack(f"<{3 * len(points)}h", *(round(x / scale) for p in points for x in p))).decode()
        by_colour = {}
        for colour, *points in faces:
            by_colour.setdefault(colour, []).extend(points)
        return {"name": "3D-printed part" if number in self.own else brick.part_name(number) or number, "scale": scale, "edges": pack([p for e in edges for p in e]),
                "faces": {c: pack(points) for c, points in by_colour.items()}}


def palette():
    out = {}
    for row in (brick.LDRAW / "LDConfig.ldr").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"0 !COLOUR (\S+)\s+CODE\s+(\d+)\s+VALUE\s+(#\w{6})", row)
        if m:
            alpha = re.search(r"ALPHA\s+(\d+)", row)
            out[m[2]] = {"name": m[1].replace("_", " "), "hex": m[3], "alpha": int(alpha[1]) / 255 if alpha else 1,
                         "rubber": "RUBBER" in row, "metal": any(w in row for w in ("CHROME", "METAL", "PEARLESCENT"))}
    return out


# --- the page

def page(model):
    names = list(model.groups)
    motion = model.motion or {}
    rest = [[*(x for row in turn for x in row), *at] for turn, at in (model.poses[g](0) for g in names)]
    parts = [{"g": g, "p": number, "c": str(colour), "s": step, "m": [round(x, 6) for x in (*(v for row in turn for v in row), *at)]}
             for g, name in enumerate(names) for step, number, colour, at, turn in model.groups[name]]
    shapes = Shapes(model.printed_parts)
    data = {"title": model.title, "groups": names, "parts": parts, "positions": motion.get("positions") or [rest],
            "repeat": motion.get("repeat"), "steps": len(model.steps), "step_names": model.steps,
            "shapes": {n: shapes.packed(n) for n in sorted({p["p"] for p in parts})}}
    colours = palette()
    used = {p["c"] for p in parts} | {c for s in data["shapes"].values() for c in s["faces"]}
    data["colours"] = {c: colours[c] for c in used if c in colours}
    text = (ASSETS / "viewer.html").read_text(encoding="utf-8")
    text = text.replace("__TITLE__", html.escape(model.title)).replace("__THREE__", (ASSETS / "three.min.js").read_text(encoding="utf-8"))
    return text.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))


class Camera:
    """The viewer page in a browser without a window."""
    def __enter__(self):
        from playwright.sync_api import Error, sync_playwright
        args = ["--enable-unsafe-swiftshader", "--hide-scrollbars"]
        try:
            self.play = sync_playwright().start()
            try:
                self.browser = self.play.chromium.launch(channel="chrome", args=args)
            except Error:
                self.browser = self.play.chromium.launch(args=args)
        except Exception as e:
            sys.exit(f"The browser did not start. Run ./setup.sh --video, it says what is missing.\n{str(e).strip()[:400]}")
        return self

    def __exit__(self, *_):
        self.browser.close()
        self.play.stop()

    def open(self, file, width, height, scale=1):
        self.tab = self.browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=scale)
        self.tab.on("pageerror", lambda e: sys.exit(f"The viewer page stopped: {e}"))
        self.tab.goto(file.resolve().as_uri())
        return self.tab

    def shot(self, path=None, kind="png", **what):
        self.tab.evaluate("o => window.brick.set(o)", what)
        return self.tab.screenshot(path=path, type=kind, **({"quality": 88} if kind == "jpeg" else {}))


VIEWS = {"cover": dict(az=35, el=22), "front": dict(az=0, el=3), "side": dict(az=90, el=3), "back": dict(az=180, el=3),
         "top": dict(az=0, el=89), "inside": dict(az=35, el=22, see=True)}


def pictures(camera, file, folder, views, only, t):
    out = folder / "images"
    out.mkdir(exist_ok=True)
    tab = camera.open(file, 1200, 900, 2)
    if "cover" in views and tab.evaluate("window.brick.positions") > 1:
        views["moved"] = dict(VIEWS["cover"], t=0.5 if tab.evaluate("window.brick.loop") else 1)
    for name, view in views.items():
        camera.shot(out / f"{name}.png", **{"close": True, "only": only, "t": t, **view})
    print(f"{out}: {', '.join(views)}")


def video(camera, file, folder, seconds, orbit, only):
    tab = camera.open(file, 1280, 720)
    if tab.evaluate("window.brick.positions") < 2:
        sys.exit("Nothing moves in this model, so there is no video to make")
    loop = tab.evaluate("window.brick.loop")
    fps, count = 30, round(30 * seconds)
    import math
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(count):
            x = i / count
            t = x if loop else min(1, max(0, (1 - math.cos(2 * math.pi * x)) / 2 * 1.08 - 0.04))     # short rest at both ends
            camera.shot(Path(tmp) / f"{i:04d}.png", t=t, az=35 + orbit * math.sin(2 * math.pi * x), background="#eef1f3", only=only)
        source = ["-framerate", str(fps), "-i", f"{tmp}/%04d.png"]
        ffmpeg(*source, "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", folder / "motion.mp4")
        ffmpeg(*source, "-filter_complex", "fps=15,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96[p];"
               "[b][p]paletteuse=dither=none:diff_mode=rectangle", folder / "preview.gif")
    print(f"{folder / 'motion.mp4'}, {folder / 'preview.gif'}: {seconds:g} seconds")


def ffmpeg(*args):
    import shutil
    program = shutil.which("ffmpeg")
    if not program:
        import imageio_ffmpeg
        program = imageio_ffmpeg.get_ffmpeg_exe()
    run = subprocess.run([program, "-y", "-v", "error", *map(str, args)], capture_output=True, text=True)
    if run.returncode:
        sys.exit("ffmpeg stopped: " + run.stderr.strip()[-600:])


# --- building instructions

WORDS = {   # step, parts in this step, all parts, from the other side, finished
    "en": ("Step", "Add these parts", "All parts", "From the other side", "Finished"),
    "zh-CN": ("第 {} 步", "这一步的零件", "全部零件", "从另一侧看", "完成"),
    "ja": ("手順 {}", "使うパーツ", "パーツ一覧", "反対側から見た図", "完成"),
    "ko": ("{}단계", "이 단계의 부품", "전체 부품", "반대쪽에서 본 모습", "완성"),
    "de": ("Schritt", "Diese Teile", "Alle Teile", "Von der anderen Seite", "Fertig"),
    "fr": ("Étape", "Pièces à ajouter", "Toutes les pièces", "De l'autre côté", "Terminé"),
    "es": ("Paso", "Piezas de este paso", "Todas las piezas", "Desde el otro lado", "Terminado"),
}
STYLE = """*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,"PingFang SC","Hiragino Sans","Noto Sans CJK SC",sans-serif;color:#1b2733}
section{padding:28px 5vw;border-bottom:1px solid #dde3e7;break-inside:avoid;max-width:1200px;margin:auto}h1{font-size:34px;margin:0 0 8px}h2{font-size:24px;margin:0 0 14px}
h3{font-size:15px;margin:0 0 8px;color:#566573;font-weight:600}.do{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,1fr);gap:18px;align-items:end}img{max-width:100%;display:block}.do figure{margin:0}figcaption{font-size:13px;color:#566573}
.parts{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 16px;padding:12px;background:#eaf2f8;border-radius:12px}.parts div{width:104px;font-size:12px;line-height:1.35;text-align:center}.parts img{width:84px;height:63px;object-fit:contain;margin:auto;mix-blend-mode:multiply}.parts b{font-size:15px}.parts i{font-style:normal;font-size:11px;color:#566573}
@media print{section{border:0;break-after:page}}@media(max-width:640px){.do{grid-template-columns:1fr}}"""


def manual(camera, file, folder, source, model, languages):
    steps = len(model.steps)
    rows = [(s, n, str(c)) for group in model.groups.values() for s, n, c, _, _ in group]
    if steps == 1:
        print("This design has a single build step, so the manual has one picture. Add m.step(\"...\") calls between parts to split it.")
    picture = lambda **what: "data:image/jpeg;base64," + base64.b64encode(camera.shot(kind="jpeg", **what)).decode()
    camera.open(file, 220, 165)
    first = {}
    for i, (_, n, c) in enumerate(rows):
        first.setdefault((n, c), i)
    small = {key: picture(part=i, az=35, el=30) for key, i in first.items()}
    camera.tab.close()
    camera.open(file, 1000, 700)
    cover = picture(close=True)
    shots = []
    for k in range(1, steps + 1):
        az, seen = camera.tab.evaluate("k => window.brick.best(k)", k)       # the side from which most of the new parts can be seen
        shots.append((picture(step=k, fade=True, close=True, az=az), picture(step=k, fade=True, close=True, az=az + 180)))
        if seen < 60:
            print(f"Step {k}: the new parts are hidden from every side. Change the order, or put them on before what covers them")
    colours, names = palette(), {n: brick.part_name(n) or n for n, _ in first}

    def parts(counter, named=False):
        order = sorted(counter.items(), key=lambda x: (names[x[0][0]], x[0]))
        return '<div class="parts">' + "".join(f'<div><img src="{small[n, c]}" alt=""><b>{q}×</b> {n}<br>{html.escape(colours.get(c, {}).get("name", c))}{"<br><i>" + html.escape(names[n]) + "</i>" if named else ""}</div>'
                                               for (n, c), q in order) + "</div>"
    for lang in languages:
        w = WORDS[lang]
        dot, colon = ("：", "：") if lang in ("zh-CN", "ja") else (". ", ": ")
        notes = source / f"texts.{lang}.json"
        texts = json.loads(notes.read_text(encoding="utf-8")) if notes.is_file() else {}
        say = lambda text: html.escape(texts.get(text, text))
        number = lambda k: w[0].format(k) if "{}" in w[0] else f"{w[0]} {k}"
        out = [f'<!DOCTYPE html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{say(model.title)}</title><style>{STYLE}</style>',
               f'<section><h1>{say(model.title)}</h1><img src="{cover}" alt=""></section>',
               f"<section><h2>{w[2]}{colon}{len(rows)}</h2>{parts(Counter((n, c) for _, n, c in rows), named=True)}</section>"]
        for k, (front, back) in enumerate(shots, 1):
            new = Counter((n, c) for s, n, c in rows if s == k - 1)
            title = model.steps[k - 1]
            out.append(f"<section><h2>{number(k)}{(dot + say(title)) if title else ''}</h2><h3>{w[1]}</h3>{parts(new)}"
                       f'<div class="do"><img src="{front}" alt=""><figure><img src="{back}" alt=""><figcaption>{w[3]}</figcaption></figure></div></section>')
        out.append(f'<section><h2>{w[4]}</h2><img src="{cover}" alt=""></section></html>')
        path = folder / f"manual.{lang}.html"
        path.write_text("".join(out), encoding="utf-8")
        missing = [t for t in [model.title, *model.steps] if t and lang != "en" and t not in texts and t.isascii()]
        print(f"{path}: {steps} steps" + (f". {len(missing)} titles are not translated, see --help" if missing else ""))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model", help="folder with model.mpd, or a library module's name")
    ap.add_argument("--out", type=Path, help="folder for the results (default: next to the model)")
    ap.add_argument("--pictures", action="store_true")
    ap.add_argument("--angle", nargs=2, type=float, metavar=("AROUND", "ABOVE"))
    ap.add_argument("--at", type=float, default=0, metavar="T")
    ap.add_argument("--only", nargs="+", metavar="GROUP")
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--seconds", type=float, default=6, help="length of the video, one full movement (default 6)")
    ap.add_argument("--orbit", type=float, default=0, help="degrees the camera swings to each side in the video")
    ap.add_argument("--manual", nargs="+", choices=WORDS, metavar="LANGUAGE", help=f"languages: {', '.join(WORDS)}")
    a = ap.parse_args()
    if not (brick.LDRAW / "parts/3001.dat").is_file():
        sys.exit("The viewer needs the LDraw part library. Run ./setup.sh first")
    views = dict(VIEWS if a.pictures else {}, **({"angle": dict(az=a.angle[0], el=a.angle[1])} if a.angle else {}))
    if a.only and a.pictures:
        views = {f"{name}-part": view for name, view in views.items()}
    if views or a.video or a.manual:
        python = brick.TOOLS / "python/bin/python"
        try:
            import playwright  # noqa: F401
        except ImportError:
            if not (brick.TOOLS / "python/bin/playwright").exists() or Path(sys.prefix).resolve() == (brick.TOOLS / "python").resolve():
                sys.exit("Pictures, video and manuals need ./setup.sh --video")
            return subprocess.run([str(python), str(Path(__file__).resolve()), *sys.argv[1:]]).returncode
    source = brick.source_folder(a.model)
    home = source if source.is_dir() else source.parent
    folder = a.out or home
    folder.mkdir(parents=True, exist_ok=True)
    model = brick.load(source)
    file = folder / "viewer.html"
    file.write_text(page(model), encoding="utf-8")
    print(f"{file}: {file.stat().st_size / 1e6:.1f} MB")
    wrong = [g for g in a.only or [] if g not in model.groups]
    if wrong:
        sys.exit(f"No group named {', '.join(wrong)}. Groups: {', '.join(model.groups)}")
    if views or a.video or a.manual:
        with Camera() as camera:
            if views:
                pictures(camera, file, folder, views, a.only, a.at)
            if a.video:
                video(camera, file, folder, a.seconds, a.orbit, a.only)
            if a.manual:
                manual(camera, file, folder, home, model, a.manual)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        sys.exit(f"Error: {e}")
