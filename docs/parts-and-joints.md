# Parts, joints and movement

## Coordinates

Models use LDraw units and axes.

- X points right, **-Y points up**, Z points to the back.
- 1 LDU = 0.4 mm. One stud = 20, one brick = 24 high, one plate = 8 high.
- `at` is where the part's own origin goes. `turn` is the part's rotation. Angles are degrees, by the right-hand rule: about Z, a positive angle turns X towards +Y, which is **down**.
- Holes of beams lie 20 apart. With an odd number of holes the middle one is at the origin. With an even number the origin lies between two holes.

Most parts have their origin in the middle. Thin beams such as 6632 have it at one end: `part.py` tells you.

A brick or plate has its origin in the middle of its top, under the studs. To put a part on another one, subtract its own height: a plate on a brick at y = 0 goes to y = -8, a brick on it to y = -32.

**Holes in bricks and beams together.** The hole of a Technic brick lies 10 below its top. Beam holes are 20 apart, bricks 24, so heights only meet at some places. A beam can join two Technic bricks, one above the other, at these distances:

| Between the two Technic bricks | From hole to hole | In beam holes |
|---|---:|---:|
| 2 plates | 40 | 2 |
| 2 bricks and 1 plate | 80 | 4 |
| 4 bricks | 120 | 6 |

## A complete example

A crank lifts an arm through a pair of gears. 22 parts. Save it as `work/barrier/design.py` and run it. It passes the full check. It has no base, so with `--stand` the check reports that it does not stay put: build it into something wider before it has to stand on a table.

For a project outside the checkout, omit the `sys.path.insert` line. From the repository root, run `PYTHONPATH="$PWD/scripts" python3 "$project/design.py"` with `project` set to the project folder. Then use `python3 scripts/check.py "$project"`. This keeps the project and its outputs in their own folder.

```python
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / "scripts"))
from brick import Model, rot, spin

ALONG_X = rot("x", 90, "z", 90)     # a beam along X with its holes along Z
AXLE_Z = rot("y", 90)               # an axle or pin along Z

m = Model("Barrier", author="Your name")

m.step("Join two long beams with a short one at each end")
for z in (0, 40):
    m.part("frame", "32525", 71, (0, 0, z), ALONG_X)
for x in (-90, 90):
    m.part("frame", "43857", 72, (x, 0, 20), ALONG_X)
    for dx in (-10, 10):
        m.part("frame", "6558", 1, (x + dx, 0, 20), AXLE_Z)

m.step("Put in the crank with the small gear")
m.part("crank", "3706", 0, (-20, 0, 10), AXLE_Z)
m.part("crank", "3647", 71, (-20, 0, 20))
m.part("crank", "3713", 4, (-20, 0, -20))            # bushes keep the axle from sliding
m.part("crank", "3713", 4, (-20, 0, 60))
m.part("crank", "11478", 4, (-20, -40, -35), rot("x", 90))
m.part("crank", "32123b", 14, (-20, 0, -45))
m.part("crank", "4519", 71, (-20, -80, -60), AXLE_Z)
m.part("crank", "3713", 14, (-20, -80, -50))
m.part("crank", "3713", 14, (-20, -80, -70))

m.step("Put in the arm with the large gear")
m.part("arm", "32073", 71, (20, 0, 20), AXLE_Z)
m.part("arm", "3648b", 71, (20, 0, 20))
m.part("arm", "3713", 4, (20, 0, -20))
m.part("arm", "11478", 14, (60, 0, 55), ALONG_X)
m.part("arm", "32123b", 14, (20, 0, 65))

# 8 teeth drive 24: three quarters of a turn lifts the arm by 90 degrees.
# The 22.5 degrees turn the small gear by half a tooth, so its teeth sit in the gaps of the large one.
m.move("crank", lambda t: spin("z", 22.5 + 270 * t, through=(-20, 0, 0)))
m.move("arm", lambda t: spin("z", -90 * t, through=(20, 0, 0)))
m.save(here, inputs={"crank": "hand"})
```

A **group** is everything that moves as one piece. Parts that are pushed or pinned together and never move against each other belong to the same group.

## Turning parts

| Part, as it comes | To lie along X | To lie along Y (upright) | To lie along Z |
|---|---|---|---|
| Beam (along Z, holes along Y) | holes along Z: `rot("x", 90, "z", 90)`<br>holes along Y: `rot("y", 90)` | holes along Z: `rot("x", 90)`<br>holes along X: `rot("x", 90, "y", 90)` | holes along Y: as it comes<br>holes along X: `rot("z", 90)` |
| Axle or pin (along X) | as it comes | `rot("z", 90)` | `rot("y", 90)` |
| Gear, worm, bush or wheel (axle hole along Z) | `rot("y", 90)` | `rot("x", 90)` | as it comes |
| Technic brick (along X, holes along Z, studs up) | as it comes | | `rot("y", 90)`, holes along X |

