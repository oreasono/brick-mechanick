# 电机蜗杆举升

[机构库](../README.zh-CN.md) · [English](README.md)

![电机蜗杆举升](preview.webp)

电机经一对齿轮带动蜗杆，蜗杆再推动翻斗，慢而有力。

| | |
|---|---|
| 动作 | 电机转 7.2 圈，翻斗抬起 36°，减速比 72 比 1 |
| 零件 | 115 件，48 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 144 mm，深 256 mm，高 80 mm |
| 检查 | 动作中检查 281 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3702 | Technic Brick 1 x 8 with Holes | 2 | 销 |
| 4282 | Plate 2 x 16 | 2 | 凸点 |
| 3034 | Plate 2 x 8 | 2 | 凸点 |
| 26910 | Electric Power Functions 2.0 Boost Move Hub | 1 | 轴 |
| 3033 | Plate 6 x 10 | 1 | 凸点 |
| 92438 | Plate 8 x 16 | 1 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
