# Viewer, manual, pictures and video

Everything is made from `model.mpd` and `motion.json`. Run the full check first, then make these, so that they show the design that was checked.

```bash
python3 scripts/viewer.py work/toll-gate                          # viewer.html
python3 scripts/viewer.py work/toll-gate --pictures               # cover, front, side, back, top, inside, moved
python3 scripts/viewer.py work/toll-gate --only crank --pictures  # the same for one group
python3 scripts/viewer.py work/toll-gate --angle 35 10 --at 0.5   # one picture, half-way through the movement
python3 scripts/viewer.py work/toll-gate --video --orbit 15       # motion.mp4 and preview.gif
python3 scripts/viewer.py work/toll-gate --manual en ja           # manual.en.html, manual.ja.html
```

Open the results and look at them before you hand them over.

- **Viewer:** one HTML file. It works without a connection, in seven languages, on a phone too. Give this first.
- **Manual:** one page for each `m.step()`, with the parts to add and views from two sides. It chooses the side that shows the new parts best, and says so when they are hidden from everywhere. The browser prints it or saves it as PDF. Languages: English, Simplified Chinese, Japanese, Korean, German, French and Spanish.
- **Translating step titles:** write `texts.ja.json` next to the model with `{"original title": "translation"}`, for the design's name as well.
- **Video:** one full movement. A machine that goes there and back rests briefly at each end. `--seconds` sets the length.

## Ray-traced pictures

`render.py` shows the same design with soft light and real shadows. Use it for the few pictures and the clip that people will look at closely, after the quick ones look right.

```bash
python3 scripts/render.py work/toll-gate                      # images/render.png
python3 scripts/render.py work/toll-gate --angle 60 15 --at 1 # another side, at the far end of the movement
python3 scripts/render.py work/toll-gate --video --orbit 15   # render.mp4
```

It needs `./setup.sh --render`. On a Mac's graphics chip a picture takes seconds and a six-second video a few minutes. On a processor alone both take much longer: try `--quality 32` and a smaller `--size` first.

## Longer films

If the user wants a longer film, take several clips with `--only` and `--orbit` and join them with FFmpeg. Show the whole machine first and last. Use only music the user has the rights to.
