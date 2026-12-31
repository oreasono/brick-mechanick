#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check and compile a Pybricks program for a LEGO hub. The program is never run and no hub is contacted.

    python3 scripts/hub.py work/tipper/main.py --hub MoveHub
    python3 scripts/hub.py work/tipper/main.py --hub TechnicHub --remote     must also read a remote control

Covers one file against Pybricks 4.1.1: does it compile, do the functions and their arguments exist, does this hub have
the ports, and on a Move Hub also the things its small firmware leaves out (decimals, motor.control, most of the IMU).
Needs ./setup.sh --hub. Exit code: 0 nothing to fix, 1 something to fix.
"""
import argparse
import ast
import asyncio
from hashlib import sha256
from importlib.metadata import version, PackageNotFoundError
import inspect
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

# pybricks-micropython v4.1.1, bricks/*/mpconfigport.h and lib/pbio/platform/*/pbioconfig.h.
PINS = {"pybricks": "4.1.1", "pybricksdev": "2.3.2", "mpy-cross-v6": "1.1.2"}
PORTS = dict(MoveHub="ABCD", CityHub="AB", TechnicHub="ABCD",
             EssentialHub="AB", PrimeHub="ABCDEF", InventorHub="ABCDEF")
MOVE_EXCLUDED = {"control", "model", "log"}
MOVE_IMU = {"up", "acceleration", "tilt"}


def analyze(text, hub, remote=False, modules=None):
    """Find known target mismatches, including simple import aliases. No eval or imports of user files."""
    if hub not in PORTS:
        raise ValueError(f"unknown hub {hub}")
    tree = ast.parse(text)
    aliases, hubs, ports, problems, review = {}, set(), set(), [], []
    receiver = pressed = False
    move = hub == "MoveHub"
    objects, signatures = {}, set()

    def flag(node, msg):
        problems.append(f"line {node.lineno}: {msg}")

    def name(node):
        if isinstance(node, ast.Name):
            return aliases.get(node.id, node.id)
        if isinstance(node, ast.Attribute):
            return name(node.value) + "." + node.attr
        return ""

    def interface(qualified):
        base, _, attr = qualified.rpartition(".")
        if not modules or base not in modules or attr.startswith("_"):
            return None
        return getattr(modules[base], attr, None)

    for node in ast.walk(tree):
        if not isinstance(node, (ast.ImportFrom, ast.Import)):
            continue
        for spec in node.names:
            if isinstance(node, ast.ImportFrom):
                full = (node.module or "") + "." + spec.name
                local = spec.asname or spec.name
                if spec.name == "*" or node.level:
                    flag(node, "name every import, without * or a leading dot")
            else:
                full = spec.name
                local = spec.asname or full.split(".")[0]
            aliases[local] = full if spec.asname or isinstance(node, ast.ImportFrom) else local
            if (modules and isinstance(node, ast.ImportFrom) and node.module in modules and
                    not spec.name.startswith("_") and interface(full) is None):
                flag(node, "Pybricks has no " + full)
            if move and (full.split(".")[0] in ("math", "cmath") or
                         full.startswith(("pybricks.iodevices", "pybricks.tools.hub_menu"))):
                flag(node, f"the Move Hub has no {full}")
            if not full.startswith("pybricks") and full.split(".")[0] not in ("math", "cmath", "micropython"):
                review.append(f"line {node.lineno}: {full} is another file and was not checked")

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            kind = name(node.value.func)
            if kind.startswith("pybricks."):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        objects[target.id] = kind

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = name(node.func)
            if fn.startswith("pybricks.hubs."):
                hubs.add(fn.split(".")[-1])
            if fn == "pybricks.pupdevices.Remote":
                receiver = True
            if fn.endswith(".buttons.pressed") and not objects.get(fn.split(".")[0],"").startswith("pybricks.hubs."):
                pressed = True
            # Only inspect known library definitions. Never import or call the submitted module.
            func = interface(fn)
            extra = 0
            if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                owner = objects.get(node.func.value.id,"")
                cls = interface(owner)
                if inspect.isclass(cls) and not node.func.attr.startswith("_"):
                    func = getattr(cls, node.func.attr, None)
                    extra = 1
                    if func is None:
                        flag(node, "Pybricks has no " + owner + "." + node.func.attr)
            if callable(func):
                if any(isinstance(x,ast.Starred) for x in node.args) or any(x.arg is None for x in node.keywords):
                    review.append(f"line {node.lineno}: arguments passed with * were not checked")
                else:
                    try:
                        inspect.signature(func).bind(*([None]*(len(node.args)+extra)),
                                                     **{k.arg:None for k in node.keywords})
                        signatures.add(fn)
                    except (TypeError, ValueError) as error:
                        flag(node, f"{fn}: {error}")
            if move and fn in ("float", "complex"):
                flag(node, "the Move Hub has no decimals. Use whole numbers and //")
            if move and fn in ("getattr", "hasattr") and len(node.args) > 1:
                attr = node.args[1]
                if isinstance(attr, ast.Constant) and attr.value in MOVE_EXCLUDED:
                    flag(node, "Move Hub motors have no ." + attr.value)
        if isinstance(node, ast.Attribute):
            if name(node.value) == "pybricks.parameters.Port":
                ports.add(node.attr)
                if len(node.attr) != 1 or node.attr not in PORTS[hub]:
                    flag(node, f"the {hub} has no port {node.attr}")
            if move and node.attr in MOVE_EXCLUDED:
                flag(node, f"Move Hub motors have no .{node.attr}")
            if move and name(node.value).endswith(".imu") and node.attr not in MOVE_IMU:
                flag(node, f"the Move Hub's imu has no .{node.attr}")
        if move and ((isinstance(node, ast.Constant) and type(node.value) in (float, complex)) or
                     (isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div))):
            flag(node, "the Move Hub has no decimals. Use whole numbers and //")
    if hubs != {hub}:
        problems.append(f"the program creates {', '.join(sorted(hubs)) or 'no hub'}, not {hub}")
    if remote and not (receiver and pressed):
        problems.append("no Remote() together with buttons.pressed()")
    return dict(target=hub, firmware="4.1.1", ports=sorted(ports), remote_constructor=receiver,
                button_read=pressed, checked_signatures=sorted(signatures), problems=problems, review=review)


def compiled_info(data, blob):
    """Identify the exact source and the ABI 6 output, including a packaged __main__."""
    payload = blob
    if blob[4:13] == b"__main__\0" and int.from_bytes(blob[:4], "little") == len(blob) - 13:
        payload = blob[13:]
    if len(payload) < 4 or not payload.startswith(b"M\x06"):
        raise ValueError("Expected MicroPython ABI 6 bytecode")
    return dict(bytes=len(blob), abi=6, program_sha256=sha256(data).hexdigest(),
                compiled_sha256=sha256(blob).hexdigest())


def check(source, hub, remote=False):
    """Analyse and compile one snapshot. Callers can keep the digests with a local build."""
    from pybricksdev.compile import compile_multi_file
    from pybricks import hubs, parameters, pupdevices, robotics, tools
    data = source.read_bytes()
    result = analyze(data.decode("utf-8-sig"), hub, remote, {m.__name__: m for m in (hubs, parameters, pupdevices, robotics, tools)})
    # Compile a copy on its own, so nothing next to the file is picked up
    with tempfile.TemporaryDirectory() as folder:
        entry = Path(folder) / source.name
        entry.write_bytes(data)
        blob = asyncio.run(compile_multi_file(str(entry), 6))
    return dict(result, **compiled_info(data, blob))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("program", type=Path)
    p.add_argument("--hub", choices=PORTS, required=True)
    p.add_argument("--remote", action="store_true", help="the program must create a Remote and read its buttons")
    a = p.parse_args()
    try:
        have = {name: version(name) for name in PINS}
    except PackageNotFoundError:
        python = brick.TOOLS / "python/bin/python"
        if not (brick.TOOLS / "python/bin/mpy-cross-v6").exists() or Path(sys.prefix).resolve() == (brick.TOOLS / "python").resolve():
            sys.exit("The hub tools are not installed. Run ./setup.sh --hub")
        path = f"{python.parent}{os.pathsep}{os.environ.get('PATH', '')}"
        return subprocess.run([str(python), str(Path(__file__).resolve()), *sys.argv[1:]], env=dict(os.environ, PATH=path)).returncode
    if have != PINS:
        sys.exit(f"Expected {PINS}, found {have}. Run ./setup.sh --hub")
    try:
        r = check(a.program, a.hub, a.remote)
    except SyntaxError as e:
        print(f"To fix\n  line {e.lineno}: {e.msg}")
        return 1
    print(f"{a.program.name}: {r['bytes']} bytes compiled for the {a.hub}, ports {', '.join(r['ports']) or 'none'}")
    print("To fix" if r["problems"] else "ok: compiles, and uses only what this hub has")
    for row in r["problems"]:
        print("  " + row)
    for row in r["review"]:
        print("  Look at " + row)
    return 1 if r["problems"] else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        sys.exit(f"Error: {e}")
