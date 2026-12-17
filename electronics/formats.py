"""One exposure at a time. Widths and measured travel are in mm."""


def width(contacts):
    # Contact closed = True. Feed S/P, wind S/P.
    return {(True, False, True, False): 36,
            (False, True, False, True): 65}.get(tuple(contacts))


# Replace with twice the largest measured half-width per mode, including
# partial exposure. Round up across focus and aperture tests.
OUTER = {36: 36, 65: 65}


def pitch(previous, upcoming):
    if previous not in (36, 65) or upcoming not in (36, 65):
        raise ValueError("Both formats must be known")
    for w in (previous, upcoming):
        if not w <= OUTER[w] <= 80:
            raise ValueError("Check measured film extent")
    return (OUTER[previous]+OUTER[upcoming])/2 + 2


class Roll:
    def __init__(self):
        self.state = "FIRST"
        self.last = None
        self.locked = None
        self.target = 0
        self.frames = 0
        self.position = 0
        self.reason = ""

    def fail(self, reason):
        self.state = "FAULT"
        self.reason = reason
        raise ValueError(reason)

    def update(self, selected, position, confirm=False):
        if self.state == "FAULT":
            raise ValueError(self.reason)
        if self.state in ("READY", "WIND") and selected != self.locked:
            self.fail("MASK MOVED")
        if self.state == "WIND":
            travel = position - self.position
            if travel < -.5 or travel > self.target+.5:
                self.fail("TRAVEL ERROR")
            if confirm and travel >= self.target-.5:
                self.state = "READY"
                self.position = position
            return
        if abs(position-self.position) > .15:
            self.fail("FILM MOVED")
        if not confirm or selected not in (36, 65):
            return
        if self.state == "READY":
            self.last = self.locked
            self.frames += 1
            self.state = "SELECT"
            return
        self.locked = selected
        self.position = position
        if self.state == "FIRST":
            self.state = "READY"
        else:
            self.target = pitch(self.last, selected)
            self.state = "WIND"

    def in_window(self, position):
        return self.state == "WIND" and abs(position-self.position-self.target) <= .5
