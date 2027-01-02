# Setting up

`./setup.sh` downloads the checking tools and the LDraw part library into `.tools/`. Running it again only adds what is missing. Delete `.tools/` to remove everything.

| Command | Adds |
|---|---|
| `./setup.sh` | Part library, assembly, motion and collision checks, offline viewer |
| `./setup.sh --video` | Pictures, video and manuals. Uses Google Chrome if it is installed, otherwise downloads a browser |
| `./setup.sh --render` | [Mitsuba 3](https://www.mitsuba-renderer.org), for ray-traced pictures and video. Not on Macs with an Intel processor |
| `./setup.sh --hub` | Compiling and checking Pybricks programs, compiling CyberBrick programs |
| `./setup.sh --check` | Nothing. Lists what is ready |

It needs `git`, `curl` and `tar`. The tools take about 1.7 GB on disk with every option.

- **macOS and Linux:** run it as it is. On a bare Linux, such as a cloud machine, `--video` and `--render` also need a few system libraries. Setup prints the command.
- **Windows:** run it inside [WSL2](https://learn.microsoft.com/windows/wsl/install), and keep the repository in the Linux file system.
- **You already have LDraw:** set `LDRAW_DIR` to its folder (the one with `parts/` in it) before running setup. It is linked, not copied.
- **Tools somewhere else:** set `BRICK_TOOLS` to that folder, both for setup and for the scripts.

## Web apps and other places without installing

Try setup first. Some web apps allow downloads, some only from certain sites, and some have a time limit for each command. If one download fails, run setup again: finished parts are kept.

Without the tools you still have:

| Works with Python alone | Needs setup |
|---|---|
| `brick.py`: build and read models, parts list, reuse the library | `part.py`, `viewer.py`: need the part library |
| `check.py`: basic check (positions, duplicates, movement file) | `check.py`: assembly, motion, collisions, standing |
| `motor.py`, `cyberbrick.py`, `power.py`, `drive.py`, `stl.py`, `order.py` | `hub.py`: needs `--hub`. `render.py`: needs `--render` |

Then stay close to the library: take whole modules and joints whose positions are known to work, and use the table in [parts-and-joints.md](parts-and-joints.md). Tell the user which checks did not run, and give them the command to run on their own computer:

```bash
./setup.sh && python3 scripts/check.py work/toll-gate
```

## When something fails

| Message | What to do |
|---|---|
| `Install git first` | Install the named program with the system's package manager, or ask the user to |
| A download stops | Run `./setup.sh` again |
| `The checking tools stopped with the error above` | Read the error. Most often the MPD was edited by hand and is damaged: run `design.py` again |
| `The browser ... did not start` | A bare Linux lacks a few system libraries. Setup prints the command that adds them. It needs administrator rights, so ask the user unless the computer is yours to change |
| Pictures are blank or very slow | The computer has no graphics hardware. Pictures still work, video takes longer: use `--seconds 3` |
