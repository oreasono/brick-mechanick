# From idea to model

## Follow a reference

When the machine should look like something real, find the exact model and year first. Look at several photos from different sides, and a drawing with dimensions if there is one. Then write down:

- length, width and height, and the two or three proportions people notice,
- the outline from the side, front and top,
- the features that must be there, and those you will leave out.

Choose a scale from one part that is hard to change, such as the wheel diameter. 1 LDU is 0.4 mm, one stud is 8 mm.

Compare from the same side as the photo, and correct the largest difference first:

```bash
python3 scripts/viewer.py work/digger --angle 35 10
```

The user's photos stay with the user: do not put them into the repository or a finished file unless asked.

## Structure

1. **Draw the load path.** From the load through the bearings to the ground. Parts that carry nothing, hold nothing in place and are not seen can go.
2. **Keep it hollow.** Two long beams with a few cross-pieces, or ready frames such as 64179 and 64178, are stiffer and use fewer parts than a filled block.
3. **Two points stop twisting.** One pin is a hinge. Anything that must not turn needs two pins, or one axle in a cross hole.
4. **Support each axle twice.** Two round holes as far apart as possible, with the gear between them or close to one.
5. **Do not turn a load with studs.** Bricks held only by studs on a turning part twist off. Clamp them above and below, or let a beam or a brick with a cross hole such as 32064a take the turning force.
6. **Stop each axle from sliding.** A bush, a gear or an axle with a stop on both sides of a bearing.
7. **Leave room.** The whole path of each moving group, fingers at the handle, tools for assembly, batteries that come out.

## Fewer parts

`check.py` lists places where one longer part could replace several. Other savings, in this order: remove filling, use one large plate or panel for several small ones, and join levels with one beam. Do not save the bush that keeps an axle in place, the second pin, or a detail people recognise the machine by.

Compare with an earlier version:

```bash
python3 scripts/check.py work/digger --before work/digger-v1
```

## With or without 3D-printed parts

Decide early, because it changes the frame.

- **Without:** everything is standard. The user can buy it anywhere and take it apart again. This is the default.
- **With:** for a shape or function bricks do not give, such as a curved shell, an odd angle or an adapter to another product. See [printed-parts.md](printed-parts.md).
- **Both:** if the user wants to compare, keep two folders, such as `work/digger` and `work/digger-printed`. Each must stand and move on its own.

## Building steps

Call `m.step("...")` in `design.py` in the order a person would build. Each step becomes one page of the manual.

- Up to about eight parts in a step, all visible from one side or the other.
- A step can hold parts of several groups. The manual shows the machine at t = 0, so start from a position in which it can be built.
- Moving modules are built on their own, then put in.
- Each step can really be done: nothing is already in the way, and pins go in from a side that is still open.
- Titles say what is happening: "Slide in the crank and close it with a bush".

## Larger machines

Give each module its own `design.py` with its own checks. Put them together in one last file with `m.use(here / "arm", at=(0, -120, 0), name="arm")`. Check each module, then the whole. The full check of a machine with a thousand parts takes minutes, so use `--quick` while you work.
