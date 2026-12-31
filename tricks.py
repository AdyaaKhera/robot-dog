# Robot dog tricks. Needs walk.py on the Pico; faces.py is optional.
#
#   import tricks
#   tricks.do('sit')       # one trick
#   tricks.show_off()      # all of them
#
# Tricks: sit bow paw wiggle dance nap spin circle

from time import sleep_ms
import walk

try:
    import faces
except (ImportError, OSError):
    faces = None            # no faces.py or no screen: do the tricks anyway

REACH = 30                  # biggest lean in degrees; lower it if the dog falls
pos = [0, 0, 0, 0]          # where each leg is now: fl, fr, bl, br


def face(name):
    if faces:
        try:
            faces.show(name)
        except OSError:
            pass


def pose(fl, fr, bl, br, ms=500):
    """Glide all four legs to new positions. + is toward the front."""
    start = pos[:]
    target = (fl, fr, bl, br)
    n = max(1, ms // 20)
    for k in range(1, n + 1):
        for i in range(4):
            pos[i] = start[i] + (target[i] - start[i]) * k / n
            walk.leg(i, pos[i])
        sleep_ms(20)


def home(ms=600):
    pose(0, 0, 0, 0, ms)


def sit():
    """Back feet slide back, so the rear drops."""
    face('happy')
    pose(0, 0, -REACH, -REACH, 800)
    sleep_ms(1500)


def bow():
    """Front feet slide forward, so the nose drops."""
    face('happy')
    pose(REACH, REACH, 0, 0, 800)
    sleep_ms(1000)


def paw():
    """Sit, then wave the front-right leg."""
    sit()
    face('love')
    for _ in range(3):
        pose(0, REACH, -REACH, -REACH, 300)
        pose(0, 10, -REACH, -REACH, 300)


def wiggle(times=4):
    """Left and right legs swing opposite ways, so the body twists."""
    face('happy')
    for _ in range(times):
        pose(10, -10, 10, -10, 250)
        pose(-10, 10, -10, 10, 250)


def dance():
    """Dip the nose, dip the rear, twist, repeat."""
    for _ in range(2):
        face('happy')
        pose(20, 20, 0, 0, 350)
        pose(0, 0, -20, -20, 350)
        face('love')
        pose(0, 0, 0, 0, 250)
        wiggle(2)


def nap():
    """Feet slide apart, the body sinks, then it wakes up."""
    face('sleepy')
    pose(REACH, REACH, -REACH, -REACH, 1500)
    sleep_ms(2500)
    face('surprised')
    sleep_ms(400)
    home(1000)


def spin(steps=6):
    """Turn on the spot. More steps turn it further."""
    face('surprised')
    walk.go(steps, 1, -1)


def circle(steps=20, way='right'):
    """Walk in a curve: the inside legs take smaller steps."""
    face('happy')
    if way == 'left':
        walk.go(steps, 0.3, 1)
    else:
        walk.go(steps, 1, 0.3)


TRICKS = {'sit': sit, 'bow': bow, 'paw': paw, 'wiggle': wiggle,
          'dance': dance, 'nap': nap, 'spin': spin,
          'circle': circle}


def do(name):
    if name not in TRICKS:
        print('Tricks:', ' '.join(TRICKS))
        return
    home(300)
    try:
        TRICKS[name]()
    finally:
        home()              # stand up again, even after Ctrl+C
        face('normal')


def show_off():
    for name in ('sit', 'paw', 'bow', 'wiggle', 'spin', 'circle',
                 'dance', 'nap'):
        print(name)
        do(name)
        sleep_ms(700)