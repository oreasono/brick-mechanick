# 电机和电子件

[回到项目](../README.zh-CN.md) · [English](README.md)

让积木机器动起来的零件：[乐高 Powered Up](powered-up.json)、[其他自带积木接口的电机](brick-motors.json)和 [CyberBrick](cyberbrick.json)。文件里每个数字都记在它的出处下面，空着的格子表示没有出处给出这个数字。

```bash
python3 scripts/motor.py gripper                # 哪些电机带得动这个机构，其他的为什么不行
python3 scripts/motor.py gripper --bricks-only  # 不用 3D 打印的安装座
```

## 乐高 Powered Up

电机和控制器直接和积木相连。程序用 [Pybricks](https://pybricks.com) 写，见[电机、接线和控制（英文）](../docs/power-and-control.md)。

| 编号 | 电机 | 能转多少 | 程序读得到角度 | 扭矩，N·cm | 转速，转/分 | 尺寸，毫米 |
|---|---|---|---|---|---|---|
| 88018, 45603 | 中号角度电机 | 任意角度，圈数不限 | 能 | 3.5 工作时，18 堵转时 | 135 工作时 | 24 × 32 × 72 |
| 88017, 45602 | 大号角度电机 | 任意角度，圈数不限 | 能 | 8 工作时，25 堵转时 | 135 工作时 | 40 × 32 × 72 |
| 88013 | 科技大号电机 | 任意角度，圈数不限 | 能 |  | 250 上限 | 24 × 31 × 64 |
| 88014 | 科技加大号电机 | 任意角度，圈数不限 | 能 |  | 250 上限 | 40 × 39 × 64 |
| 88008 | 中号直列电机 | 任意角度，圈数不限 | 能 |  | 200 上限 | 32 × 30 × 48 |
| 45607 | 小号角度电机 | 任意角度，圈数不限 | 能 |  | 103 上限 | 24 × 32 × 40 |
| 45303 | 简易中号直列电机 | 一直转，不知道位置 | 不能 |  |  | 24 × 24 × 48 |

## 其他自带积木接口的电机

自带十字轴或十字轴孔，能直接装在积木上，不需要为它打印零件。

| 编号 | 电机 | 能转多少 | 程序读得到角度 | 扭矩，N·cm | 转速，转/分 | 尺寸，毫米 |
|---|---|---|---|---|---|---|
| Geekservo grey | 9 克舵机，270°，输出十字轴 | 最多 270° | 不能 | 4.9 堵转时 | 83 空载 | 40 × 16 × 34.4 |
| Geekservo red | 9 克电机，输出十字轴 | 一直转，不知道位置 | 不能 | 4.9 堵转时 |  | 40 × 16 × 34.4 |
| EF05071 | 智能积木电机 | 任意角度，圈数不限 | 能 | 29 堵转时 | 125 空载 |  |

- **Geekservo：** 3.3 到 6 V，灰色款用三线舵机插头，带 5 V 舵机口的控制板都能供电。先核对三根线的顺序，再在摇臂空着的时候找到两端的位置。
- **智能积木电机：** 接哪吒 Pro 使用，它自带电池，需要插一块 micro:bit。

给普通小电机用的现成转接件：

| 编号 | 转接件 | 适配 |
|---|---|---|
| [3810](https://www.adafruit.com/product/3810) | TT 电机轴转十字轴 | TT 减速电机 |
| [4252](https://www.adafruit.com/product/4252) | 微型舵机轴转十字轴 | Adafruit 自家的微型舵机 |
| [6043](https://www.adafruit.com/product/6043) | 微型舵机的积木座 | 9 克微型舵机 |

## CyberBrick

拓竹的小型电子件，带遥控器和能跑 MicroPython 的核心板。它们没有积木接口。舵机需要一个座子，还要把 40 齿轴接到十字轴或孔梁上。减速电机的齿轮是散件，上下两半外壳要 3D 打印，可以在外壳上直接做出销孔。所有电机都不会告诉程序自己转到了哪里：180° 舵机会转到指定角度，另外两种只管转。

| 编号 | 电机 | 能转多少 | 程序读得到角度 | 扭矩，N·cm | 转速，转/分 | 尺寸，毫米 |
|---|---|---|---|---|---|---|
| PG001 | 9 克舵机，180° | 最多 180° | 不能 | 3.1 工作时，9.8 堵转时 | 71 空载 | 32.5 × 12 × 30.8 |
| LA024 | 030 电机加 1:48 减速组 | 一直转，不知道位置 | 不能 |  | 219 空载 | 22 × 18 × 54.4 |
| PG002 | 9 克舵机，连续转动 | 一直转，不知道位置 | 不能 |  | 80 空载 | 32.5 × 12 × 30.8 |

入门套装里有 1 个 180° 舵机、2 个带减速齿轮的电机、1 个连续转动的舵机、1 套接收端、1 套遥控器和 1 块电池。每个接收端有 4 个舵机口（5 V）和 2 个电机口（电压等于电池电压）。

## 控制器

| 编号 | 控制器 | 端口 |
|---|---|---|
| 88012 | 科技控制器 | 4 个 LPF2 |
| 88009 | 双口控制器 | 2 个 LPF2 |
| 45601 | 大号控制器 | 6 个 LPF2 |
| 45609 | 小号控制器 | 2 个 LPF2 |
| 88006 | Move 控制器，自带两个电机 | 2 个 LPF2 |
| EF05070 | 哪吒 Pro，需另配 micro:bit | 4 个 RJ11 电机口 |
| XA003+XA004 | 核心板加接收底板 | 2 个 电机口，4 个 舵机口，2 个 灯口 |

Move 控制器自带的两个电机占用 A、B 口。

## 去哪里买

| 零件 | 店铺 |
|---|---|
| 乐高 Powered Up | [乐高](https://www.lego.com/themes/powered-up/about)（全球），[BrickLink，二手和停产件](https://www.bricklink.com)（全球） |
| 其他自带积木接口的电机 | [小喵科技国际店](https://www.kittenbot.cc)（全球），[小喵科技淘宝店](https://kittenbot.taobao.com)（中国），[恩孚国际店](https://shop.elecfreaks.com)（全球），[Adafruit](https://www.adafruit.com)（美国） |
| CyberBrick | [拓竹欧洲商城](https://eu.store.bambulab.com/products/cyberbrick-hardware-kit)（欧洲），[拓竹商城](https://store.bambulab.cn/zh/products/cyberbrick-ultimate-hardware-kit)（中国），[京东，拓竹官方旗舰店](https://item.jd.com/product/LqJKzqC1h7AF1_ZGeKYLtA.html)（中国），[3DP Experts](https://www.3dpexperts.com/shop/bambu-lab-cyberbrick-hardware-kit)（美国），[3DJake](https://www.3djake.ie/bambu-lab/cyberbrick-beginner-hardware-kit)（爱尔兰） |

积木和 3D 打印件可以放进同一张 UniMake 订单，见[下单（英文）](../docs/ordering.md)。电子件需要另外购买。

## 添加电子件

写进这几个文件之一，或者照同样的格式新建一个。`kind`、`port`、`mount` 说明它是什么、怎么连接。其他数字都写在 `says` 里对应的出处下面，出处列在文件开头。写完运行 `python3 -m unittest scripts/tests/test_electronics.py`。

## 出处

查阅日期：2027-01-02。

- [LEGO Education, technical specifications of the Large Angular Motor](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltb9abb42596a7f1b3/5f8801b5f4c5ce0e93db1587/le_spike-prime_tech-fact-sheet_45602_1hy19.pdf)
- [LEGO Education, technical specifications of the Medium Angular Motor](https://assets.education.lego.com/v3/assets/blt293eea581807678a/blt692436dd1e8fa71c/5f8801d5c8a27c1d9614c27e/techspecs_technicmediumangularmotor.pdf)
- [LEGO Education, technical specifications of the Large Hub](https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltf512a371e82f6420/5f8801baf4f4cf0fa39d2feb/techspecs_techniclargehub.pdf)
- [Pybricks, list of LEGO hubs, motors and sensors](https://github.com/pybricks/technical-info/blob/9ebc51e0cdcb1af28ad37119f319e8f7f3bbd36b/assigned-numbers.md)
- [Pybricks 4.1.1, settings of motors with a rotation sensor](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/pbio/src/motor/servo_settings.c)
- [Pybricks 4.1.1, list of devices](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/lego/lego/device.h)
- [Pybricks 4.1.1, ports of the Technic Hub](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/pbio/platform/technic_hub/platform.c)
- [Pybricks 4.1.1, ports of the two-port Hub](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/pbio/platform/city_hub/platform.c)
- [Pybricks 4.1.1, ports of the Move Hub](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/pbio/platform/move_hub/platform.c)
- [Pybricks 4.1.1, ports of the Small Hub](https://github.com/pybricks/pybricks-micropython/blob/v4.1.1/lib/pbio/platform/essential_hub/platform.c)
- [LDraw parts library, measured from the drawing](https://library.ldraw.org/)
- [KittenBot, Grey Geekservo](https://www.kittenbot.cc/products/kittenbot-grey-geekservo-servo)
- [KittenBot, Red Geekservo](https://www.kittenbot.cc/products/kittenbot-red-geekservo-motor)
- [ELECFREAKS, PlanetX Smart Brick Motor](https://shop.elecfreaks.com/products/elecfreaks-planetx-smart-brick-motor)
- [ELECFREAKS, Nezha Pro](https://shop.elecfreaks.com/products/nezha-breakout-board-v2)
- [ELECFREAKS, manual of the Nezha Pro and its motor blocks](https://wiki.elecfreaks.com/en/microbit/planetx-series/expansion-board/nezha-v2/)
- [Adafruit, TT motor to cross axle](https://www.adafruit.com/product/3810)
- [Adafruit, micro servo to cross axle](https://www.adafruit.com/product/4252)
- [Adafruit, horizontal micro servo mount](https://www.adafruit.com/product/6043)
- [Bambu Lab store, CyberBrick Hardware Kit, contents of the Beginner Kit](https://eu.store.bambulab.com/products/cyberbrick-hardware-kit)
- [Bambu Lab, CyberBrick accessories specification](https://3d.nice-cdn.com/upload/file/Accessories_Specification.pdf)
- [Bambu Lab, 9g servo motor 180°, specification of B-PG001](https://3d.nice-cdn.com/upload/file/9g_Servo_Motor_180_-_PG001.pdf)
- [Bambu Lab, CyberBrick specification, 9g Servo Motor 360° - PG002.pdf](https://store.bblcdn.com/s1/default/ec4b0a29d6b04b34b0f4c5aa292a6398/Cyber_Brick_Hardware_Kit_Specification.zip)
- [Bambu Lab, 030 micro DC motor, specification of LA024](https://3d.nice-cdn.com/upload/file/030_Micro_DC_Motor_-LA024.pdf)
- [Bambu Lab, assembly guide of the single-axis reduction motor](https://store.bblcdn.com/s5/default/2d92dc1866ad449d803eaea6e57f9005/Assembly_Guide_of_Single_Axis_030_Reduction_Motor.pdf)
- [Bambu Lab forum, Power System Plan](https://forum.bambulab.com/t/power-system-plan-models-come-alive-3/233826)
- [Bambu Lab, CyberBrick solid models, measured](https://store.bblcdn.com/s1/default/fe15a13a18684533b32bc94ba1a8218b/Cyber_Brick_Hardware_Kit_Solid_Model.zip)
- [CyberBrick firmware source, no function returns a servo or motor angle](https://github.com/CyberBrick-Official/CyberBrick_Controller_Core/blob/9712a8439f339a09e454baf543b8e97a5b1f03a7/src/app_rc/bbl/servos.py)
