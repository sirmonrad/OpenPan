"""Flat incident receptor approximation. No shutter actuation."""
from math import log

ISO = (100, 125, 160, 200, 250, 320, 400, 500, 640, 800, 1600, 3200, 25, 50)
APERTURES = (6.3, 8, 11, 16, 22, 32)
EC = (0, .5, 1, 1.5, 2, -2, -1.5, -1, -.5)
SPEEDS = (1, 2, 4, 8, 15, 30, 60, 125, 250, 500)


def recommend(raw, iso, aperture, ec=0, gain=1):
    if not 0 < raw < 65535 or min(iso, aperture, gain) <= 0:
        raise ValueError("Check range")
    lux = raw * gain / 1.2
    ideal = lux * iso / (250 * aperture**2 * 2**ec)
    stop = min(SPEEDS, key=lambda n: abs(log(n/ideal)))
    return lux, stop, log(ideal/stop)/log(2)
