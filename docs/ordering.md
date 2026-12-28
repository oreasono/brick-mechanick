# Ordering

`parts.csv` has the LDraw part number, name, colour and quantity of every part. With it the user can order from UniMake or from any brick supplier they trust. [UniMake](https://studio.unimake.ai) makes the bricks and custom 3D prints together and sends them in one package.

## Compare with the factory catalogue

```bash
python3 scripts/order.py work/toll-gate
```

It needs the user's UniMake key in `UNIMAKE_MCP_KEY`. If your app is connected to UniMake's MCP server, no key is needed: save the catalogue pages as the script's first lines describe and pass them with `--pages`.

| Status in `order.csv` | What to do |
|---|---|
| `match` | Nothing |
| `other_colour` | Suggest one of the listed colours, or keep the colour and buy these parts elsewhere. Show the user what changes |
| `not_listed` | Look for another part that does the same job, change the design, or list it to buy elsewhere |
| `printed` | Goes in with its STL file |

After swapping a part, run the full check again. Another part is a design change.

## Place the order

1. Give the user the model, `order.csv` and the STL files. If you are connected to UniMake and the user agrees, upload them there.
2. The user looks at parts, price and delivery on UniMake, confirms and pays. Do not do this for them.

Motors, hubs, batteries and cables are listed separately, with their exact part numbers.
