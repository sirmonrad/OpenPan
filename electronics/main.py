"""MicroPython on the original Raspberry Pi Pico. Observe only, no motor."""
from machine import I2C, Pin
from time import ticks_ms, ticks_diff, sleep_ms
from meter import Meter, sample

bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
button = Pin(14, Pin.IN, Pin.PULL_UP)
led = Pin(25, Pin.OUT)
led.off()
meter = None
previous = ticks_ms()
report = previous
print("Idle. Press GP14 to zero at a known frame edge.")
while True:
    if not button.value():
        led.off()
        meter = None
        while not button.value():
            sleep_ms(10)
        sleep_ms(40)
        try:
            meter = Meter(sample(bus), direction=1, pitch=33.5)
            previous = ticks_ms()
        except (OSError, ValueError) as error:
            print("Cannot arm", error)
    if meter is not None:
        try:
            angle = sample(bus)
            now = ticks_ms()
            mm = meter.update(angle, ticks_diff(now, previous))
            previous = now
            led.value(mm >= 66.5)
            if ticks_diff(now, report) >= 100:
                print("mm", round(mm, 3), "remaining", round(67-mm, 3))
                report = now
        except (OSError, ValueError) as error:
            led.off()
            meter = None
            print("Stop. Check physical reference before reset.", error)
    sleep_ms(5)
