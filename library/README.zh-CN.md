# 机构库

[Brick Mechanick](../README.zh-CN.md) · [设计案例库](../examples/README.zh-CN.md) · [English](README.md)

31 个机构，你的 Agent 可以直接装进设计，也可以拆开修改。每个机构都取自一款完整的设计，带可编辑模型、动作数据、固定点和零件表。

目前都是数字模型，每个都沿完整动作检查过碰撞。

可以这样说：

- 把水平对置六缸装进这辆车，连到后轮。
- 用四柱举升机，宽度加一倍。
- 用电机转向桥和双电机后桥，做一辆小遥控车。
- 把取样臂和履带组合起来。

## 发动机与传动

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="flat-six-engine/README.zh-CN.md"><img src="flat-six-engine/preview.webp" width="220" alt="水平对置六缸发动机"></a><br>[水平对置六缸发动机](flat-six-engine/README.zh-CN.md) | 三组曲柄互错 120°，带动六个活塞成对往复。下方一根通轴让三组曲柄保持同步。 | 下方通轴转 1 圈，曲轴反向转 1 圈，每个活塞往复一次，行程 8 mm | 164 |
| <a href="chain-drive/README.zh-CN.md"><img src="chain-drive/preview.webp" width="220" alt="链条传动"></a><br>[链条传动](chain-drive/README.zh-CN.md) | 24 齿轮通过 30 节链条带动 16 齿轮，正转反转都可以。 | 曲柄转 1 圈，后齿轮转 1.5 圈 | 50 |
| <a href="orbit-gear-train/README.zh-CN.md"><img src="orbit-gear-train/preview.webp" width="220" alt="公转齿轮组"></a><br>[公转齿轮组](orbit-gear-train/README.zh-CN.md) | 转臂带着三枚齿轮绕固定的 40 齿轮公转，推一下就同时得到慢速公转和快速自转。 | 转臂绕行 1 圈，末端齿轮相对转臂转 5 圈 | 56 |
| <a href="gear-grid/README.zh-CN.md"><img src="gear-grid/preview.webp" width="220" alt="九轮齿轮阵"></a><br>[九轮齿轮阵](gear-grid/README.zh-CN.md) | 九枚 40 齿轮排成三行三列。转动一枚，九枚同时转，相邻的方向相反。 | 转动任意一枚，九枚同速转动 | 324 |
| <a href="drill-head/README.zh-CN.md"><img src="drill-head/preview.webp" width="220" alt="升降钻头"></a><br>[升降钻头](drill-head/README.zh-CN.md) | 钻头装在滑座上，沿两根导柱下降。旋转和下压分开控制。 | 手柄转 3 圈，钻头转 5 圈。滑座行程 43 mm | 95 |

## 升降与臂架

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="rack-climber/README.zh-CN.md"><img src="rack-climber/preview.webp" width="220" alt="齿条爬升台"></a><br>[齿条爬升台](rack-climber/README.zh-CN.md) | 平台沿塔边的竖直齿条上下爬升。 | 手轮转 1 圈，平台上升 25.6 mm，全程 96 mm | 108 |
| <a href="four-post-lift/README.zh-CN.md"><img src="four-post-lift/preview.webp" width="220" alt="四柱举升机"></a><br>[四柱举升机](four-post-lift/README.zh-CN.md) | 四枚小齿轮沿四根立柱里的齿条爬升，抬起两条长轨。 | 四个手轮一起转，每圈上升 25.6 mm，全程 45 mm | 301 |
| <a href="level-lift-boom/README.zh-CN.md"><img src="level-lift-boom/preview.webp" width="220" alt="平行举升臂"></a><br>[平行举升臂](level-lift-boom/README.zh-CN.md) | 上下两组等长臂抬起横梁，全程保持水平。 | 臂摆动 21°，横梁上升 63 mm | 69 |
| <a href="pantograph/README.zh-CN.md"><img src="pantograph/preview.webp" width="220" alt="折叠受电弓"></a><br>[折叠受电弓](pantograph/README.zh-CN.md) | 四组臂可以压平，也可以撑成菱形，顶板始终水平。 | 顶板拉高 60 mm，每根臂摆动 46° | 23 |
| <a href="tilt-up-cradle/README.zh-CN.md"><img src="tilt-up-cradle/preview.webp" width="220" alt="起竖托架"></a><br>[起竖托架](tilt-up-cradle/README.zh-CN.md) | 长托架从平放转到竖直，再由四只小臂合拢抱住物体。 | 手轮转 1.25 圈，托架立起 90°。四只小臂各手动合拢 94° | 112 |
| <a href="luffing-crane/README.zh-CN.md"><img src="luffing-crane/preview.webp" width="220" alt="俯仰吊臂"></a><br>[俯仰吊臂](luffing-crane/README.zh-CN.md) | 吊臂可以回转和俯仰，吊具在任何角度都竖直下垂。 | 手轮转 3°，吊臂抬 1°。吊臂可抬起 34°，回转 46° | 79 |
| <a href="bascule-bridge/README.zh-CN.md"><img src="bascule-bridge/preview.webp" width="220" alt="开合桥"></a><br>[开合桥](bascule-bridge/README.zh-CN.md) | 开合桥的一侧桥叶。锁销滑入时锁住桥面，3 比 1 的齿轮把桥抬起。 | 先把锁销拉出 22 mm，再把手轮转 216°，桥面打开 72° | 49 |
| <a href="worm-lift/README.zh-CN.md"><img src="worm-lift/preview.webp" width="220" alt="电机蜗杆举升"></a><br>[电机蜗杆举升](worm-lift/README.zh-CN.md) | 电机经一对齿轮带动蜗杆，蜗杆再推动翻斗，慢而有力。 | 电机转 7.2 圈，翻斗抬起 36°，减速比 72 比 1 | 115 |

