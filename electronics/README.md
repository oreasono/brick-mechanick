# Motors and electronics

[Back to the project](../README.md) · [简体中文](README.zh-CN.md)

Parts that make a brick machine move: [LEGO Powered Up](powered-up.json), [other motors with brick fittings](brick-motors.json) and [CyberBrick](cyberbrick.json). The files keep each number under the source that states it. An empty field means that no source gives the number.

```bash
python3 scripts/motor.py gripper                # which motors can move this mechanism, and why not the others
python3 scripts/motor.py gripper --bricks-only  # without 3D-printed holders
```

## LEGO Powered Up

Motors and hubs join bricks directly. Programs use [Pybricks](https://pybricks.com): see [Motors, wiring and control](../docs/power-and-control.md).

| Number | Motor | Turns | Program can read the angle | Torque, N cm | Speed, rpm | Size, mm |
|---|---|---|---|---|---|---|
| 88018, 45603 | Medium angular motor | any angle, without end | yes | 3.5 at work; 18 stalled | 135 at work | 24 × 32 × 72 |
| 88017, 45602 | Large angular motor | any angle, without end | yes | 8 at work; 25 stalled | 135 at work | 40 × 32 × 72 |
| 88013 | Technic large motor | any angle, without end | yes |  | 250 at most | 24 × 31 × 64 |
| 88014 | Technic XL motor | any angle, without end | yes |  | 250 at most | 40 × 39 × 64 |
| 88008 | Medium linear motor | any angle, without end | yes |  | 200 at most | 32 × 30 × 48 |
| 45607 | Small angular motor | any angle, without end | yes |  | 103 at most | 24 × 32 × 40 |
| 45303 | Simple medium linear motor | keeps turning, no position | no |  |  | 24 × 24 × 48 |

## Other motors with brick fittings

They have a cross axle or axle hole and fit on bricks, so nothing has to be printed for them.

| Number | Motor | Turns | Program can read the angle | Torque, N cm | Speed, rpm | Size, mm |
|---|---|---|---|---|---|---|
| Geekservo grey | 9g servo, 270°, with a cross axle | up to 270° | no | 4.9 stalled | 83 unloaded | 40 × 16 × 34.4 |
| Geekservo red | 9g motor with a cross axle | keeps turning, no position | no | 4.9 stalled |  | 40 × 16 × 34.4 |
| EF05071 | Smart brick motor | any angle, without end | yes | 29 stalled | 125 unloaded |  |

- **Geekservo:** 3.3 to 6 V, three-wire servo plug on the grey one. It can run from any board with 5 V servo ports. Compare the order of the wires first, then find both end positions with the arm free.
- **Smart brick motor:** runs from the Nezha Pro box, which has its own battery and takes a micro:bit.

Ready-made adapters for hobby motors:

| Number | Adapter | Fits |
|---|---|---|
| [3810](https://www.adafruit.com/product/3810) | TT motor shaft to cross axle | DC gearbox TT motor |
| [4252](https://www.adafruit.com/product/4252) | Micro servo shaft to cross axle | Adafruit's micro servo |
| [6043](https://www.adafruit.com/product/6043) | Brick holder for a micro servo | 9g micro servo |

## CyberBrick

Small electronics by Bambu Lab, with a remote and a core board that runs MicroPython. They have no brick fittings. The servo needs a holder and a joint from its 40-tooth shaft to an axle or beam. The geared motor is sold as loose gears: its two-part housing is 3D-printed, and can carry pin holes. No motor tells the program where it is. The 180° servo goes to the angle it is given, the others only turn.

| Number | Motor | Turns | Program can read the angle | Torque, N cm | Speed, rpm | Size, mm |
|---|---|---|---|---|---|---|
| PG001 | 9g servo, 180° | up to 180° | no | 3.1 at work; 9.8 stalled | 71 unloaded | 32.5 × 12 × 30.8 |
| LA024 | 030 motor with 1:48 gears | keeps turning, no position | no |  | 219 unloaded | 22 × 18 × 54.4 |
| PG002 | 9g servo, keeps turning | keeps turning, no position | no |  | 80 unloaded | 32.5 × 12 × 30.8 |

The Beginner Kit has one 180° servo, two motors with gears, one servo that keeps turning, a receiver, a remote and a battery. Each receiver has four servo ports with 5 V and two motor ports with the battery's voltage.

## Hubs

| Number | Hub | Ports |
|---|---|---|
| 88012 | Technic Hub | 4 LPF2 |
| 88009 | Hub, two ports | 2 LPF2 |
| 45601 | Large Hub | 6 LPF2 |
| 45609 | Small Hub | 2 LPF2 |
| 88006 | Move Hub, two motors built in | 2 LPF2 |
| EF05070 | Nezha Pro, needs a micro:bit | 4 RJ11 for motors |
| XA003+XA004 | Core board with receiver shield | 2 motor, 4 servo, 2 light |

The Move Hub's own two motors are on ports A and B.

## Where to buy

| Parts | Shops |
|---|---|
| LEGO Powered Up | [LEGO](https://www.lego.com/themes/powered-up/about) (Worldwide), [BrickLink, used and retired parts](https://www.bricklink.com) (Worldwide) |
| Other motors with brick fittings | [KittenBot](https://www.kittenbot.cc) (Worldwide), [Taobao, KittenBot's shop](https://kittenbot.taobao.com) (China), [ELECFREAKS](https://shop.elecfreaks.com) (Worldwide), [Adafruit](https://www.adafruit.com) (USA) |
| CyberBrick | [Bambu Lab](https://eu.store.bambulab.com/products/cyberbrick-hardware-kit) (Europe), [Bambu Lab China](https://store.bambulab.cn/zh/products/cyberbrick-ultimate-hardware-kit) (China), [JD.com, Bambu Lab's official shop](https://item.jd.com/product/LqJKzqC1h7AF1_ZGeKYLtA.html) (China), [3DP Experts](https://www.3dpexperts.com/shop/bambu-lab-cyberbrick-hardware-kit) (USA), [3DJake](https://www.3djake.ie/bambu-lab/cyberbrick-beginner-hardware-kit) (Ireland) |

Bricks and 3D-printed parts go together in one UniMake order: see [Ordering](../docs/ordering.md). Electronics are bought separately.

## Add a device

Add it to one of these files, or start another in the same form. `kind`, `port` and `mount` say what it is and how it joins. Every other number goes under `says` and the source that states it, with the source listed at the top. Then run `python3 -m unittest scripts/tests/test_electronics.py`.

## Sources

Read on 2027-01-02.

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
