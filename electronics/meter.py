"""Portable AS5600 film travel estimator. One winding operation per reset."""


def sample(bus):
    status, hi, lo = bus.readfrom_mem(0x36, 0x0B, 3)
    if status & 0x38 != 0x20:
        raise ValueError("Check magnet strength and centring")
    return ((hi & 15) << 8) | lo


class Meter:
    def __init__(self, angle, direction=1, pitch=33.5):
        if direction not in (-1, 1) or not 0 < pitch < 100:
            raise ValueError("Check calibration")
        self.last = angle
        self.direction = direction
        self.pitch = pitch
        self.count = 0

    def update(self, angle, elapsed_ms):
        delta = (angle - self.last + 2048) % 4096 - 2048
        if not 0 <= elapsed_ms <= 40 or abs(delta) > 1024:
            raise ValueError("Lost motion reference")
        self.last = angle
        self.count += delta * self.direction
        mm = self.count * self.pitch / 4096
        if mm < -0.5:
            raise ValueError("Wrong direction or rewind")
        if mm > 67.5:
            raise ValueError("Overshoot")
        return mm
