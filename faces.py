# Robot dog eyes for a 128x64 I2C OLED (SDA = GP4, SCL = GP5)
#
#   import faces
#   faces.run()          # loop through every face
#   faces.show('happy')  # show one face

from machine import Pin, I2C
from time import sleep_ms
from array import array
import framebuf

ADDR = 0x3C
COL_OFFSET = 0   # set to 2 if the picture is shifted sideways (SH1106 displays)

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
buf = bytearray(1024)
fb = framebuf.FrameBuffer(buf, 128, 64, framebuf.MONO_VLSB)
LX, RX, EY = 34, 94, 32   # eye centers


def cmd(*values):
    for v in values:
        i2c.writeto(ADDR, bytes((0x80, v)))


def start():
    cmd(0xAE, 0xD5, 0x80, 0xA8, 0x3F, 0xD3, 0x00, 0x40, 0x8D, 0x14,
        0x20, 0x02, 0xA1, 0xC8, 0xDA, 0x12, 0x81, 0xCF, 0xD9, 0xF1,
        0xDB, 0x40, 0xA4, 0xA6)
    fb.fill(0)
    update()
    cmd(0xAF)


def update():
    for page in range(8):
        cmd(0xB0 | page, COL_OFFSET & 15, 0x10 | (COL_OFFSET >> 4))
        i2c.writeto(ADDR, b'\x40' + buf[page * 128:(page + 1) * 128])


def box(x, y, w, h, r=10):
    """Filled rounded box centered on x, y."""
    r = min(r, w // 2, h // 2)
    l, t = x - w // 2, y - h // 2
    if h <= 6:
        fb.fill_rect(l, t, w, h, 1)
        return
    fb.fill_rect(l + r, t, w - 2 * r, h, 1)
    fb.fill_rect(l, t + r, w, h - 2 * r, 1)
    for cx in (l + r, l + w - r - 1):
        for cy in (t + r, t + h - r - 1):
            fb.ellipse(cx, cy, r, r, 1, True)


def cut(*points):
    fb.poly(0, 0, array('h', points), 0, True)


def normal(look=0, h=40):
    box(LX + look, EY, 38, h)
    box(RX + look, EY, 38, h)


def blink():
    normal(0, 4)


def happy(dy=0):
    for x in (LX, RX):
        box(x, EY + dy, 40, 38, 16)
        fb.ellipse(x, EY + 18 + dy, 24, 20, 0, True)


def heart(x, y, s):
    r = s // 2
    fb.ellipse(x - r, y - r // 2, r, r, 1, True)
    fb.ellipse(x + r, y - r // 2, r, r, 1, True)
    fb.poly(0, 0, array('h', [x - s, y, x + s, y, x, y + s]), 1, True)
    fb.fill_rect(x - r, y - r // 2, 2 * r, r, 1)


def love(size=20):
    heart(LX, EY, size)
    heart(RX, EY, size)


def angry(dx=0):
    normal(dx)
    cut(LX - 22 + dx, 8, LX + 22 + dx, 8, LX + 22 + dx, 32, LX - 22 + dx, 12)
    cut(RX - 22 + dx, 8, RX + 22 + dx, 8, RX + 22 + dx, 12, RX - 22 + dx, 32)


def sad():
    normal()
    cut(LX - 22, 8, LX + 22, 8, LX + 22, 12, LX - 22, 32)
    cut(RX - 22, 8, RX + 22, 8, RX + 22, 32, RX - 22, 12)


def surprised():
    box(LX, EY, 46, 56, 22)
    box(RX, EY, 46, 56, 22)


def sleepy(h=12):
    for x in (LX, RX):
        box(x, EY + 20 - h // 2, 38, h, 5)


FACES = {'normal': normal, 'blink': blink, 'happy': happy, 'love': love,
         'angry': angry, 'sad': sad, 'surprised': surprised, 'sleepy': sleepy}


def show(name, *args, ms=0):
    fb.fill(0)
    FACES[name](*args)
    update()
    sleep_ms(ms)


def do_blink(look=0):
    for h in (26, 12, 4, 12, 26, 40):
        show('normal', look, h, ms=15)


def cycle():
    show('normal', ms=1000)
    do_blink()
    for look in (-4, -8, -12):
        show('normal', look, ms=10)
    sleep_ms(600)
    for look in (-6, 0, 6, 12):
        show('normal', look, ms=10)
    sleep_ms(600)
    show('normal', ms=300)
    do_blink()
    for _ in range(4):
        show('happy', 0, ms=220)
        show('happy', -4, ms=220)
    for _ in range(4):
        show('love', 16, ms=220)
        show('love', 20, ms=220)
    show('surprised', ms=1200)
    for _ in range(4):
        show('angry', -2, ms=60)
        show('angry', 2, ms=60)
    show('angry', ms=1200)
    show('sad', ms=1500)
    for h in (34, 28, 22, 16, 10, 6):
        show('sleepy', h, ms=180)
    sleep_ms(1200)


def run():
    while True:
        cycle()


start()