`rot("x", 90, "z", 90)` turns about the model's X axis first, then about its Z axis. The cross of an axle must line up with the cross hole, so turn axles, gears and bushes on the same shaft together, or by steps of 90 degrees.

## Common parts

Positions are in the part's own axes. Look up any other part with `python3 scripts/part.py <number>`.

| Part | Number | Connections |
|---|---|---|
| Beam, by number of holes | 2: 43857, 3: 32523, 5: 32316, 7: 32524, 9: 40490, 11: 32525, 13: 41239, 15: 32278 | Round holes along Y, every 20 along Z, centred |
| Beam 2 with a cross hole | 60483 | Cross (0 0 0), round (0 0 20) |
| Beam 2 x 4 bent 90° | 32140 | Cross (0 0 0), round (0 0 20) (0 0 40) (0 0 60) (20 0 60) |
| Beam 3 x 5 bent 90° | 32526 | Round z 0 to 80 at x 0, and (20 0 80) (40 0 80) |
| Thin beams, 10 thick, cross holes at the ends | 3: 6632, 4: 32449, 5: 11478 | 6632: cross (0 0 0) (0 0 40)<br>32449: cross z ±30, round z ±10<br>11478: cross z ±40, round z -20, 0, 20 |
| Frame 5 x 7 | 64179 | Round along Y at x ±40, z ±20 ±60. Along X at x ±40, z 0 ±40. Along Z at x 0 ±20, z ±60 |
| Frame 5 x 11 | 64178 | 100 x 218. See `part.py` |
| Pin with friction, 2 long | 2780 | Ends at x ±10. Holds firmly |
| Pin without friction, 2 long | 3673 | Ends at x ±10. For joints that turn |
| Pin with friction, 3 long | 6558 | x -20, 0, 20 |
| Pin and axle in one | 43093 with friction, 3749 without | Pin at x -10, axle at x 10 |
| Axle, by length in studs | 2: 32062, 3: 4519, 4: 3705, 5: 32073, 6: 3706, 7: 44294, 8: 3707, 9: 60485, 10: 3737, 12: 3708 | Centred, 20 for each stud |
| Axle with a stop at +X | 3: 24316, 4: 87083, 5: 15462 | |
| Bush, 20 long | 3713 | Cross along Z |
| Half bush, 10 long | 32123b | Cross along Z |
| Axle joiner | 59443 | Cross along Z at z ±10 |
| Pin joiner | 62462 | Round along X at x ±10 |
| Cross block, 2 long | 6536 | Cross along X at (0 0 0), round along Z at (0 20 0) |
| Cross block, 3 long | 32184 | Cross along X at y ±20, round along Z at (0 0 0) |
| Cross block, 3 pins | 63869 | Cross along X at (0 0 0), round along Z at (-20 20 0) (0 20 0) (20 20 0) |
| Technic brick, by studs | 2: 3700, 4: 3701, 6: 3894, 8: 3702, 16: 3703 | Round along Z at y 10, every 20 along X, between the studs |
| Technic brick 2 with a cross hole | 32064a | Cross along Z at (0 10 0) |
| Technic brick 1 x 1 | 6541 | Round along Z at (0 10 0) |
| Bricks, 24 high | 1 x 1: 3005, 1 x 2: 3004, 1 x 3: 3622, 1 x 4: 3010, 1 x 6: 3009, 1 x 8: 3008<br>2 x 2: 3003, 2 x 3: 3002, 2 x 4: 3001, 2 x 6: 2456, 2 x 8: 3007 | Studs every 20, longer side along X |
| Plates, 8 high | 1 x 1: 3024, 1 x 2: 3023b, 1 x 3: 3623, 1 x 4: 3710, 1 x 6: 3666, 1 x 8: 3460<br>2 x 2: 3022, 2 x 3: 3021, 2 x 4: 3020, 2 x 6: 3795, 2 x 8: 3034, 2 x 10: 3832<br>4 x 4: 3031, 4 x 6: 3032, 4 x 8: 3035, 6 x 6: 3958, 6 x 8: 3036, 6 x 10: 3033, 6 x 12: 3028, 6 x 16: 3027, 8 x 16: 92438 | The same |
| Tiles, 8 high, no studs | 1 x 1: 3070b, 1 x 2: 3069b, 1 x 4: 2431, 1 x 6: 6636, 1 x 8: 4162, 2 x 2: 3068b, 2 x 4: 87079, 2 x 6: 69729 | Longer side along X |
| Turntable, 28 teeth | 99009 bottom, 99010 top | Look at `yaw-rotor-head` in the library for how they join |

Colour numbers: 0 black, 1 blue, 2 green, 4 red, 14 yellow, 15 white, 25 orange, 71 light grey, 72 dark grey. The full list is in `.tools/ldraw/LDConfig.ldr`.

## Joints

| You want | Use |
|---|---|
| Two beams that never move | Two pins with friction, 2780 |
| A hinge | One pin without friction, 3673, or an axle in round holes |
| A shaft that turns in the frame | An axle through **round** holes. A cross hole locks it |
| A lever or gear that turns with the shaft | The axle through its **cross** hole |
| A slide | Two parallel axles in round holes, or a beam between two others |

