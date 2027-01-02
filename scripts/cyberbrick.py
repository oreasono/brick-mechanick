#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check a CyberBrick configuration and program on this computer. Nothing is sent and nothing moves.

    python3 scripts/cyberbrick.py work/crane/rc_config
    python3 scripts/cyberbrick.py work/crane/rc_config work/crane/control.py

rc_config is the JSON file that the CyberBrick app or PC tool writes: sticks and buttons under "sender", outputs
under "receiver_1" and "receiver_2". A .py file is a MicroPython program for the core board. It is compiled when
./setup.sh --hub has been run. Pairing, calibration and the first movement happen in the CyberBrick app.
Exit code: 0 nothing to fix, 1 something to fix.
"""
import ast
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brick  # noqa: E402

# What the firmware accepts, read from CyberBrick_Controller_Core at 9712a84
SERVOS, MOTORS, LEDS = [f"PWM{i}" for i in range(1, 5)], ["MOTOR1", "MOTOR2"], ["LED1", "LED2"]
KINDS = ("angle", "speed", "pushrod")
EVENTS = {"stick": ("eq_mid", "gt_mid", "lt_mid"), "button": ("long", "short", "down", "up")}
BLOCKED = {"exit", "quit", "open", "eval", "exec", "__import__", "subprocess"}
# function -> range of each argument that can be checked
CALLS = {
    "ServosController": {
        "set_angle": [(1, 4), (0, 180)], "set_angle_stepping": [(1, 4), (0, 180), (0, 100)], "set_angle_step": [(1, 4), (0, 100)],
        "set_speed": [(1, 4), (-100, 100)], "set_duty": [(1, 4), (25, 125)], "stop": [(1, 4)]},
    "MotorsController": {
        "set_speed": [(1, 2), (-2048, 2048)], "stop": [(1, 2)], "set_forward_rate": [(1, 2), (0, 100)],
        "set_reverse_rate": [(1, 2), (0, 100)], "set_offset": [(1, 2), (-100, 100)]}}


def check_config(data):
    """Problems, things to look at and facts of an rc_config."""
    fix, look, facts = [], [], []
    if not isinstance(data, dict) or not isinstance(data.get("sender"), dict):
        return ["there is no \"sender\" with the sticks and buttons"], look, facts
    channels = data["sender"].get("channels")
    if not isinstance(channels, list):
        return ["\"sender\" has no list \"channels\""], look, facts
    if len(channels) > 10:
        fix.append(f"{len(channels)} channels: the remote has 6 for sticks and 4 for buttons")
    receivers = {n: data[f"receiver_{n}"] for n in (1, 2) if isinstance(data.get(f"receiver_{n}"), dict)}
    if not receivers:
        fix.append("there is no \"receiver_1\" with the outputs")
    steered, used = {}, set()

    for i, item in enumerate(channels[:10]):
        kind, where = ("stick", f"stick channel {i + 1}") if i < 6 else ("button", f"button {i - 5}")
        if not item:
            continue
        controls = item.get("controls", []) if kind == "stick" else []
        if controls or kind == "stick" and item.get("event"):
            middle, dead = item.get("data", {}).get("mid_value", 0), item.get("data", {}).get("deadzone", 0)
            if not 1024 <= middle <= 3072:
                fix.append(f"{where}: its middle is {middle}, and a stick at rest gives about 2048. It would count as pushed")
            elif not 0 < dead < 1024:
                fix.append(f"{where}: dead zone {dead}. Use about 200, or a stick at rest keeps the output moving")
        for control in controls:
            n, out = control.get("receiver"), control.get("actuator", "")
            if n not in receivers:
                fix.append(f"{where}: drives receiver {n}, which is not in the file")
            elif out not in SERVOS + MOTORS:
                fix.append(f"{where}: {out or 'no output'} is not a motor or servo port")
            elif not receivers[n].get(out):
                fix.append(f"{where}: drives {out} on receiver {n}, which has no settings there")
            else:
                steered.setdefault((n, out), []).append(where)
        for event in item.get("event", []):
            n, out, values = event.get("receiver"), event.get("actuator", ""), event.get("set_value", [])
            if event.get("type") not in EVENTS[kind]:
                fix.append(f"{where}: event {event.get('type')} never happens. A {kind} has {', '.join(EVENTS[kind])}")
            if n not in receivers:
                fix.append(f"{where}: an event goes to receiver {n}, which is not in the file")
                continue
            used.add((n, out))
            box = receivers[n].get(out) or {}
            if out in MOTORS:
                bad = [v for v in values if not -100 <= v <= 100]
                if bad:
                    fix.append(f"{where}: sets {out} to {bad[0]}. Motor speeds go from -100 to 100 percent")
            elif out in SERVOS:
                angle = box.get("type") == "angle"
                low, high, add = (0, 180, box.get("bias", 0)) if angle else (-100, 100, 0)
                bad = [v for v in values if not low <= v + add <= high]
                if not box:
                    fix.append(f"{where}: sets {out} on receiver {n}, which has no settings there")
                elif bad:
                    fix.append(f"{where}: sets {out} to {bad[0] + add}{'°' if angle else ''}, outside {low} to {high}: the board ignores it")
            elif out in LEDS or out.startswith("CODE"):
                have = {row.get("effect") for row in box.get("data", []) if row}
                missing = [v for v in values if v not in have]
                if missing:
                    fix.append(f"{where}: starts effect {missing[0]} of {out}, which is not defined")
            else:
                fix.append(f"{where}: {out or 'no output'} is not an output")

    for n, box in receivers.items():
        gone = [name for name in SERVOS + MOTORS if name not in box]
        if gone:
            fix.append(f"receiver {n}: {', '.join(gone)} missing. Add each as {{}}: the board counts them in order, so the others move up")
        for name in SERVOS:
            s = box.get(name)
            if not s:
                continue
            where, low, high, add = f"receiver {n} {name}", s.get("min_value", 0), s.get("max_value", 0), s.get("bias", 0)
            hands = steered.get((n, name))
            if s.get("type") not in KINDS:
                fix.append(f"{where}: type {s.get('type')!r} is none of {', '.join(KINDS)}, so it never moves")
            elif s["type"] == "angle":
                start = s.get("initial_value", 0)
                if not 0 <= start <= 180:
                    fix.append(f"{where}: starts at {start}°, outside 0 to 180")
                if hands:
                    if low >= high:
                        fix.append(f"{where}: goes from {low}° to {high}°. The first has to be smaller")
                    elif low + add < 0 or high + add > 180:
                        fix.append(f"{where}: goes from {low + add}° to {high + add}°, and the board cuts it off at 0 and 180")
                    rest = (low + high) / 2 + add
                    if abs(rest - start) > 2:
                        look.append(f"{where}: starts at {start}° and jumps to {rest:g}° when the remote connects")
                    facts.append(f"{where}: {low + add}° to {high + add}°, {high - low}° of travel, rests at {rest:g}°, moved by {', '.join(hands)}")
                if not s.get("speed"):
                    fix.append(f"{where}: speed 0, so it does not move to its place")
            elif hands:
                if not (0 <= low <= 100 and 0 <= high <= 100):
                    fix.append(f"{where}: speeds {low} and {high}. Use 0 to 100 percent")
                facts.append(f"{where}: keeps turning, up to {low} percent one way and {high} the other, moved by {', '.join(hands)}")
            if hands and (n, name) in used:
                look.append(f"{where}: a stick moves it, so events for it are ignored")
            if not hands and (n, name) not in used:
                look.append(f"{where}: has settings, but no stick or button uses it")
        for name in MOTORS:
            s, hands = box.get(name), steered.get((n, name))
            if not s:
                continue
            where, low, high = f"receiver {n} {name}", s.get("min_value", 0), s.get("max_value", 0)
            if not (0 <= low <= 100 and 0 <= high <= 100):
                fix.append(f"{where}: speeds {low} and {high}. Use 0 to 100 percent")
            if hands and s.get("bias"):
                look.append(f"{where}: trim {s['bias']} keeps the motor turning with the stick at rest")
            if hands:
                facts.append(f"{where}: up to {low} percent back and {high} forward, moved by {', '.join(hands)}")
            if hands and (n, name) in used:
                look.append(f"{where}: a stick moves it, so events for it are ignored")
            if not hands and (n, name) not in used:
                look.append(f"{where}: has settings, but no stick or button uses it")
        for row in (box.get("CODE") or {}).get("data", []):
            bad, more = check_program(row.get("code", ""), snippet=True)
            fix += [f"receiver {n} code {row.get('effect')}, {text}" for text in bad]
            look += [f"receiver {n} code {row.get('effect')}, {text}" for text in more]
    return fix, look, facts


def check_program(text, snippet=False):
    """Problems and things to look at in a program. It is read, never run."""
    try:
        tree = ast.parse(text)
    except SyntaxError as e:
        return [f"line {e.lineno}: {e.msg}"], []
    fix, look, names, things = [], [], {}, {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            names.update({a.asname or a.name: f"{node.module}.{a.name}" for a in node.names})
        elif isinstance(node, ast.Import):
            names.update({a.asname or a.name: a.name for a in node.names})

    def full(node):
        if isinstance(node, ast.Name):
            return names.get(node.id, node.id)
        return f"{full(node.value)}.{node.attr}" if isinstance(node, ast.Attribute) else ""

    def board(node):
        """The controller class that this call makes, by either of its import paths."""
        return full(node.func).split(".")[-1] if isinstance(node, ast.Call) else ""

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and board(node.value) in CALLS:
            things.update({ast.unparse(t): board(node.value) for t in node.targets})
    moves = stops = remote = False
    for node in ast.walk(tree):
        if snippet and isinstance(node, (ast.Name, ast.Attribute)) and \
                (full(node) in BLOCKED or full(node) in ("sys.exit", "os.system", "os.remove", "os.rmdir")):
            fix.append(f"line {node.lineno}: the board refuses code with {full(node)}")
        if not isinstance(node, ast.Call):
            continue
        remote |= full(node.func) == "rc_module.rc_slave_data"
        if not isinstance(node.func, ast.Attribute):
            continue
        kind = things.get(ast.unparse(node.func.value)) or board(node.func.value)
        if kind not in CALLS:
            continue
        name = node.func.attr
        if name not in CALLS[kind]:
            look.append(f"line {node.lineno}: {kind}.{name} is not one of the functions checked here")
            continue
        moves |= name == "set_speed"
        stops |= name == "stop"
        ranges = CALLS[kind][name]
        if len(node.args) > len(ranges) or any(isinstance(a, ast.Starred) for a in node.args):
            fix.append(f"line {node.lineno}: {kind}.{name} takes {len(ranges)} values")
        for value, (low, high), what in zip(node.args, ranges, ("port", "value", "speed")):
            try:
                number = ast.literal_eval(value)
            except (ValueError, TypeError):
                continue
            stops |= name == "set_speed" and what == "value" and number == 0
            if not isinstance(number, (int, float)) or not low <= number <= high:
                fix.append(f"line {node.lineno}: {kind}.{name}: {what} {number!r} is outside {low} to {high}")
    if moves and not stops and not snippet:
        fix.append("the program starts a motor and never stops one")
    if remote and not any(isinstance(n, (ast.If, ast.IfExp, ast.While)) for n in ast.walk(tree)):
        fix.append("rc_slave_data() gives None when the remote is off. Test for it and stop the motors then")
    elif remote:
        look.append("rc_slave_data() gives None when the remote is off: make sure everything stops then")
    return fix, look


def compile_program(path):
    """What the MicroPython compiler says, or None when it is not installed."""
    tool = brick.TOOLS / "python/bin/mpy-cross-v6"
    if not tool.exists():
        return None
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder) / "out.mpy"
        run = subprocess.run([str(tool), "-o", str(out), str(Path(path).resolve())], capture_output=True, text=True)
        if run.returncode:
            return False, (run.stderr or run.stdout).strip().splitlines()[-1]
        return True, f"compiles to {out.stat().st_size} bytes"


def main(paths):
    wrong = 0
    for path in map(Path, paths):
        text = path.read_text(encoding="utf-8-sig")
        if path.suffix == ".py":
            (fix, look), facts = check_program(text), []
            done = compile_program(path)
            if done is None:
                look.append("not compiled: run ./setup.sh --hub for the compiler")
            elif done[0]:
                facts.append(done[1])
            elif not fix:
                fix.append(done[1])
        else:
            try:
                fix, look, facts = check_config(json.loads(text))
            except json.JSONDecodeError as e:
                fix, look, facts = [f"line {e.lineno}: {e.msg}"], [], []
        print(f"{path.name}: {'to fix' if fix else 'ok'}")
        for row in facts:
            print(f"  {row}")
        for row in fix:
            print(f"  To fix: {row}")
        for row in look:
            print(f"  Look at: {row}")
        wrong += len(fix)
    return 1 if wrong else 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
