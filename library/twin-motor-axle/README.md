# Two-motor rear axle

[Mechanism library](../README.md) · [简体中文](README.zh-CN.md)

![Two-motor rear axle](preview.webp)

A hub with two built-in motors drives each rear wheel on its own shaft. It can run one side faster in a turn, so it needs no differential.

| | |
|---|---|
| Movement | Each motor turn is one wheel turn. The two sides run separately |
| Parts | 28 parts, 13 part and colour combinations |
| Size as saved | 191 mm wide, 161 mm deep, 82 mm high |
| Checked | No clashes at 36 positions through the movement |
| Taken from | [Remote-controlled Cybertruck](../../examples/cybertruck-rc/README.md) |

## Fixing it to your model

These parts held it to the machine it came from. Exact positions are in `module.json`.

| Part | Name | How many | Joined by |
|---|---|---:|---|
| 3795 | Plate 2 x 6 | 2 | studs |

## Files

| File | What it is |
|---|---|
| [model.mpd](model.mpd) | Editable LDraw model, one submodel for each moving group |
| [motion.json](motion.json) | Position of every group at each step of the movement |
| [parts.csv](parts.csv) | Parts list with colours |
| [module.json](module.json) | The facts on this page, for your agent to read |
