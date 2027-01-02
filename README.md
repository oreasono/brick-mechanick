# Brick Mechanick

**Design brick machines that actually move. Then have them made.**

[brickmechanick.com](https://brickmechanick.com)

English · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md)

Brick Mechanick is an open-source skill for AI agents. Describe a machine or share a photo. Your agent designs it from real LEGO® Technic-compatible parts, adds custom 3D-printed parts where they help, runs it through its full motion to look for collisions, and makes the manual, images and video. When you are happy with the design, you can order it directly from [UniMake](https://studio.unimake.ai), or use a local brick supplier you trust. The project covers both designing and ordering, for bricks as well as for 3D-printed parts that fit them.

Designing and checking both happen on your own machine. No account or cloud service needed.

![A fixed-gear bicycle: turning the crank drives the rear wheel](docs/fixie.webp)

*Fixed-gear bicycle, 106 parts. One turn of the crank turns the rear wheel one and a half times, forwards or backwards.*

## Try it

Send this to your agent:

```text
Use https://github.com/oreasono/brick-mechanick to design a hand-cranked drawbridge.
```

**Works with** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

More things to ask for:

- Show me how the fixed-gear bicycle works.
- Here is a photo of my excavator. Make a version with a working arm.
- Add a motor and a remote control to this model.
- Make the manual in Japanese and German.
- Check whether this design can be ordered.

## From idea to finished machine

1. **Design**: The agent studies references, chooses parts, designs any 3D-printed ones and builds the model
2. **Check**: Fit, motion and collisions are checked
3. **Power** (motorised designs only): The agent works out how far each part has to move and which motor can do it, then adds wiring and a program and checks them
4. **Present**: Manual, images and video are made
5. **Order** (optional): Every part and colour is compared with UniMake's factory catalogue, and 3D-printed parts join the same order. You confirm and pay on UniMake
6. **Build**: Someone builds it from real parts and shares photos

Hand-cranked machines skip the power step. The parts list uses standard part numbers, so you can also buy the bricks from any shop.

## Ready-made mechanisms

You don't have to start from nothing. The library holds 31 mechanisms that your agent can drop straight into a design, or take apart and change. Each one has an editable model, its movement, where to drive it and how far, its fixing points and a parts list.

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="Flat-six engine"></a><br>Flat-six engine | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="Folding pantograph"></a><br>Folding pantograph | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="Walking leg"></a><br>Walking leg |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="Two-finger gripper"></a><br>Two-finger gripper | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="Motor-driven steering"></a><br>Motor-driven steering | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="Crawler track"></a><br>Crawler track |

**[See all 31 mechanisms](library/README.md)**

Engines and drives, lifts and arms, doors and decks, wheels and legs, grippers and working heads, rotors. The library keeps growing.

Try: "Put the flat-six engine in this car and connect it to the rear wheels."

## Design cases

Two complete machines to open, change or borrow from. Each one shows how far it has got: checked, powered, ordered and built.

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="Fixed-gear bicycle, 106 parts, moved by hand"></a><br>Fixed-gear bicycle, 106 parts, moved by hand | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="Remote-controlled Cybertruck, 1,787 parts, three motors"></a><br>Remote-controlled Cybertruck, 1,787 parts, three motors |
|:---:|:---:|

**[Open the design cases](examples/README.md)**

## Motors and electronics

Tell your agent what should move. It compares the movement with the motors in the electronics library, names the ones that fit and where to buy them, and says why the others do not. It covers LEGO Powered Up and other motors that join bricks directly, and CyberBrick, which sits in 3D-printed holders. Bricks come first: printed parts are used only where bricks cannot do the job.

**[See the motors and hubs](electronics/README.md)**

Try: "Open and close the gripper with a motor."

## What is inside

**Design**

| Tool | What it does |
|---|---|
| Reference study | Compares the model with photos and drawings from the same angle |
| Part saver | Finds places where fewer, larger parts would do |
| Route planner | Plans a version with 3D-printed parts, one without, or both |
| Motor choice | Finds motors that can make the movement, with the reason when one cannot |
| 3D-printed parts | Designs custom parts that fit the bricks and saves them as STL files |

**Checks**

| Tool | What it does |
|---|---|
| Assembly check | Finds overlaps, loose parts and badly seated pins and axles |
| Motion check | Follows gears, joints and linkages through their full range |
| Collision check | Looks for parts that cut into each other at every step of the movement |
| Electrical check | Checks power, ports, wiring and declared loads |
| Program check | Checks Pybricks code against your hub, and CyberBrick settings and programs, without connecting to either |
| Driving check | Compares remote-control commands with how the wheels and vehicle move |
| Order check | Compares every part and colour with UniMake's factory catalogue |

**Things to show and share**

| Tool | What it makes |
|---|---|
| Manuals | Step-by-step building instructions in several languages, with the parts for each step |
| Video | Single mechanisms in motion, the whole machine in motion, and finished clips |
| Images | Cover pictures, views from every side, close-ups and see-through views |
| High-quality renderer | Ray-traced images and video with Mitsuba 3. Uses Metal on a Mac, CUDA on an NVIDIA card, and the processor elsewhere |
| Motion viewer | An offline page where you turn the mechanism yourself |
| Model and parts list | An editable LDraw file (`.mpd`) and a list with part numbers and colours |

## Special thanks

**Open-source projects**

| Project | What it does here | Licence |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | Checks assembly | AGPL-3.0, docs CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | Describes mechanisms and motion | AGPL-3.0, docs CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | Checks collisions and physics | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | Looks inside assemblies | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | Physics engine | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | Part shapes | CC BY 2.0 and CC BY 4.0 |
| LDCad shadow library | Where parts connect | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) and [pybricksdev](https://github.com/pybricks/pybricksdev) | Check and compile hub programs | MIT |
| [three.js](https://github.com/mrdoob/three.js) | Motion viewer | MIT |
| [Playwright](https://github.com/microsoft/playwright) | Captures images and video frames from the browser | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | Encodes video | LGPL-2.1, some parts GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | Ray-traced images and video | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | Agent icons | MIT |

**Commercial products and services**

- [UniMake](https://studio.unimake.ai): ordering provider, online 3D studio and factory catalogue
- [Buzee](https://buzee.io): custom brick kits for teams, from a single box
- [Claude](https://claude.ai) and [ChatGPT](https://chatgpt.com), including [Claude Code](https://claude.com/claude-code) and [Codex](https://github.com/openai/codex): the agents this skill is made for
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about) and [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick): the motors and hubs in the electronics library
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page): opens and edits the exported models

## Contributing

The most useful contributions are photos and notes from real builds. They show how firmly parts grip, how much friction there is and how a motor copes under load. Mechanisms that broke a check, and parts whose connections are wrong or missing, help too. Failed builds are welcome.

## The name

*Mechanick* is an old English spelling of "mechanic". Joseph Moxon used it for *Mechanick Exercises*, his 17th-century handbook of practical trades.

## Licence

Code is under [AGPL-3.0](LICENSE). Documentation is under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The mechanisms and design cases are by [oreasono](https://github.com/oreasono), also under CC BY-SA 4.0.

LEGO® and TECHNIC are trademarks of the LEGO Group, which does not sponsor, authorize or endorse this project.