## Gears

| Gear | Number | Teeth | Radius that matters |
|---|---|---:|---:|
| Spur | 3647 | 8 | 10 |
| Spur | 94925 | 16 | 20 |
| Spur | 3648b | 24 | 30 |
| Spur | 3649 | 40 | 50 |
| Double bevel | 32270 | 12 | 15 |
| Double bevel | 32269 | 20 | 25 |
| Double bevel | 32498 | 36 | 45 |
| Bevel | 6589 | 12 | 15 |
| Bevel | 32198a | 20 | 25 |
| Worm, 40 long | 4716 | 1 | 10 |

The radius is 1.25 times the number of teeth.

- **Side by side:** distance between the axles = both radii added. 8 and 24: 40. 16 and 16: 40. 12 and 20: 40. 24 and 40: 80. The second gear turns the other way, by teeth of the first ÷ teeth of the second.
- **Teeth must not meet:** each of these gears has a tooth on its own X axis. Two gears next to each other along X both point a tooth at the other, so turn one shaft by half a tooth: 180° ÷ its number of teeth. In any other direction, run the full check: when teeth meet, it says by how many degrees to turn which group.
- **At a right angle (bevel or double bevel):** measure along each axle from the point where both axles cross. Each gear's centre goes at the **other** gear's radius plus 5. 12 and 20: the 12 at 30, the 20 at 20. Two of 12: both at 20.
- **Worm:** its axle crosses the gear's axle at a right angle. Distance = 10 + the gear's radius. One turn of the worm moves the gear by one tooth, and the gear cannot turn the worm back. The thread is right-handed. Worm along X above (at -Y) a gear on Z: turning the worm by +360° about X turns the gear by -360° ÷ its teeth about Z. Below the gear, or with either axis reversed, the sign changes. The check tells you when it is wrong. The thread reaches 12.7 from its axle. A beam or brick whose side is only 10 away is in its path: leave one more stud.
- **Rack:** one turn of a gear moves the rack by 8 LDU for each tooth. Copy the distance from `rack-climber`.
- **Chain, tracks, knob wheels, turntables, linkages:** copy a checked module from the library.

Keep a gear within two studs of a bearing. Add a second bearing on the other side when it carries load.

## Movement

`t` runs from 0 to 1. A movement is what happens to the group on top of its position in the design.

```python
spin("z", angle, through=(x, y, z))      # turn about a line through this point
slide(x=0, y=-60 * t, z=0)               # move straight
then(first, second)                      # one after the other, both in the model's own axes
```

- `repeat="there and back"` (standard): t = 1 is the far end, and the machine returns the same way.
- `repeat="loop"`: t = 1 looks the same as t = 0. For wheels and engines.
- A gear on a moving arm: `then(spin about its own axle, movement of the arm)`.
- `steps=36` positions are normal. No part should turn more than about 15° from one position to the next, or the check can miss a collision in between. Five turns of a crank need about 120.

**Linkages.** Work out the driven end first, then where the links meet, then each link's angle:

```python
import math
from brick import meet, slide, spin, then

def coupler(t):
    a = math.radians(360 * t)
    pin = 20 * math.cos(a), 20 * math.sin(a)                 # end of the crank, 20 from its axle at (0, 0)
    joint = meet(pin, 80, (100, 0), 60)                      # 80 from there, 60 from the rocker's axle
    angle = math.degrees(math.atan2(joint[1] - pin[1], joint[0] - pin[0]))
    return then(spin("z", angle), slide(pin[0], pin[1]))     # link drawn along +X with its first hole at the origin
```

`meet` stops with a message when the links are too short for the movement. `side=-1` gives the other of the two solutions. Use the same side all the way through.

## Reading the check

| Message | Usual cause |
|---|---|
| `come apart at position ...` | The two groups move about different points, or a link has the wrong length |
| `gears slip` | Ratio, direction or `through` point does not match the gears. For a worm, try the other direction first |
| `Tooth on tooth: turn all of ...` | Add that angle to the movement of the named group: `spin("z", 7.5 + ...)` |
| `turns up to ... degrees from one position to the next` | Save more positions with `steps` |
| `an axle turns ... inside a cross-shaped hole` | The axle and that part must be in the same group, or the hole must be round |
| `cuts ... LDU into`, at rest | A part is in the wrong place, often by 10. Or gear teeth meet |
| `cuts ... LDU into`, at a position | Something is in the way of the movement. Move it, or stop the movement earlier |
| `nothing found that joins this to the rest` | The part floats, or it is a chain, track or panel whose joints the tools do not know. Look at it |
| `This axle can slide out` | Add a bush, or use an axle with a stop |
| `no joint or gear leads to it from` | The input does not reach this group. Look for the missing gear, pin or link |

"To fix" must be empty. Read every line under "Look at" and decide. Some are fine, such as a pin with a free end. Joints that open on purpose and overlaps that are right can be declared in `m.save()` with `separates` and `accept`.
