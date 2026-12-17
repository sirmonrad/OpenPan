"""Paraxial bench targets in mm. Both reference planes at z=0 for this model."""
import csv
from math import atan, degrees, sin, inf
from pathlib import Path

BASE = 56
ARM = 20
FOCAL = 50
EYE_FRAME = 45
OFFSET = 52


def targets(distance, focal=FOCAL):
    if not distance > focal > 0:
        raise ValueError("Object must be beyond the focal plane")
    half = atan(BASE/distance)/2
    extension = focal**2/(distance-focal)
    # Pinhole framing with a thin taking lens. The entrance pupil and
    # finder eye are assumed coplanar for this first approximation.
    scale = EYE_FRAME/(focal+extension)
    return (extension, degrees(half), ARM*sin(half), 65*scale, 36*scale,
            24*scale, -OFFSET*EYE_FRAME/distance)


if __name__ == "__main__":
    with Path(__file__).with_name("targets.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("distance_mm,extension_mm,mirror_delta_deg,lever_travel_mm,wide_mm,standard_mm,height_mm,vertical_shift_mm".split(","))
        for d in (inf, 20000, 10000, 5000, 3000, 2000, 1500, 1200, 1000, 800):
            writer.writerow([d]+[round(value, 6) for value in targets(d)])
