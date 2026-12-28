# 公转齿轮组

[机构库](../README.zh-CN.md) · [English](README.md)

![公转齿轮组](preview.webp)

转臂带着三枚齿轮绕固定的 40 齿轮公转，推一下就同时得到慢速公转和快速自转。

| | |
|---|---|
| 动作 | 转臂绕行 1 圈，末端齿轮相对转臂转 5 圈 |
| 零件 | 56 件，33 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 127 mm，深 102 mm，高 132 mm |
| 检查 | 动作中检查 106 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 3941 | Brick 2 x 2 Round without Reinforcement | 4 | 轴、凸点 |
| 3029 | Plate 4 x 12 | 3 | 凸点 |
| 3737 | Technic Axle 10 | 1 | 轴 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
