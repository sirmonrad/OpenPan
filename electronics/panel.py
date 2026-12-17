"""MicroPython I2C1 operator controls. Call only when stationary."""
import framebuf
from machine import Pin, I2C
from time import sleep_ms
from exposure import ISO, APERTURES, EC, recommend

GAIN = 1.0


class Panel:
    def __init__(self):
        self.bus = I2C(1, sda=Pin(6), scl=Pin(7), freq=100000)
        self.keys = [Pin(i, Pin.IN, Pin.PULL_UP) for i in (10, 11, 12)]
        self.indices = [0, 0, 0]
        self.down = [False]*3
        self.buffer = bytearray(1025)
        self.buffer[0] = 0x40
        self.screen = framebuf.FrameBuffer(memoryview(self.buffer)[1:], 128, 64, framebuf.MONO_VLSB)
        self.bus.writeto(0x3c, b'\x00\xae\xd5\x80\xa8?\xd3\x00@\x8d\x14 \x00\xa1\xc8\xda\x12\x81\x7f\xd9\xf1\xdb@\xa4\xa6\xaf')
        self.bus.writeto(0x23, b'\x01')
        self.bus.writeto(0x23, b'\x10')
        sleep_ms(190)

    def show(self, lines):
        self.screen.fill(0)
        for i, line in enumerate(lines):
            self.screen.text(line, 0, i*12, 1)
        self.bus.writeto(0x3c, b'\x00\x21\x00\x7f\x22\x00\x07')
        self.bus.writeto(0x3c, self.buffer)

    def refresh(self):
        settings = []
        for i, options in enumerate((ISO, APERTURES, EC)):
            pressed = not self.keys[i].value()
            if pressed and not self.down[i]:
                self.indices[i] = (self.indices[i]+1) % len(options)
            self.down[i] = pressed
            settings.append(options[self.indices[i]])
        iso, f, ec = settings
        hi, lo = self.bus.readfrom(0x23, 2)
        lines = ["INCIDENT  ISO%d" % iso, "f/%s EC%+.1f" % (f, ec)]
        try:
            lux, speed, error = recommend(hi*256+lo, iso, f, ec, GAIN)
            lines += ["%d lx" % lux, "1/%ds  %+.1fEV" % (speed, error),
                      "OUT OF RANGE" if abs(error) > .55 else "SET MANUALLY"]
        except ValueError:
            lines += ["CHECK LIGHT"]
        self.show(lines)
