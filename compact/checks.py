"""Measure controls, motion, and ideal framing offsets independently of rendering."""
from camera import HERE, EYE, FRONT, bodywork, moving, finder, axle, box
from optics import targets
import csv


def clear(probe, obstacles):
    for name, part in obstacles.items():
        if not probe.BoundingBox().wrapped.IsOut(part.BoundingBox().wrapped):
            assert probe.intersect(part).Volume() < 1e-5, name


if __name__ == "__main__":
    parts = bodywork()
    optics = finder()
    for x, z, r, h in ((-63,13,10.5,6), (63,13,11.5,7), (45,67/12.566370614,6.7,4)):
        clear(axle(x,z,r,h,31.5+h/2).val(), optics)
    # Pinch zone at the outer edge only. The external encoder is separate.
    for x in (-63,63):
        clear(axle(x,13,14,9,36).val(), optics)
    # Allowances above the index for a small sensor. No off-the-shelf fit assumed.
    clear(box(10,3.3,10,45,37.25,5.33).val(), {**parts,**optics})
    for a in range(0,91,5):
        for name, part in moving(a).items():
            if name.startswith("lever"):
                clear(part,{k:v for k,v in parts.items() if k.startswith("foot")})
    print("Radial probes, encoder allowance and 19 lever positions clear")
    with (HERE/"framing.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["distance_mm","pan_width_mm","standard_width_mm","height_mm",
                         "centre_dx_mm","centre_dy_mm","mirror_deg"])
        span = FRONT-EYE[2]
        for distance in (float("inf"),5000,3000,2000,1500,1000,800):
            extension, angle = targets(distance)[:2]
            scale = span/(50+extension)
            values = [65*scale,36*scale,24*scale,-EYE[0]*span/distance,-EYE[1]*span/distance,angle]
            writer.writerow([distance]+[round(value,4) for value in values])
