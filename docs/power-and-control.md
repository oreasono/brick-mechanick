# Motors, wiring and control

First finish the machine so that it works by hand. Then replace the hand with a motor, and keep the handle if there is room.

## Choose the parts

Find motors, battery boxes and hubs with `python3 scripts/part.py --find electric ...`. Take voltage, current, torque and speed from a data sheet or a measurement, and note where the number comes from. Never invent one. If a number is missing, tell the user.

- **Torque:** work back from the load. Force times lever arm, divided by the gear ratio, divided by about 0.7 for each gear stage, or 0.3 for a worm gear. Aim for less than half of what the motor gives at its working speed. The stall torque is not a working torque.
- **Room:** the plug, the bend of the cable, and a way to take the batteries out.
- **Overload:** a clutch gear, a belt or a soft stop where a motor can run against an end.

Mark the driven group in `design.py`: `inputs={"front axle": "motor"}`.

## Check the wiring

Describe each device in `wiring.json` next to the model. The first lines of [scripts/power.py](../scripts/power.py) show the format. Then:

```bash
python3 scripts/power.py work/tipper
```

It compares plugs, ports, voltage, current for each port and in total, cable lengths and torque. It uses your numbers, so it is as good as your sources.

## Program for a LEGO hub

Programs use [Pybricks](https://docs.pybricks.com) 4.1.1. Write one file, then compile and check it without a hub:

```bash
python3 scripts/hub.py work/tipper/main.py --hub TechnicHub --remote
```

In the environment installed with `--hub`, a local tool can also call `hub.check(path, hub_name, remote=True)` with a Python `Path`. The result includes the bytecode ABI and SHA-256 digests of the exact source and compiled bytes. Keep those with the test run. Inspect both `problems` and `review` before using the program on hardware.

| Hub | Ports | Note |
|---|---|---|
| MoveHub | A and B built in, C and D outside | No decimals: use whole numbers and `//`. No `motor.control` |
| CityHub, EssentialHub | A, B | |
| TechnicHub | A to D | |
| PrimeHub, InventorHub | A to F | |

A hub needs the Pybricks firmware before it can run the program. Installing it replaces the original firmware, so leave that to the user, with the [official guide](https://pybricks.com/learn/getting-started/install-pybricks/).

## Remote control

A vehicle must not surprise anyone:

- Nothing moves when it is switched on, paired or connected again. It waits until all buttons are released.
- It moves while a button is held and stops when it is released.
- It stops before it changes direction.
- It stops when the connection is lost. Put `hub.system.set_stop_button()` or a button on the hub to use as an emergency stop.
- Steering finds its middle before the first drive and stays inside its end stops.

Test the program's logic without a hub: run it against small stand-ins for the hub, motors and remote that offer only what Pybricks really has. Go through start, press, release, reverse, both buttons at once and a lost connection. Write what the wheels and the vehicle do to `drive.json` and check it:

```bash
python3 scripts/drive.py work/buggy/drive.json
```

[examples/cybertruck-rc](../examples/cybertruck-rc/README.md) has a complete program, port test and wiring.

## First test with real parts

Tell the user: wheels off the ground, one port at a time at low speed, check direction, then release, reverse and lost connection. After that a short run on the floor. Write down speed, distance, load and what gets warm.
