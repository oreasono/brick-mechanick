# Brick Mechanick

**设计真的会动的积木机械，还能下单做出来。**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · 简体中文 · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md)

Brick Mechanick 是一个给 AI Agent 用的开源技能。你描述一台机器，或者发一张照片，Agent 就用兼容乐高® Technic 的真实零件把它设计出来，需要时加上定制的 3D 打印件，让它走完整个动作、检查有没有碰撞，再做好说明书、图片和视频。设计满意了，可以直接在 [UniMake](https://studio.unimake.ai) 下单，或者选用你信任的本地积木供应商。本项目还同时支持积木和兼容积木的 3D 打印件的设计和下单。

设计和验证都在你本地进行，不需要账号和云服务。

![死飞公路车：摇动曲柄，带动后轮](docs/fixie.webp)

*死飞公路车，106 件。曲柄转一圈，后轮转一圈半，正转倒转都行。*

## 试一下

把这句话发给你的 Agent：

```text
用 https://github.com/oreasono/brick-mechanick 设计一座手摇吊桥。
```

**支持** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

还可以这样说：

- 给我讲讲死飞公路车是怎么动起来的。
- 这是我的挖掘机照片，做一个大臂能动的版本。
- 给这个模型加上电机和遥控。
- 说明书做成日语和德语的。
- 查一下这个设计能不能下单。

## 从想法到实物

1. **设计**：Agent 查参考资料、选零件、设计需要的 3D 打印件，搭出模型
2. **检查**：检查拼装、运动和碰撞
3. **电路与程序**（电动款）：算出每个部件要动多少、哪种电机带得动，再加上接线和控制程序，并逐项检查
4. **展示**：制作说明书、图片和视频
5. **下单**（可选）：把每种零件和颜色与 UniMake 的工厂目录比对，3D 打印件放进同一张订单，由你在 UniMake 确认并付款
6. **拼装**：用真实零件拼出来，分享照片

手摇的机器跳过电路与程序这一步。零件表用的是通用零件号，在哪家店都能买到积木。

## 现成的机构库

不用每次都从零开始。机构库里有 31 个机构，Agent 可以直接装进设计里，也可以拆开来改。每个机构都带可编辑的模型、动作数据、从哪里驱动和要动多少、固定点和零件表。

| <a href="library/flat-six-engine/README.zh-CN.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="水平对置六缸发动机"></a><br>水平对置六缸发动机 | <a href="library/pantograph/README.zh-CN.md"><img src="library/pantograph/preview.webp" width="260" alt="折叠受电弓"></a><br>折叠受电弓 | <a href="library/walking-leg/README.zh-CN.md"><img src="library/walking-leg/preview.webp" width="260" alt="行走腿"></a><br>行走腿 |
|:---:|:---:|:---:|
| <a href="library/gripper/README.zh-CN.md"><img src="library/gripper/preview.webp" width="260" alt="双指夹爪"></a><br>双指夹爪 | <a href="library/motor-steering/README.zh-CN.md"><img src="library/motor-steering/preview.webp" width="260" alt="电机转向桥"></a><br>电机转向桥 | <a href="library/crawler-track/README.zh-CN.md"><img src="library/crawler-track/preview.webp" width="260" alt="履带"></a><br>履带 |

**[查看全部 31 个机构](library/README.zh-CN.md)**

分为六类：发动机与传动，升降与臂架，门、甲板与翼面，轮、履带与腿，夹爪与工作头，旋翼与转轮。机构库不断扩充中。

可以这样说：“把六缸发动机装进这辆车，再接到后轮上。”

## 设计案例库

两款完整的机器，可以打开来改，也可以借用里面的机构。每款都标明进行到哪一步：检查、电路与程序、下单、拼装。

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="死飞公路车，106 件，手动"></a><br>死飞公路车，106 件，手动 | <a href="examples/cybertruck-rc/README.zh-CN.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="遥控电动 Cybertruck，1,787 件，三台电机"></a><br>遥控电动 Cybertruck，1,787 件，三台电机 |
|:---:|:---:|

**[打开设计案例库](examples/README.zh-CN.md)**

## 电机和电子件

告诉 Agent 你想让什么动起来，它会拿这个动作去比对电子件库，告诉你哪些电机合适，其他的为什么不行。收录了乐高 Powered Up 等能直接和积木相连的电机，也收录了 CyberBrick（装在 3D 打印的座子里），还列出了在哪里买。能用积木就用积木，积木做不到的地方才用打印件。

**[查看电机和控制器](electronics/README.zh-CN.md)**

可以这样说：“用电机让夹爪开合。”

## 里面有哪些工具

**设计**

| 工具 | 做什么 |
|---|---|
| 原型对照 | 从同一角度，把模型和照片、图纸放在一起比 |
| 减件建议 | 找出能用更少、更大的零件代替的地方 |
| 路线规划 | 规划含 3D 打印件的版本、不含的版本，或两个都做 |
| 选电机 | 找出带得动这个动作的电机，不合适的说明原因 |
| 3D 打印件 | 设计能和积木配合的定制件，存成 STL 文件 |

**检查**

| 工具 | 做什么 |
|---|---|
| 拼装检查 | 找出重叠、散件，以及没插到位的销和轴 |
| 运动检查 | 让齿轮、关节和连杆走完整个行程 |
| 碰撞检查 | 逐个位置检查有没有零件互相穿插 |
| 电气检查 | 检查电源、端口、接线和已填写的负载 |
| 程序检查 | 按你的主控检查 Pybricks 代码，也检查 CyberBrick 的配置和程序，都不需要连接硬件 |
| 行驶检查 | 核对遥控指令和车轮、整车的运动是否一致 |
| 下单检查 | 把每种零件和颜色与 UniMake 的工厂目录比对 |

**展示和分享**

| 工具 | 做出什么 |
|---|---|
| 说明书 | 多语言的分步搭建说明，每一步都列出所需零件 |
| 视频素材 | 单个机构的动作、整机的动作，以及剪好的成片 |
| 图片素材 | 封面图、各个方向的视图、特写和透视图 |
| 高画质渲染 | 用 Mitsuba 3 光线追踪出图片和视频。Mac 上用 Metal，NVIDIA 显卡上用 CUDA，其他电脑用处理器 |
| 试转页面 | 可以离线打开，自己动手转动机构 |
| 模型和零件表 | 可编辑的 LDraw 文件（`.mpd`），以及带零件号和颜色的清单 |

## 特别感谢

**开源项目**

| 项目 | 在这里做什么 | 许可证 |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | 检查拼装 | AGPL-3.0，文档 CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | 描述机构和运动 | AGPL-3.0，文档 CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | 检查碰撞和物理表现 | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | 查看装配内部 | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | 物理引擎 | Apache-2.0 |
| [LDraw 零件库](https://library.ldraw.org/) | 零件外形 | CC BY 2.0 和 CC BY 4.0 |
| LDCad shadow library | 零件的连接位置 | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) 和 [pybricksdev](https://github.com/pybricks/pybricksdev) | 检查和编译主控程序 | MIT |
| [three.js](https://github.com/mrdoob/three.js) | 试转页面 | MIT |
| [Playwright](https://github.com/microsoft/playwright) | 从浏览器里截取图片和视频画面 | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | 视频编码 | LGPL-2.1，部分为 GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | 用光线追踪出图片和视频 | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | Agent 图标 | MIT |

**商业产品和服务**

- [UniMake](https://studio.unimake.ai)：负责接单，并提供在线 3D 工作室和工厂目录
- [Buzee](https://buzee.io)：给团队定制积木套装，一盒起订
- [Claude](https://claude.ai) 和 [ChatGPT](https://chatgpt.com)，包括 [Claude Code](https://claude.com/claude-code) 和 [Codex](https://github.com/openai/codex)：使用这个技能的 Agent
- [乐高 Powered Up](https://www.lego.com/themes/powered-up/about) 和 [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick)：电子件库收录的电机和控制器
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page)：可以打开和编辑导出的模型

## 参与贡献

最有用的贡献是实物拼装的照片和记录，它们能告诉大家零件咬合有多紧、摩擦有多大、电机带载时表现如何。让检查出错的机构，以及连接位置有误或缺失的零件，也很有帮助。拼失败的同样欢迎发来。

## 名字的来历

*Mechanick* 是 mechanic（机械师）的英文古拼法。17 世纪，Joseph Moxon 写过一本讲各种手艺的书，就叫 *Mechanick Exercises*。

## 许可证

代码采用 [AGPL-3.0](LICENSE)，文档采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。机构库和设计案例由 [oreasono](https://github.com/oreasono) 设计，同样采用 CC BY-SA 4.0。

LEGO® 和 TECHNIC 是乐高集团的商标。乐高集团没有赞助、授权或认可本项目。