## 门、甲板与翼面

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="gull-wing-doors/README.zh-CN.md"><img src="gull-wing-doors/preview.webp" width="220" alt="鸥翼门"></a><br>[鸥翼门](gull-wing-doors/README.zh-CN.md) | 两扇门绕车顶的纵向轴向上翻开。 | 两扇门可以单独打开，各翻起 94° | 66 |
| <a href="geared-hatch/README.zh-CN.md"><img src="geared-hatch/preview.webp" width="220" alt="齿轮舱门"></a><br>[齿轮舱门](geared-hatch/README.zh-CN.md) | 旋钮通过 3 比 1 的齿轮开合一块坡道门。 | 旋钮转 270°，舱门转 90° | 29 |
| <a href="fold-out-decks/README.zh-CN.md"><img src="fold-out-decks/preview.webp" width="220" alt="折叠甲板"></a><br>[折叠甲板](fold-out-decks/README.zh-CN.md) | 左右两块甲板放平后，中间的平台沿带槽砖抽出。 | 甲板各放下 90°，平台抽出 64 mm | 152 |
| <a href="linked-flaps/README.zh-CN.md"><img src="linked-flaps/preview.webp" width="220" alt="联动翼面"></a><br>[联动翼面](linked-flaps/README.zh-CN.md) | 前翼和高处的尾翼通过两组曲柄连杆同步翻转。 | 手轮转 31°，前后翼面同时翻转 31° | 100 |

## 轮、履带与腿

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="crawler-track/README.zh-CN.md"><img src="crawler-track/preview.webp" width="220" alt="履带"></a><br>[履带](crawler-track/README.zh-CN.md) | 70 节履带链板围成一圈，两端是 40 齿轮。 | 端轮转 1 圈，履带走 20 节，即 128 mm | 119 |
| <a href="rocking-axles/README.zh-CN.md"><img src="rocking-axles/preview.webp" width="220" alt="摆动车桥"></a><br>[摆动车桥](rocking-axles/README.zh-CN.md) | 两根宽车桥各自左右摆动，让四只轮子都贴住不平的地面。 | 压过凸起时，每根车桥向左右各可摆 5.3° | 69 |
| <a href="tri-star-wheel/README.zh-CN.md"><img src="tri-star-wheel/preview.webp" width="220" alt="三星爬楼轮"></a><br>[三星爬楼轮](tri-star-wheel/README.zh-CN.md) | 每组星架装三只小轮。前轮顶到台阶时，整个星架翻过去，下一只轮子落到台阶上。 | 每上一级台阶，星架转 120°。小轮自由滚动 | 40 |
| <a href="walking-leg/README.zh-CN.md"><img src="walking-leg/preview.webp" width="220" alt="行走腿"></a><br>[行走腿](walking-leg/README.zh-CN.md) | 一条腿带髋、膝、踝三处关节。抬脚、前摆和落地时，脚掌始终放平。 | 每一步抬脚 17 mm，前移 30 mm | 50 |
| <a href="motor-steering/README.zh-CN.md"><img src="motor-steering/preview.webp" width="220" alt="电机转向桥"></a><br>[电机转向桥](motor-steering/README.zh-CN.md) | 一台电机通过一对锥齿轮和一根横拉杆带动两个前轮转向，前轮仍可自由滚动。 | 电机转 15°，两轮同时转向 9°，左右都可以 | 88 |
| <a href="twin-motor-axle/README.zh-CN.md"><img src="twin-motor-axle/preview.webp" width="220" alt="双电机后桥"></a><br>[双电机后桥](twin-motor-axle/README.zh-CN.md) | 主机内置两台电机，各用一根半轴直接驱动一个后轮。转弯时可以让一侧转得更快，不需要差速器。 | 电机转 1 圈，车轮转 1 圈，左右各自独立 | 28 |

