# 88006 + 88008 on C + 88010. Raise all four wheels first.
# Straighten the front wheels BEFORE arming. Never start at the MPD's +9 deg.
from pybricks.hubs import MoveHub
from pybricks.pupdevices import Motor, Remote
from pybricks.parameters import Port, Direction, Button, Stop, Color
from pybricks.tools import StopWatch, wait

L, R = Port.A, Port.B         # Check physical sides with the wheels raised.
SIGN = 1                      # Flip if RIGHT_PLUS steers to the left.
MODE = 2                      # 0 single outputs, 1 bench, 2 supervised floor.
SPEED = (60, 90, 210)[MODE]    # degrees/second
LIMIT = (400, 1600, 3200)[MODE]  # brake, then require stable all-key release
TURN = (6, 15, 12)[MODE]      # motor degrees, front wheels follow at 3/5
hub = MoveHub()
left = Motor(L, Direction.COUNTERCLOCKWISE)
right = Motor(R, Direction.CLOCKWISE)
steer = Motor(Port.C, profile=5)  # Pybricks 4.1.1, verify response unloaded.
clock = StopWatch()

def brake():
    left.brake()
    right.brake()
    steer.brake()

def test():
    brake()
    hub.light.on(Color.RED)
    remote = Remote(timeout=20000)
    hub.light.on(Color.YELLOW)
    # Unpressed, then both red keys alone, then full release.
    state = 0
    pairing = True
    while True:
        k = remote.buttons.pressed()
        if Button.CENTER in k:
            if not pairing:
                return
            wait(35)
            continue
        pairing = False
        if not k:
            if state == 2:
                break
            state = 1
        elif state and len(k) == 2 and Button.LEFT in k and Button.RIGHT in k:
            state = 2
        elif state == 2:
            if len(k) != 1 or not (Button.LEFT in k or Button.RIGHT in k):
                state = 0
        wait(35)
    steer.reset_angle(0)
    hub.light.on(Color.GREEN)
    angle = 0
    down = False
    locked = 0
    prev = 0
    changed = clock.time()
    moving = changed
    la, ra = left.angle(), right.angle()
    while True:
        k = remote.buttons.pressed()
        if Button.CENTER in k or Button.LEFT in k or Button.RIGHT in k:
            break
        if (Button.LEFT_PLUS in k and Button.LEFT_MINUS in k) or (
            Button.RIGHT_PLUS in k and Button.RIGHT_MINUS in k):
            break
        if steer.stalled() or left.stalled() or right.stalled():
            break
        now = clock.time()
        actual = steer.angle()
        if abs(actual) >= 16:
            break
        if locked:
            locked = 1 if k else locked + 1
            if locked >= 8:
                locked = 0
                down = False
                changed = now
                if MODE == 2:
                    prev = 0
                    angle = None
                else:
                    angle = 0
                    steer.run_target(45, 0, then=Stop.HOLD, wait=False)
                hub.light.on(Color.GREEN)
            wait(40)
            continue
        if angle is not None and now-changed > 850 and abs(actual-angle) > 4:
            break
        if not k:
            down = False
        elif not down:
            down = True
            start = now
        elif now - start >= LIMIT:
            brake()
            hub.light.on(Color.YELLOW)
            locked = 1
            wait(40)
            continue
        turn = (Button.RIGHT_PLUS in k) - (Button.RIGHT_MINUS in k)
        go = (Button.LEFT_PLUS in k) - (Button.LEFT_MINUS in k)
        if MODE == 0 and len(k) > 1:
            break
        target = -TURN * SIGN * turn
        rolling = True
        if MODE == 2:
            l, r = left.angle(), right.angle()
            rolling = go != 0 and go == prev and min((l-la)*go, (r-ra)*go) >= 2
            if not go or go != prev or rolling:
                moving = now
            elif now-moving > 450:
                break
            la, ra, prev = l, r, go
            if not rolling:
                steer.brake()
                angle = None
        if rolling and target != angle:
            angle = target
            changed = now
            steer.run_target(45, target, then=Stop.HOLD, wait=False)
        if MODE == 0 and go:
            active, idle = (left, right) if go > 0 else (right, left)
            idle.brake()
            active.run_time(SPEED, 180, then=Stop.BRAKE, wait=False)
        elif go:
            speed = SPEED if rolling else 90
            if MODE == 2:
                # Integer rounding on each side, using the measured angle.
                dif = ((-SIGN * actual * 8 + 7) // 15) if rolling else 0
            else:
                dif = ((speed * 37 + 500) // 1000) * turn
            left.run_time(go * (speed + dif), 180, then=Stop.BRAKE, wait=False)
            right.run_time(go * (speed - dif), 180, then=Stop.BRAKE, wait=False)
        else:
            left.brake()
            right.brake()
        wait(40)

try:
    test()
finally:
    brake()
    hub.light.on(Color.RED)
