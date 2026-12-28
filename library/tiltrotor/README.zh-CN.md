# 倾转旋翼

[机构库](../README.zh-CN.md) · [English](README.md)

![倾转旋翼](preview.webp)

两只旋翼装在同一根长轴上，从朝前一起翻到朝上。每只旋翼各有自己的转轴。

| | |
|---|---|
| 动作 | 一侧翻转 90°，另一侧跟随。旋翼自由转动 |
| 零件 | 126 件，24 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 332 mm，深 91 mm，高 95 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3701 | Technic Brick 1 x 4 with Holes | 12 | 凸点 |
| 3028 | Plate 6 x 12 | 3 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