## 夹爪与工作头

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="gripper/README.zh-CN.md"><img src="gripper/preview.webp" width="220" alt="双指夹爪"></a><br>[双指夹爪](gripper/README.zh-CN.md) | 两枚相同的齿轮让两根夹指同步开合。 | 拨动一根夹指 34°，另一根反向转 34° | 12 |
| <a href="sampling-arm/README.zh-CN.md"><img src="sampling-arm/preview.webp" width="220" alt="取样臂"></a><br>[取样臂](sampling-arm/README.zh-CN.md) | 带肩、肘、腕三处关节的机械臂，末端是双指夹爪。 | 关节用手摆位，夹爪保持水平，升降 39 mm | 31 |
| <a href="cutterhead/README.zh-CN.md"><img src="cutterhead/preview.webp" width="220" alt="盾构刀盘"></a><br>[盾构刀盘](cutterhead/README.zh-CN.md) | 六辐大刀盘绕自身轴转动，推进框同时沿四根导杆前移。后方另有一只可转的拼装臂。 | 刀盘自由转动，向前推进 32 mm，后方拼装臂转 110° | 197 |
| <a href="bucket-wheel/README.zh-CN.md"><img src="bucket-wheel/preview.webp" width="220" alt="斗轮"></a><br>[斗轮](bucket-wheel/README.zh-CN.md) | 八只料斗装在带斜撑的长臂末端，长臂可以升降。 | 用手转动斗轮，长臂抬起 17° | 225 |
| <a href="harvester-reel/README.zh-CN.md"><img src="harvester-reel/preview.webp" width="220" alt="拨禾轮"></a><br>[拨禾轮](harvester-reel/README.zh-CN.md) | 六根长拨杆绕一根轴转动，扫过整个割台。 | 转动主轴，六根拨杆一起转 | 74 |

## 旋翼与转轮

| 机构 | 作用 | 动作 | 零件 |
|:---:|---|---|---:|
| <a href="tiltrotor/README.zh-CN.md"><img src="tiltrotor/preview.webp" width="220" alt="倾转旋翼"></a><br>[倾转旋翼](tiltrotor/README.zh-CN.md) | 两只旋翼装在同一根长轴上，从朝前一起翻到朝上。每只旋翼各有自己的转轴。 | 一侧翻转 90°，另一侧跟随。旋翼自由转动 | 126 |
| <a href="yaw-rotor-head/README.zh-CN.md"><img src="yaw-rotor-head/preview.webp" width="220" alt="风机机头"></a><br>[风机机头](yaw-rotor-head/README.zh-CN.md) | 三叶风轮装在可以回转的机头上，用来对准风向。 | 用手转动机头，动图中摆动 44°。风轮自由转动 | 56 |
| <a href="level-wheel/README.zh-CN.md"><img src="level-wheel/preview.webp" width="220" alt="水平吊篮轮"></a><br>[水平吊篮轮](level-wheel/README.zh-CN.md) | 四辐转轮挂着四只吊篮，转动时吊篮保持竖直。每只托盘都能倾斜，让球滚出。 | 转轮每转四分之一圈，吊篮移到下一站。托盘可倾斜 18° | 163 |

机构库不断扩充中。

## 许可

机构由 [oreasono](https://github.com/oreasono) 设计，采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。零件外形来自 [LDraw 零件库](https://library.ldraw.org/)。
