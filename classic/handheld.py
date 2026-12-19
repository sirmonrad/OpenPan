"""Classic handling mockup. Coordinates in mm, sight looking along +Z."""
import csv
from build import OUT, Design, build, gate, box, cq, check, export
from model import axle

EYE_X, EYE_Z = -12, -18
FRAME_Z = 18
RADIUS, START, END = 46, 54, 124
SCALE = .95
PINS = (-42, 18)


def frame(focal):
    return tuple(n*SCALE*(FRAME_Z-EYE_Z)/focal for n in (65, 24))


def sight(lift=0, focal=50):
    # The limiting edge is the front face. Rear aperture locates the eye.
    y = 54 + lift
    w, h = frame(focal)
    base = box(66, 3, 26, EYE_X, 32.5, 6)
    for x in PINS:
        base = base.cut(axle(x, 6, 1.7, 5, 32))
    hood = box(52, 23, 26, EYE_X, y, 5).edges("|Z").fillet(2)
    hood = hood.cut(box(49, 20, 24, EYE_X, y, 5))
    hood = hood.cut(box(w, h, 3, EYE_X, y, FRAME_Z))
    hood = hood.cut(box(17.2, 7, 4, EYE_X, y, -7))
    # Clear top access for both screw heads.
    for sign in (-1, 1):
        post = box(4, y-44, 18, EYE_X+sign*18, (y+23)/2, 6)
        base = base.union(post)
    return base.union(hood).val()


def body():
    p = Design(gate_screw_y=20.75, gate_pilot=2.05)
    parts = build(p)
    parts["gate"] = gate()
    chassis = cq.Workplane(obj=parts["chassis"])
    for x in PINS:
        chassis = chassis.cut(axle(x, 6, 1.25, 5, 29.5))
    # Adhesive mockup pad on the solid front face. No new film-cavity holes.
    grip = box(32, 60, 16, -64, 0, 37).edges("|Y and >Z").fillet(7)
    grip = grip.edges("|Z").fillet(2)
    for x in range(-72, -55, 2):
        grip = grip.cut(axle(x, 45.3, .7, 54))
    parts["grip"] = grip.val()
    parts["chassis"] = chassis.val()
    return p, parts


def clearance(height, focal, radius=RADIUS):
    # Minimum distance from optical axis to the expanding rectangular cone.
    # X=0 lies inside the field throughout the assumed barrel length.
    slope = 12*SCALE/focal
    assert abs(EYE_X) <= (START-EYE_Z)*32.5*SCALE/focal
    return height-(END-EYE_Z)*slope-radius


def report():
    with (OUT/"finder.csv").open("w",newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["focal_mm","eye_y_mm","frame_w_mm","frame_h_mm",
                         "barrel_margin_mm","distance_from_eye_mm","shift_x_mm","shift_y_mm"])
        for f in (50,47,45):
            for height in (54,84):
                for distance in (1000,2000,5000):
                    ratio = (FRAME_Z-EYE_Z)/distance
                    fields = (*frame(f),clearance(height,f),distance,-EYE_X*ratio,-height*ratio)
                    writer.writerow([f,height,*(round(v,3) for v in fields)])


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    p, parts = body()
    report()
    parts["sight"] = sight()
    check(parts,p)
    export("handling_only",parts)
    for name in ("chassis","grip","sight"):
        parts[name].exportStl(str(OUT/(name+".stl")))
    raised = sight(30)
    assert raised.isValid() and len(raised.Solids()) == 1
    assert all(raised.intersect(part).Volume()<1e-5 for key,part in parts.items() if key!="sight")
    raised.exportStl(str(OUT/"raised.stl"))
    # Remove the old sight from the alternative assembly.
    parts["sight"] = raised
    export("raised_only",parts)


if __name__ == "__main__":
    main()
