# Ordering

`parts.csv` lists each LDraw part number, name, colour and quantity. Check what [UniMake](https://studio.unimake.ai) or another supplier can deliver before placing an order.

## Compare with the factory catalogue

```bash
python3 scripts/order.py work/toll-gate
```

It needs the user's UniMake key in `UNIMAKE_MCP_KEY`. If your app is connected to UniMake's MCP server, no key is needed: save the catalogue pages as the script's first lines describe and pass them with `--pages`.

| Status in `order.csv` | What to do |
|---|---|
| `match` | The part and colour are listed. Check the order quantity and price with the supplier |
| `other_colour` | Suggest one of the listed colours, or keep the colour and buy these parts elsewhere. Show the user what changes |
| `not_listed` | Look for another part that does the same job, change the design, or list it to buy elsewhere |
| `printed` | Check the STL and arrange printing separately unless the supplier explicitly includes it |

### Count parts irrespective of colour

```bash
python3 scripts/order.py work/toll-gate --ignore-colour
```

This changes the summary only. It counts a piece if its number or a catalogue alias is listed in any colour. It also counts distinct design numbers. For example, if four red beams and five blue beams share a number and one gear is missing, coverage is 9/10 pieces and 1/2 numbers. Printed parts are reported separately and excluded from both denominators.

The CSV keeps the original colours and statuses. No colour or part is changed. A high percentage does not guarantee a working model or a quote. Check the missing numbers first, especially gears, wheels and electronics. For multiple models, add the piece counts before dividing and count each design number once across the combined list.

If a local tool already has a parts list, reuse the same comparison. Pass complete catalogue pages in order. The keys in `bom` are pairs of design number and colour. Each value is the quantity required.

```python
# With the scripts folder on the Python path
import order

bom = {("32524", 4): 4, ("32524", 1): 5, ("3647", 0): 1}
rows = order.compare(bom, order.catalogue(pages))
counts = order.coverage(rows)
```

Only catalogue numbers and the aliases supplied by the catalogue count. Check other possible equivalents separately.

After swapping a part, run the full check again. Another part is a design change.

### Reuse parts from an earlier build

When dismantling an earlier build, call `order.inventory_delta(old.bom(), new.bom())` on the two models. It returns three quantity maps keyed by exact part number and colour. `reuse_max` counts pieces available from the old build, `additional` counts pieces still needed, and `unused` counts pieces left over. Use this for standard parts. Check any custom prints separately. The comparison runs offline and always respects the original colours.

## Place the order

1. Give the user the model, `order.csv` and the STL files. If you are connected to UniMake and the user agrees, upload them there.
2. The user looks at parts, price and delivery on UniMake, confirms and pays. Do not do this for them.

List motors, hubs, batteries and cables with their exact part numbers. Mark which are already in the model and which need separate sourcing to avoid buying them twice.
