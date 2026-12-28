# 盾构刀盘

[机构库](../README.zh-CN.md) · [English](README.md)

![盾构刀盘](preview.webp)

六辐大刀盘绕自身轴转动，推进框同时沿四根导杆前移。后方另有一只可转的拼装臂。

| | |
|---|---|
| 动作 | 刀盘自由转动，向前推进 32 mm，后方拼装臂转 110° |
| 零件 | 197 件，44 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 170 mm，深 256 mm，高 188 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 4282 | Plate 2 x 16 | 3 | 凸点 |
| 41239 | Technic Beam 13 | 3 | 销 |
| 32524 | Technic Beam 7 | 3 | 销 |
| 3027 | Plate 6 x 16 | 2 | 凸点 |
| 3006 | Brick 2 x 10 | 2 | 凸点 |
| 3702 | Technic Brick 1 x 8 with Holes | 2 | 销 |
| 24121 | Technic Gear Ring Quarter 11 x 11 with 35 Teeth | 2 | 轴 |
| 32062 | Technic Axle 2 Notched | 1 | 轴 |
| 6558 | Technic Pin Long with Friction and Slot | 1 | 销 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
