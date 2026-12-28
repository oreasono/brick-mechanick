# 遥控电动 Cybertruck

[设计案例库](../README.zh-CN.md) · [English](README.md)

![行驶、转向、倒车和开门](preview.webp)

一辆可以用手柄遥控的 Cybertruck。两台电机各带一个后轮，第三台电机负责前轮转向。四扇车门和尾门可以手动打开，车内有五个座位。

全车 1,787 件，长 526 mm，宽 208 mm，高 164 mm。

动图按 [control/Floor_trial.py](control/Floor_trial.py) 这份行驶程序的模拟运行结果渲染。

## 走到哪一步

| 步骤 | 结果 |
|---|---|
| 检查 | 转向、车轮、车门和尾门共检查 2,450 个位置，没有碰撞。保存姿态在模拟中能站稳 |
| 电路与程序 | 走线和三份程序已完成，行驶逻辑通过 54 组模拟测试。还没有在真实电机上运行 |
| 下单 | 还没有 |
| 拼装 | 还没有 |

## 怎么动起来

| | |
|---|---|
| ![前桥](images/steering.jpg) | **转向。** 电机转 15°，经 12 齿和 20 齿两枚齿轮和一根横拉杆，让两个前轮同时转 9°。[使用这个机构](../../library/motor-steering/README.zh-CN.md) |
| ![后桥](images/rear-drive.jpg) | **驱动。** 主机里有两台电机，各带一个后轮。转弯时，程序让外侧车轮转得稍快一些。[使用这个机构](../../library/twin-motor-axle/README.zh-CN.md) |
| ![座舱](images/cabin.jpg) | **座舱。** 转向电机藏在中控台里。前门可开 58°，后门可开 52° |
| ![尾门](images/tailgate.jpg) | **货斗。** 尾门可以放平 90°。主机按钮从货斗里按，电池盒从车底抽出 |

## 电子件

| 部件 | 乐高编号 | 位置 |
|---|---|---|
| Move Hub 主机，内置两台电机 | 88006 | 两个后轮之间，装 6 节 AAA 电池 |
| 中型线性电机 | 88008 | 中控台内，插 C 口 |
| 遥控手柄 | 88010 | 拿在手里，装 4 节 AAA 电池 |

乐高已经停售 Move Hub，下单积木前先确认能买到主机。

![走线俯视图，车头在左](images/wiring.jpg)

电机的扁线从右侧地板下走。先插好线再封地板，余量只有约 7.5 mm。

## 第一次运行

程序基于 [Pybricks](https://pybricks.com/) 4.1.1。先搭 255 件的底盘，测试通过后再装车身。

模型保存时，前轮向右偏 9°。**每次运行程序前，先断电，用手把前轮调直。** 可以把[对正图](wheel-alignment.zh-CN.pdf)第 1 页用 A4 纸按 100% 比例打印出来对照。

三份程序按顺序使用：

| 程序 | 用途 | 每次按键最长 |
|---|---|---:|
| [Port_test.py](control/Port_test.py) | 车轮离地，逐个测试电机 | 0.4 秒 |
| [Cybertruck_RC.py](control/Cybertruck_RC.py) | 车轮离地，行驶和转向一起测试 | 1.6 秒 |
| [Floor_trial.py](control/Floor_trial.py) | 第一次在平地上行驶，最快约 0.15 m/s | 3.2 秒 |

1. 启动程序，红灯亮时按手柄中间的绿键。
2. 黄灯亮时松开所有按键，再同时按下两个红键，然后松开。
3. 绿灯亮起，就可以开了。

| 按键 | 动作 |
|---|---|
| 左侧 ＋ / － | 前进 / 后退 |
| 右侧 ＋ / － | 右转 / 左转 |
| 任意红键或绿键 | 停车并结束程序 |

## 文件

| 文件 | 内容 |
|---|---|
| [viewer.html](viewer.html) | 转方向、开车门、逐步看搭建。下载后用浏览器打开 |
| [model.mpd](model.mpd) | 可编辑的 LDraw 模型，31 组、75 步 |
| [chassis.mpd](chassis.mpd) | 单独的 255 件底盘 |
| [parts.csv](parts.csv) | 零件表，92 个料号，共 1,787 件 |
| [chassis-parts.csv](chassis-parts.csv) | 底盘用料，已经包含在整车零件表里 |
| [steps.csv](steps.csv) | 每一步的用料 |
| [control/](control/) | 三份程序 |
| [wheel-alignment.zh-CN.pdf](wheel-alignment.zh-CN.pdf) | 前轮对正图 |
| [checks/](checks/) | 动作、行驶程序和站立的检查结果。检查之后，模型文件只补了作者和许可两行说明 |

## 拼装时留意

- 前轮与车架最近处约 1.2 mm，先检查这里。
- 摆在架子上时，轮胎可能会轻微滚动。模拟的 14 个车轮位置中，有 3 个移动超过 2 mm，展示时在车轮下垫一块挡块。

## 署名与许可

零件外形来自 [LDraw 零件库](https://library.ldraw.org/)，作者和许可见 [CREDITS.txt](CREDITS.txt)。模型、图片和页面由 [oreasono](https://github.com/oreasono) 制作，采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。`control/` 里的程序和项目其他代码一样，采用 AGPL-3.0。

Tesla 和 Cybertruck 是 Tesla, Inc. 的商标，本模型为爱好者作品。
