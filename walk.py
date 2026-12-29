# Robot dog walking, one servo per leg
#
#   import walk
#   walk.go(4)             # 4 steps forward
#   walk.go(4, -1, -1)     # backward
#   walk.go(4, 1, -1)      # turn
#   walk.stand()
#   walk.crawl(10)         # smooth crawl for 10 seconds
#   walk.tune()            # set each leg's starting position

from machine import Pin, PWM
from time import sleep_ms, ticks_ms, ticks_diff
import json

# Order: front-left, front-right, back-left, back-right
PINS = (10, 11, 12, 13)
SIGN = [-1, 1, -1, 1]   # flip a leg's sign if it swings the wrong way
TRIM = [0, 0, 0, 0]     # starting positions in degrees; replaced by the saved file
TRIM_FILE = 'trim.json'
MAX_TRIM = 45
NAMES = ('fl', 'fr', 'bl', 'br')
SWING = 10              # degrees each way; lower it if the legs collide
POWER = [1.0, 1.0]      # step size of left, right legs. Veers right: lower the
                        # first number. Veers left: lower the second.

try:
    with open(TRIM_FILE) as f:
        TRIM[:] = json.load(f)
except (OSError, ValueError):
    pass                # nothing saved yet

servos = [PWM(Pin(p)) for p in PINS]
for s in servos:
    s.freq(50)


def leg(i, offset):
    """Degrees from the starting position; positive = foot forward."""
    angle = max(5, min(175, 90 + SIGN[i] * (TRIM[i] + offset)))
    servos[i].duty_ns(int(500_000 + angle / 180 * 2_000_000))


def stand():
    for i in range(4):
        leg(i, 0)
        sleep_ms(80)        # one at a time, to go easy on the batteries


def step(left=1, right=1, slow=1):
    """One step: legs come forward one at a time while three feet hold the
    body, then all four push together, slowly to go easy on the batteries."""
    d = (left, right, left, right)
    size = [SWING * POWER[i % 2] * d[i] for i in range(4)]
    order = (0, 3, 1, 2)
    for i in order:                           # swing each leg forward
        for k in range(-10, 11):
            leg(i, size[i] * k / 10)
            sleep_ms(8 * slow)
        sleep_ms(60 * slow)
    for k in range(SWING - 1, -SWING - 1, -1):  # push back together
        for i in order:
            leg(i, size[i] * k / SWING)
        sleep_ms(35 * slow)


def go(steps=4, left=1, right=1, slow=1):
    for _ in range(steps):
        step(left, right, slow)
    stand()


def crawl_offset(phase):
    """Leg position from -1 to 1: quick step forward, then a long push back."""
    phase %= 1
    if phase < 0.25:
        return -1 + 8 * phase
    return 1 - (phase - 0.25) * 8 / 3


def crawl(seconds=8, left=1, right=1, period=1200):
    """Continuous walk: one leg steps while the other three keep pushing."""
    side = (left * POWER[0], right * POWER[1])
    start = (0.75, 0.25, 0, 0.5)              # back-left, front-left, back-right, front-right
    total = seconds * 1000
    t0 = ticks_ms()
    while True:
        t = ticks_diff(ticks_ms(), t0)
        if t >= total:
            break
        ease = min(1, t / 600, (total - t) / 600)
        for i in range(4):
            leg(i, SWING * ease * side[i % 2] * crawl_offset(t / period + start[i]))
        sleep_ms(15)
    stand()


def set_start(name, degrees):
    """Set a leg's starting position, e.g. set_start('fl', 10)."""
    i = NAMES.index(name)
    TRIM[i] = max(-MAX_TRIM, min(MAX_TRIM, degrees))
    leg(i, 0)


def save():
    with open(TRIM_FILE, 'w') as f:
        json.dump(TRIM, f)


def tune():
    print('Type a leg and a nudge in degrees: fl +5   br -10')
    print('Legs: fl fr bl br.  + is toward the front, - is toward the back.')
    print('Other commands: zero (all to 0), save, quit')
    stand()
    while True:
        print('  '.join('%s %+d' % p for p in zip(NAMES, TRIM)))
        words = input('> ').strip().lower().split()
        if words == ['quit']:
            return
        if words == ['save']:
            save()
            print('Saved')
        elif words == ['zero']:
            for n in NAMES:
                set_start(n, 0)
        else:
            try:
                name, nudge = words
                set_start(name, TRIM[NAMES.index(name)] + int(nudge))
            except ValueError:
                print('Try something like: fl +5')


stand()
