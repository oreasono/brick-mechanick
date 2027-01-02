# 3D-printed parts

Use bricks wherever they can do the job. Beams, pins, axles and gears are stronger and more exact as bought parts. Print what is left: a holder for a motor without pin holes, an adapter between a servo's shaft and an axle, a shape that no brick has.

1. Make the shape with any tool that writes STL, in millimetres, with Z up. Put the origin where the part meets the bricks, for example at the middle of its first hole.
2. Check it: `python3 scripts/stl.py work/crane/prints/hook.stl`
3. Add it in `design.py` and place it like any other part:

```python
m.printed("print-hook", here / "prints/hook.stl")
m.part("hook", "print-hook", 4, at=(0, 60, 0))
```

The STL's X, Y and Z become the model's X, Z and up (-Y), at 2.5 LDU to a millimetre. The part then takes part in the collision check, the pictures and the parts list. The assembly check does not know its holes, so it cannot tell whether a pin fits: check positions and sizes yourself.

## Sizes to start from

| Feature | Nominal | First test print |
|---|---|---|
| Distance between holes or studs | 8.0 mm | 8.0 mm |
| Round hole for a pin or axle | 4.8 mm | 4.9 mm |
| Stud, across and high | 4.8 mm, 1.7 mm | 4.8 mm, 1.7 mm |
| Wall around a hole | 1.5 mm or more | 1.5 mm |

Printers differ. Print a small test piece with one hole, one stud and one snap first, and change the size before printing the part.

## Give the user

The STL, the editable source, and one line for each part: number of pieces, material, which side lies on the print bed, whether it needs supports, what it touches, and what the test piece must show. UniMake prints custom parts and packs them with the bricks: see [ordering.md](ordering.md).
