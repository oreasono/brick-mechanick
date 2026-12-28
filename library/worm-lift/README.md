# Motor-driven worm lift

[Mechanism library](../README.md) · [简体中文](README.zh-CN.md)

![Motor-driven worm lift](preview.webp)

A motor turns a worm through a pair of gears, and the worm tips a dump-truck bed slowly and with a lot of force.

| | |
|---|---|
| Movement | The motor turns 7.2 times and the bed tips 36°, a 72 to 1 reduction |
| Parts | 115 parts, 48 part and colour combinations |
| Size as saved | 144 mm wide, 256 mm deep, 80 mm high |
| Checked | No clashes at 281 positions through the movement |

## Fixing it to your model

These parts held it to the machine it came from. Exact positions are in `module.json`.

| Part | Name | How many | Joined by |
|---|---|---:|---|
| 3702 | Technic Brick 1 x 8 with Holes | 2 | pins |
| 4282 | Plate 2 x 16 | 2 | studs |
| 3034 | Plate 2 x 8 | 2 | studs |
| 26910 | Electric Power Functions 2.0 Boost Move Hub | 1 | axle |
| 3033 | Plate 6 x 10 | 1 | studs |
| 92438 | Plate 8 x 16 | 1 | studs |

## Files

| File | What it is |
|---|---|
| [model.mpd](model.mpd) | Editable LDraw model, one submodel for each moving group |
| [motion.json](motion.json) | Position of every group at each step of the movement |
| [parts.csv](parts.csv) | Parts list with colours |
| [module.json](module.json) | The facts on this page, for your agent to read |
