# 水平对置六缸发动机

[机构库](../README.zh-CN.md) · [English](README.md)

![水平对置六缸发动机](preview.webp)

三组曲柄互错 120°，带动六个活塞成对往复。下方一根通轴让三组曲柄保持同步。

| | |
|---|---|
| 动作 | 下方通轴转 1 圈，曲轴反向转 1 圈，每个活塞往复一次，行程 8 mm |
| 零件 | 164 件，28 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 56 mm，深 268 mm，高 65 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 6558 | Technic Pin Long with Friction and Slot | 18 | 销 |
| 32524 | Technic Beam 7 | 12 | 销 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
