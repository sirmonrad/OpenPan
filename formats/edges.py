"""Estimate geometric mask shadow at the film plane. No CAD dependencies."""
import csv
from pathlib import Path

Z = 5.1
THICK = .25
PUPIL = 50


def tip(pupil=PUPIL):
    if pupil <= Z+THICK/2:
        raise ValueError("Pupil must lie ahead of mask")
    return 18*(1-(Z-THICK/2)/pupil)


def projection(distance, diameter, edge=tip()):
    z = Z-THICK/2
    if distance <= Z+THICK/2 or diameter <= 0 or edge <= diameter/2:
        raise ValueError("Check pupil geometry")
    width = 2*edge*distance/(distance-z)
    blur = diameter*z/(distance-z)
    return width, blur, width-blur, width+blur


if __name__ == "__main__":
    with Path(__file__).with_name("shadow.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["exit_distance_mm","exit_diameter_mm","midpoint_width_mm",
                         "edge_transition_mm","fully_lit_mm","outer_extent_mm"])
        for d in (40, 50, 60, 70):
            for diameter in (4, 8, 12):
                writer.writerow([d, diameter]+[round(x,4) for x in projection(d, diameter)])
