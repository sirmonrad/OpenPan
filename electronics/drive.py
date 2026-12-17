"""Optional scrap-film trial. No auto-start or reverse command."""
from meter import Meter, sample


class Ramp:
    def __init__(self):
        self.progress = 0
        self.since = 0
        self.elapsed = 0

    def duty(self, mm, dt, held, closed, healthy):
        if not (held and closed and healthy):
            raise ValueError("Interlock open")
        self.elapsed += dt
        self.since += dt
        if mm >= self.progress + .25:
            self.progress = mm
            self.since = 0
        if self.since > 300 or self.elapsed > 8000:
            raise ValueError("Stall or timeout")
        if mm >= 66.5:
            return 0
        return 18 if mm >= 60 else 35


def trial(enabled=False):
    if not enabled:
        raise ValueError("Drive disabled")
    from machine import Pin, PWM, I2C
    from time import ticks_ms, ticks_diff, sleep_ms
    enable = Pin(19, Pin.OUT, value=0)
    pwm = PWM(Pin(18), freq=20000, duty_u16=0)
    try:
        hold = Pin(15, Pin.IN, Pin.PULL_UP)
        door = Pin(16, Pin.IN, Pin.PULL_UP)
        fault = Pin(17, Pin.IN, Pin.PULL_UP)
        bus = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
        if not hold.value():
            raise ValueError("Release switch first")
        print("Press within five seconds and hold for one trial")
        start = ticks_ms()
        while hold.value():
            if ticks_diff(ticks_ms(), start) > 5000:
                raise ValueError("Arm timed out")
            sleep_ms(5)
        meter = Meter(sample(bus))
        ramp = Ramp()
        previous = ticks_ms()
        if door.value() or hold.value():
            raise ValueError("Check interlocks")
        enable.on()
        sleep_ms(3)
        while True:
            angle = sample(bus)
            now = ticks_ms()
            dt = ticks_diff(now, previous)
            previous = now
            mm = meter.update(angle, dt)
            duty = ramp.duty(mm, dt, not hold.value(), not door.value(), fault.value())
            if not duty:
                break
            pwm.duty_u16(65535*duty//100)
            sleep_ms(5)
    finally:
        enable.off()
        pwm.deinit()
        Pin(18, Pin.OUT, value=0)
    # Observe coasting after sleep. Out-of-window readings invalidate the trial.
    for _ in range(50):
        sleep_ms(5)
        angle = sample(bus)
        now = ticks_ms()
        mm = meter.update(angle, ticks_diff(now, previous))
        previous = now
    return mm
