---
name: brick-mechanick
description: Design, change, check and present brick machines that really move, from LEGO Technic-compatible parts. Use for hand-cranked or motorised mechanisms, vehicles, cranes, bridges, engines, grippers and remote-controlled models, for adding motion or motors to an existing brick model, for 3D-printed parts that fit bricks, for building instructions, pictures and video of a brick model, and for checking whether a design can be ordered.
license: AGPL-3.0-or-later (code), CC-BY-SA-4.0 (documentation, library and examples)
---

# Brick Mechanick

You design a machine from real parts, prove on this computer that it holds together and moves, and hand over files a person can build from.

A finished design is a folder `work/<name>/` with:

| File | Made by |
|---|---|
| `design.py`, the source you edit | you |
| `model.mpd`, `motion.json`, `parts.csv` | running `design.py` |
| `report.json`, what was checked and what was not | `scripts/check.py` |
| `viewer.html`, an offline page to turn and move the machine | `scripts/viewer.py` |
| manual, pictures and video, when wanted | `scripts/viewer.py` |

## Set up once

1. If you were only given the link, get the repository: `git clone --depth 1 https://github.com/oreasono/brick-mechanick`. Without git, download and unpack the ZIP from the same page.
2. Run `./setup.sh` in it. It puts everything into `.tools/` inside the repository, needs no administrator rights and fills about 1 GB. Tell the user it takes several minutes, and run it in the background if you can. Add `--video` for pictures, video and manuals, `--render` for ray-traced ones, and `--hub` for programs that run on a LEGO hub.
3. `./setup.sh --check` lists what is ready.

If downloads or installing are not possible, as in some web apps, keep going. `scripts/brick.py` and the basic check need only Python 3.10. `report.json` lists the checks that did not run, and you tell the user which ones. More in [docs/setup.md](docs/setup.md).

## Work in this order

1. **Agree on the machine.** What moves, what moves it (hand or motor), rough size, photo or real machine to follow. Choose sensible answers yourself and say what you chose. Ask only when a wrong guess would waste the work.
2. **Look at references** when it should resemble something real. Note the proportions and the features people recognise. See [docs/designing.md](docs/designing.md).
3. **Look in the library first.** [library/README.md](library/README.md) lists 31 checked mechanisms. `python3 scripts/brick.py show <module>` prints every part and position. Use one whole with `m.use()`, copy its joints, or take its idea. `python3 scripts/motor.py <module>` says how far it moves and which motors can drive it.
4. **Build the hardest moving part first, on its own.** Get it through `check.py --quick` before adding a frame around it, and the frame before any covers.
5. **Check, fix, repeat.** Run the full check without `--quick` after the last change, and once with `--stand` to see that the machine stays put on a floor. Look at the pictures too, at both ends of the movement: a check cannot tell you that it looks wrong.
6. **Motor and control**, only if wanted: choose with `scripts/motor.py`, then follow [docs/power-and-control.md](docs/power-and-control.md). [electronics/README.md](electronics/README.md) lists the motors and hubs.
7. **Hand over.** Viewer first, then what the user asked for: [docs/presenting.md](docs/presenting.md). Ordering is in [docs/ordering.md](docs/ordering.md), with a switch for whether colours have to match and what to do when some parts are not available.

## Commands

```bash
python3 scripts/brick.py show gripper                # a module's groups, parts and positions
python3 scripts/part.py 32316 3713                   # size, holes, studs and axles of parts
python3 scripts/part.py --find technic beam 7        # find a part by words in its name
python3 work/toll-gate/design.py                     # build the model
python3 scripts/check.py work/toll-gate --quick      # joints, gears and drive: seconds
python3 scripts/check.py work/toll-gate              # the same plus collisions through the whole movement
python3 scripts/check.py work/toll-gate --stand      # and five simulated seconds standing on a floor
python3 scripts/viewer.py work/toll-gate             # offline page
python3 scripts/viewer.py work/toll-gate --pictures --video --manual en
python3 scripts/render.py work/toll-gate             # ray-traced picture, needs ./setup.sh --render
python3 scripts/motor.py work/tipper                 # how far each driven part goes, and which motors can do it
python3 scripts/power.py work/tipper                 # battery, ports, cables and loads
python3 scripts/hub.py work/tipper/main.py --hub TechnicHub --remote
python3 scripts/cyberbrick.py work/crane/rc_config   # CyberBrick settings and programs, nothing is sent
python3 scripts/drive.py work/buggy/drive.json       # do the wheels follow the remote control?
python3 scripts/stl.py work/crane/prints/hook.stl    # is a 3D-printed part ready to print?
python3 scripts/order.py work/toll-gate              # compare with UniMake's factory catalogue, colours included
python3 scripts/order.py work/toll-gate --ignore-colour
```

Each script explains itself with `--help` or in its first lines. Before your first design read [docs/parts-and-joints.md](docs/parts-and-joints.md): it has the coordinates, the common parts and a complete example.

## Rules

- **Use real parts.** Only part numbers that `scripts/part.py` finds, in colours they are made in where you can tell. Never scale, stretch or mirror a part.
- **Bricks first.** Join, guide and gear with bricks wherever they can do it. Print only what they cannot, and say why.
- **Every moving group needs a cause.** Name the groups a hand or motor moves in `inputs`. Everything else must follow through gears, joints or contact, at the ratio the parts really give.
- **Do not hide a problem to pass a check.** `separates` and `accept` are for joints that open on purpose and overlaps that are right, each with the true reason.
- **Say what is known and how.** "No collisions at 36 positions" is a result. "Strong", "smooth" and "the motor will lift it" need a real build. Report failed and skipped checks as they are.
- **Show only what the design does.** Pictures and video come from the checked model. No added movement, light or sound that it does not have.
- **Separate projects from tools.** Use `work/` or pass an external project folder to the scripts. Leave `library/` and `examples/` alone unless the user wants to change this repository. Keep personal settings, delivery instructions, account details and private assets outside the checkout.
- **Keep credits.** `m.use()` records where a mechanism came from. Library and examples are CC BY-SA 4.0: designs built from them keep the credit and the licence.
- **The user orders and pays.** You prepare and compare, they confirm on UniMake. Keys stay in environment variables, never in files, commands or chat.
- **Do not install firmware, write to a hub or start a motor** unless the user asked for it and is there to watch.

## When you finish

Give the user the viewer and the files they asked for. Then say in a few lines: how to operate it, number of parts and size, what was checked with the result, what was not checked, and what to try first with real bricks.
