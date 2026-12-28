# Motor-driven steering

[Mechanism library](../README.md) · [简体中文](README.zh-CN.md)

![Motor-driven steering](preview.webp)

One motor steers both front wheels through a bevel gear pair and a tie rod. The wheels still roll freely.

| | |
|---|---|
| Movement | The motor turns 15° and both wheels steer 9°, to the left or to the right |
| Parts | 88 parts, 25 part and colour combinations |
| Size as saved | 200 mm wide, 166 mm deep, 85 mm high |
| Checked | No clashes at 36 positions through the movement |
| Taken from | [Remote-controlled Cybertruck](../../examples/cybertruck-rc/README.md) |

## Fixing it to your model

These parts held it to the machine it came from. Exact positions are in `module.json`.

| Part | Name | How many | Joined by |
|---|---|---:|---|
| 32073 | Technic Axle 5 | 2 | axle |

## Files

| File | What it is |
|---|---|
| [model.mpd](model.mpd) | Editable LDraw model, one submodel for each moving group |
| [motion.json](motion.json) | Position of every group at each step of the movement |
| [parts.csv](parts.csv) | Parts list with colours |
| [module.json](module.json) | The facts on this page, for your agent to read |
