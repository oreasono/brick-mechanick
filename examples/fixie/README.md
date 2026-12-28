# Fixed-gear bicycle

![Fixed-gear bicycle, right side](images/cover.webp)

A hand-cranked model with 106 parts, about 224 mm long, 80 mm wide and 131 mm high. A 24-tooth gear drives a 16-tooth gear through a 30-link chain. There is no freewheel, so the pedals and the rear wheel always turn together.

| You turn | Crank | Rear wheel | Chain |
|---|---:|---:|---:|
| The crank, one full turn | 360° | 540° | 12 links |
| The rear wheel, one full turn | 240° | 360° | 8 links |

Both work forwards and backwards.

## Files

| File | What it is |
|---|---|
| [viewer.html](viewer.html) | Turn the crank or the wheel, or step through the build. Download it and open it in a browser. In Chinese |
| [manual.zh-CN.html](manual.zh-CN.html) | Building instructions in 14 steps. In Chinese |
| [model.mpd](model.mpd) | Editable LDraw model |
| [parts.csv](parts.csv) | Parts list: 27 part numbers, 106 pieces |
| [steps.csv](steps.csv) | Parts for each step |
| [images/](images/) | Views from the side, front, back, top and below, and a close-up of the chain |
| [checks/](checks/) | Check results. The model file has since gained author and licence lines, nothing else |

## Check results

| Check | Result |
|---|---|
| Motion | Passed at 1,924 positions, forwards and backwards |
| Collisions | No overlap above the limit at the positions checked |
| Standing on its own | Not passed. The simulation reads the 30 chain links as loose parts |
| Real build | Not built yet |

The chain has only about 0.1 mm of side clearance to the right crank and to the right rear stay. Check those two places first when you build.

## Credits

Part shapes come from the [LDraw Parts Library](https://library.ldraw.org/). Their authors and licences are listed in [CREDITS.txt](CREDITS.txt). The model, pictures and manual are by [oreasono](https://github.com/oreasono), under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
