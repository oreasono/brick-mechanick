# 折叠甲板

[机构库](../README.zh-CN.md) · [English](README.md)

![折叠甲板](preview.webp)

左右两块甲板放平后，中间的平台沿带槽砖抽出。

| | |
|---|---|
| 动作 | 甲板各放下 90°，平台抽出 64 mm |
| 零件 | 152 件，34 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 130 mm，深 280 mm，高 68 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 4282 | Plate 2 x 16 | 4 | 凸点 |
| 3700 | Technic Brick 1 x 2 with Hole | 4 | 凸点 |
| 3033 | Plate 6 x 10 | 2 | 凸点 |
| 92438 | Plate 8 x 16 | 2 | 凸点 |
| 41539 | Plate 8 x 8 | 2 | 凸点 |
| 3008 | Brick 1 x 8 | 1 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
