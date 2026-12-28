# 取样臂

[机构库](../README.zh-CN.md) · [English](README.md)

![取样臂](preview.webp)

带肩、肘、腕三处关节的机械臂，末端是双指夹爪。

| | |
|---|---|
| 动作 | 关节用手摆位，夹爪保持水平，升降 39 mm |
| 零件 | 31 件，20 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 66 mm，深 201 mm，高 46 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3895 | Technic Brick 1 x 12 with Holes | 1 | 销、凸点 |
| 32525 | Technic Beam 11 | 1 | 销 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
