# 电机转向桥

[机构库](../README.zh-CN.md) · [English](README.md)

![电机转向桥](preview.webp)

一台电机通过一对锥齿轮和一根横拉杆带动两个前轮转向，前轮仍可自由滚动。

| | |
|---|---|
| 动作 | 电机转 15°，两轮同时转向 9°，左右都可以 |
| 零件 | 88 件，25 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 200 mm，深 166 mm，高 85 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |
| 来源设计 | [遥控电动 Cybertruck](../../examples/cybertruck-rc/README.zh-CN.md) |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 32073 | Technic Axle 5 | 2 | 轴 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
