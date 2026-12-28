# Sampling arm

[Mechanism library](../README.md) · [简体中文](README.zh-CN.md)

![Sampling arm](preview.webp)

A shoulder, an elbow and a wrist reach forward, with the two-finger gripper at the end.

| | |
|---|---|
| Movement | Pose the joints by hand. The gripper stays level and moves 39 mm up and down |
| Parts | 31 parts, 20 part and colour combinations |
| Size as saved | 66 mm wide, 201 mm deep, 46 mm high |
| Checked | No clashes at 36 positions through the movement |

## Fixing it to your model

These parts held it to the machine it came from. Exact positions are in `module.json`.

| Part | Name | How many | Joined by |
|---|---|---:|---|
| 3895 | Technic Brick 1 x 12 with Holes | 1 | pins, studs |
| 32525 | Technic Beam 11 | 1 | pins |

## Files

| File | What it is |
|---|---|
| [model.mpd](model.mpd) | Editable LDraw model, one submodel for each moving group |
| [motion.json](motion.json) | Position of every group at each step of the movement |
| [parts.csv](parts.csv) | Parts list with colours |
| [module.json](module.json) | The facts on this page, for your agent to read |
