# 双电机后桥

[机构库](../README.zh-CN.md) · [English](README.md)

![双电机后桥](preview.webp)

主机内置两台电机，各用一根半轴直接驱动一个后轮。转弯时可以让一侧转得更快，不需要差速器。

| | |
|---|---|
| 动作 | 电机转 1 圈，车轮转 1 圈，左右各自独立 |
| 零件 | 28 件，13 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 191 mm，深 161 mm，高 82 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |
| 来源设计 | [遥控电动 Cybertruck](../../examples/cybertruck-rc/README.zh-CN.md) |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3795 | Plate 2 x 6 | 2 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
