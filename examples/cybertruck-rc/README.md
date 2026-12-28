# Remote-controlled Cybertruck

[Design cases](../README.md) · [简体中文](README.zh-CN.md)

![Driving, steering, reversing and opening the doors](preview.webp)

A Cybertruck you drive with a handheld remote. Two motors turn the rear wheels, one each, and a third motor steers the front wheels. The four doors and the tailgate open by hand, and there are five seats inside.

It has 1,787 parts and is 526 mm long, 208 mm wide and 164 mm high.

The animation follows the driving program in [control/Floor_trial.py](control/Floor_trial.py), run in simulation.

## How far it has got

| Step | Result |
|---|---|
| Checked | Steering, wheels, doors and tailgate were checked at 2,450 positions, with no clashes. The saved pose stands still in simulation |
| Power | Wiring route and three programs are ready. The driving logic passed 54 simulated tests. It has not run on real motors yet |
| Ordered | Not yet |
| Built | Not yet |

## How it works

| | |
|---|---|
| ![Front axle](images/steering.jpg) | **Steering.** The motor turns 15° and both front wheels steer 9°, through a 12-tooth and a 20-tooth gear and a tie rod. [Use this mechanism](../../library/motor-steering/README.md) |
| ![Rear axle](images/rear-drive.jpg) | **Drive.** Each rear wheel has its own motor inside the hub. In a turn the program runs the outer wheel a little faster. [Use this mechanism](../../library/twin-motor-axle/README.md) |
| ![Cabin](images/cabin.jpg) | **Cabin.** The steering motor hides in the centre console. Front doors open 58°, rear doors 52° |
| ![Tailgate](images/tailgate.jpg) | **Bed.** The tailgate folds down 90°. The hub's button is reached through the bed, and the battery box slides out underneath |

## Electronics

| Part | LEGO number | Where it goes |
|---|---|---|
| Move Hub with two motors | 88006 | Between the rear wheels. Takes 6 AAA batteries |
| Medium linear motor | 88008 | Centre console, plugged into port C |
| Remote control | 88010 | In your hand. Takes 4 AAA batteries |

LEGO has retired the Move Hub, so make sure you can get one before you order the bricks.

![Wiring, seen from above with the front on the left](images/wiring.jpg)

The motor's flat cable runs under the right side of the floor. Plug it in before you close the floor. There is only about 7.5 mm of slack.

## First run

The programs are for [Pybricks](https://pybricks.com/) 4.1.1. Build the 255-part chassis first and test it before you add the body.

The model is saved with its front wheels turned 9° to the right. **Turn them straight by hand, with the power off, every time before you start a program.** Page 1 of the [alignment sheet](wheel-alignment.zh-CN.pdf) helps when printed on A4 at 100%.

Use the three programs in this order:

| Program | What it is for | Limit for each press |
|---|---|---:|
| [Port_test.py](control/Port_test.py) | Wheels off the ground. Test one motor at a time | 0.4 s |
| [Cybertruck_RC.py](control/Cybertruck_RC.py) | Wheels off the ground. Drive and steer together | 1.6 s |
| [Floor_trial.py](control/Floor_trial.py) | First drive on a flat floor, at up to about 0.15 m/s | 3.2 s |

1. Start the program. When the light is red, press the green button on the remote.
2. When the light is yellow, let go of everything. Then press both red buttons together and let go.
3. When the light is green, you can drive.

| Button | Action |
|---|---|
| Left + / − | Forwards / backwards |
| Right + / − | Steer right / left |
| Any red button, or the green one | Stop and end the program |

## Files

| File | What it is |
|---|---|
| [viewer.html](viewer.html) | Steer, open the doors, or step through the build. Download it and open it in a browser. In Chinese |
| [model.mpd](model.mpd) | Editable LDraw model, 31 groups and 75 steps |
| [chassis.mpd](chassis.mpd) | The 255-part chassis on its own |
| [parts.csv](parts.csv) | Parts list: 92 part numbers, 1,787 pieces |
| [chassis-parts.csv](chassis-parts.csv) | Parts for the chassis. They are already counted in the full list |
| [steps.csv](steps.csv) | Parts for each step. Step names are in Chinese |
| [control/](control/) | The three programs |
| [wheel-alignment.zh-CN.pdf](wheel-alignment.zh-CN.pdf) | Alignment sheets for the front wheels. In Chinese |
| [checks/](checks/) | Results for movement, driving program and standing. The model files have since gained author and licence lines, nothing else |

## Good to know when you build

- The front wheels pass the frame with about 1.2 mm to spare. Check that spot first.
- Tyres can roll a little on a shelf. In 3 of 14 wheel positions the simulated car moved more than 2 mm, so put a chock under a wheel when you display it.

## Credits

Part shapes come from the [LDraw Parts Library](https://library.ldraw.org/). Their authors and licences are listed in [CREDITS.txt](CREDITS.txt). The model, pictures and pages are by [oreasono](https://github.com/oreasono), under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The programs in `control/` are under AGPL-3.0, like the rest of the code.

Tesla and Cybertruck are trademarks of Tesla, Inc. This is a fan-made model.
