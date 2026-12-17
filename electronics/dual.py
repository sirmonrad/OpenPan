"""Alternate Pico boot application. Manual winding only."""
from machine import Pin, I2C
from time import sleep_ms, ticks_ms, ticks_diff
from formats import Roll, width, pitch
from meter import sample
from panel import Panel


class Display(Panel):
    # Transfer only one 32-byte OLED chunk per poll to bound encoder latency.
    def show(self, lines):
        self.screen.fill(0)
        for i, line in enumerate(lines):
            self.screen.text(line, 0, i*12, 1)
        self.screen.text(self.guide, 0, 56, 1)
        self.offset = 1

    def send(self):
        if self.offset == 1:
            self.bus.writeto(0x3c, b'\x00\x21\x00\x7f\x22\x00\x07')
        self.bus.writeto(0x3c, b'\x40'+self.buffer[self.offset:self.offset+32])
        self.offset += 32


def run():
    led = Pin(25, Pin.OUT, value=0)
    button = Pin(14, Pin.IN, Pin.PULL_UP)
    switches = [Pin(i, Pin.IN, Pin.PULL_UP) for i in (20, 21, 22, 26)]
    bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
    roll = Roll()
    display = Display()
    display.offset = 1025
    released = False
    last_key = button.value()
    last_mask = None
    angle = sample(bus)
    counts = 0
    now = change = moved = ticks_ms()
    try:
        while True:
            new = sample(bus)
            prev, now = now, ticks_ms()
            delta = (new-angle+2048) % 4096-2048
            if ticks_diff(now, prev) > 40 or abs(delta) > 1024:
                roll.fail("LOST REFERENCE")
            counts += delta
            angle = new
            position = counts*33.5/4096  # enter signed calibrated mm per turn
            selected = width([not pin.value() for pin in switches])
            if selected != last_mask:
                last_mask, moved = selected, now
            key = button.value()
            if key != last_key:
                change, last_key = now, key
            confirm = False
            if ticks_diff(now, change) >= 40:
                if key:
                    released = True
                elif released:
                    released = False
                    confirm = ticks_diff(now, moved) >= 100
            roll.update(selected, position, confirm)
            led.value(roll.in_window(position))
            if display.offset >= 1025:
                display.guide = {36:"36 INNER TABS",65:"65 FULL FRAME"}.get(selected, "CHECK LEVERS")
                if roll.state == "READY":
                    display.refresh()
                elif roll.state == "WIND":
                    display.show(["WIND %.1f mm" % roll.target,
                                  "LEFT %.2f" % (roll.target-position+roll.position),
                                  "STOP AT LED", "GP14 CONFIRM"])
                else:
                    lines = [roll.state, "TAKEN %d" % roll.frames]
                    if selected:
                        if roll.last:
                            lines += ["NEXT %.1f mm" % pitch(roll.last, selected)]
                        lines += ["GP14 LOCK"]
                    display.show(lines)
            display.send()
            sleep_ms(4)
    except (ValueError, OSError) as exc:
        led.off()
        print("STOP", exc)
        display.guide = "CHECK POSITION"
        display.show(["STOP", roll.reason or "SENSOR ERROR"])
        while display.offset < 1025:
            display.send()
        raise
    finally:
        led.off()


if __name__ == "__main__":
    run()
