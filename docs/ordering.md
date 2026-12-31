# Ordering

`parts.csv` has the LDraw part number, name, colour and quantity of every part. With it the user can order from UniMake or from any brick supplier they trust. [UniMake](https://studio.unimake.ai) makes the bricks and custom 3D prints together and sends them in one package. If it does not have some of the parts or prints, [split the order](#split-the-order).

## Compare with the factory catalogue

```bash
python3 scripts/order.py work/toll-gate                   # the colour has to match
python3 scripts/order.py work/toll-gate --ignore-colour   # the right part in any colour counts
```

It needs the user's UniMake key in `UNIMAKE_MCP_KEY`. If your app is connected to UniMake's MCP server, no key is needed: save the catalogue pages as the script's first lines describe and pass them with `--pages`.

**Does the colour have to match?** The user can say so. If they have not, choose from what they want and tell them which way you checked:

- **Match the colour** when the look counts: a copy of a real vehicle, a display piece, a gift.
- **Ignore the colour** when the mechanism counts: a first test build, parts hidden inside, or finding out early whether a design can be ordered at all.

The switch changes the summary. `order.csv` is the same either way, so you can change your mind without asking UniMake again.

| Status in `order.csv` | What to do |
|---|---|
| `match` | Order it |
| `other_colour` | If any colour will do, pick one of those listed. If not, order these parts elsewhere. Show the user what changes |
| `not_listed` | Look for another part that does the same job, change the design, or order it elsewhere |
| `printed` | Goes in with its STL file |

After swapping a part, run the full check again. Another part is a design change.

With `--ignore-colour` the summary counts pieces and part numbers. Four red beams and five blue ones with the same number, plus a gear that is not listed, give 9 of 10 pieces and 1 of 2 numbers. 3D-printed parts are counted on their own. Look at the missing numbers first: one gear can matter more than twenty pins.

## Split the order

Some parts and prints may not be available from UniMake. Offer the user both ways:

- **Several orders.** What UniMake has goes in one order, the rest to another brick supplier or 3D printing service. Give each its own list, with the STL files where the prints go.
- **Only part of it.** Order what is available, or one mechanism to try first, and leave the rest for later.

Say which parts are missing from each order, and whether the machine can be built or moved without them.

## Place the order

1. Give the user the model, `order.csv` and the STL files. If you are connected to UniMake and the user agrees, upload them there.
2. The user looks at parts, price and delivery on UniMake, confirms and pays. Do not do this for them.

List motors, hubs, batteries and cables with their exact part numbers. Mark the ones that are already in the model, so that nothing is bought twice.

## Use it from another script

With the `scripts` folder on the Python path. The keys are pairs of part number and colour, the values are quantities.

```python
import order

bom = {("32524", 4): 4, ("32524", 1): 5, ("3647", 0): 1}
rows = order.compare(bom, order.catalogue(pages))   # every page of the catalogue, in any order
print(order.summary(rows, ignore_colour=True))
counts = order.coverage(rows)                       # the same numbers as a dictionary
```

For several models, add up the pieces before dividing, and count each part number once.

`order.inventory_delta(old.bom(), new.bom())` compares two models when an earlier build is taken apart for a new one. `reuse_max` is what the old build provides, `additional` what is still needed, `unused` what is left over. Number and colour both have to match. Compare 3D-printed parts yourself: the same name can be a different shape.
