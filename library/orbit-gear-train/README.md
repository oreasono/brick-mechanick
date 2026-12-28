# Orbiting gear train

[Mechanism library](../README.md) · [简体中文](README.zh-CN.md)

![Orbiting gear train](preview.webp)

An arm carries three gears around a fixed 40-tooth gear, so one slow push gives a slow orbit and a fast spin at the same time.

| | |
|---|---|
| Movement | Swing the arm once around: the end gear turns five times relative to the arm |
| Parts | 56 parts, 33 part and colour combinations |
| Size as saved | 127 mm wide, 102 mm deep, 132 mm high |
| Checked | No clashes at 106 positions through the movement |

## Fixing it to your model

These parts held it to the machine it came from. Exact positions are in `module.json`.

| Part | Name | How many | Joined by |
|---|---|---:|---|
| 3941 | Brick 2 x 2 Round without Reinforcement | 4 | axle, studs |
| 3029 | Plate 4 x 12 | 3 | studs |
| 3737 | Technic Axle 10 | 1 | axle |

## Files

| File | What it is |
|---|---|
| [model.mpd](model.mpd) | Editable LDraw model, one submodel for each moving group |
| [motion.json](motion.json) | Position of every group at each step of the movement |
| [parts.csv](parts.csv) | Parts list with colours |
| [module.json](module.json) | The facts on this page, for your agent to read |
