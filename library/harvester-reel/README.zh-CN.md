# 拨禾轮

[机构库](../README.zh-CN.md) · [English](README.md)

![拨禾轮](preview.webp)

六根长拨杆绕一根轴转动，扫过整个割台。

| | |
|---|---|
| 动作 | 转动主轴，六根拨杆一起转 |
| 零件 | 74 件，14 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 256 mm，深 72 mm，高 62 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |

## 装到你的模型上

在来源设计里，模块靠这些零件固定。准确坐标见 `module.json`。

| 零件号 | 名称 | 数量 | 连接方式 |
|---|---|---:|---|
| 92438 | Plate 8 x 16 | 2 | 凸点 |
| 4282 | Plate 2 x 16 | 2 | 凸点 |
| 3009 | Brick 1 x 6 | 2 | 凸点 |
| 78329 | Plate 1 x 5 | 2 | 凸点 |
| 3701 | Technic Brick 1 x 4 with Holes | 2 | 凸点 |
| 2456 | Brick 2 x 6 | 1 | 凸点 |

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
