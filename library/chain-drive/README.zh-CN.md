# 链条传动

[机构库](../README.zh-CN.md) · [English](README.md)

![链条传动](preview.webp)

24 齿轮通过 30 节链条带动 16 齿轮，正转反转都可以。

| | |
|---|---|
| 动作 | 曲柄转 1 圈，后齿轮转 1.5 圈 |
| 零件 | 50 件，12 种零件与颜色组合 |
| 保存姿态的尺寸 | 宽 88 mm，深 80 mm，高 52 mm |
| 检查 | 动作中检查 36 个位置，没有发现碰撞 |
| 来源设计 | [死飞公路车](../../examples/fixie/README.md) |

## 装到你的模型上

两根长梁托住前后两根轴，把长梁固定到车架上即可。后轴和曲柄轴分别穿过梁两端的孔。

## 文件

| 文件 | 内容 |
|---|---|
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，每个活动组是一个子模型 |
| [motion.json](motion.json) | 动作每一步中各组的位置 |
| [parts.csv](parts.csv) | 带颜色的零件表 |
| [module.json](module.json) | 本页信息的数据版，供 Agent 读取 |
