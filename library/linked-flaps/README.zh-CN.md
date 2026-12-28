# 联动翼面

[机构库](../README.zh-CN.md) · [English](README.md)

![联动翼面](preview.webp)

前翼和高处的尾翼通过两组曲柄连杆同步翻转。

| | |
|---|---|
| 动作 | 手轮转 31°，前后翼面同时翻转 31° |
| 零件 | 100 件，40 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 128 mm，深 312 mm，高 86 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3700 | Technic Brick 1 x 2 with Hole | 4 | 凸点 |
| 3021 | Plate 2 x 3 | 1 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
