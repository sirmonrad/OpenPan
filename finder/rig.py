"""Finder test stand. Export the stand alone and installed on the 0.2 back."""
from itertools import combinations
from pathlib import Path
import sys
import cadquery as cq
from optics import BASE, ARM, EYE_FRAME, OFFSET, targets, inf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"cad"))
from model import build, box, axle

OUT = ROOT/"finder"/"out"


def rig(distance=inf):
    _, _, _, w, normal, h, _ = targets(inf)
    delta = targets(distance)[1]
    # Open sight with a rear alignment frame 15 mm in front of the nominal pupil.
    front = -20 + EYE_FRAME
    support = box(78, 3, 32, y=68, z=10)
    for sign in (-1, 1):
        support = support.union(box(4, 36, 31, 35*sign, 49, 10))
    for z in (-5, front):
        support = support.union(box(70, 3, 2, y=38, z=z))
    face = box(w+5, 28, 1, y=OFFSET, z=front-.5)
    face = face.cut(box(w, h, 4, y=OFFSET, z=front-.5))
    for sign in (-1, 1):
        for edge in (-1, 1):
            face = face.union(box(.8, 3, 1, sign*normal/2,
                                  OFFSET+edge*(h/2-1), front-.5))
    rear = box(26, 22, 1, y=49, z=-5.5)
    rear = rear.cut(box(w/3, h/3, 3, y=OFFSET, z=-5.5))
    support = support.union(rear).union(face)
    support = support.union(axle(-BASE/2, 10, 10, .5, 69.75))
    # Flush, vertical optical plates. Centre of each reflecting face at z=10.
    parts = {}
    for sign, name in ((-1, "splitter"), (1, "mirror")):
        x = sign*BASE/2
        angle = 45 if sign < 0 else 45-delta
        # Glass behind the reflecting plane, toward +X and -Z.
        plate = box(18, 12, 1, x, 76, 9.5)
        parts[name] = plate.rotate((x, 0, 10), (x, -1, 10), angle)
    x = BASE/2
    # Pivot post and rotating cap with rear-facing follower arm.
    support = support.cut(axle(x, 10, 1.65, 5, 68))
    carrier = axle(x, 10, 1.5, 3.5, 68.25)
    carrier = carrier.union(axle(x, 10, 10, .5, 69.75))
    cap = axle(x, 10, 10, 2, 83)
    cap = cap.union(box(4, 2, ARM, x, 83, 10-ARM/2))
    cap = cap.union(axle(x, 10-ARM, 2, 2, 83))
    parts["rocker"] = cap.rotate((x, 0, 10), (x, 1, 10), delta)
    parts["pivot"] = carrier
    parts["stand"] = support
    return {k: v.val() for k, v in parts.items()}


def validate(parts, body):
    for name, solid in parts.items():
        assert solid.isValid() and len(solid.Solids()) == 1, name
        for key, fixed in body.items():
            assert solid.intersect(fixed).Volume() < 1e-5, (name, key)
    for (a, first), (b, second) in combinations(parts.items(), 2):
        assert first.intersect(second).Volume() < 1e-5, (a, b)


if __name__ == "__main__":
    body = build()
    parts = rig()
    for d in (inf, 2000, 800):
        validate(rig(d), body)
    OUT.mkdir(exist_ok=True)
    for name, shape in parts.items():
        if name not in ("mirror", "splitter"):
            shape.exportStl(str(OUT/(name+".stl")), angularTolerance=.1)
    for name, group in (("finder", parts), ("installed", {**body, **parts})):
        assembly = cq.Assembly(name=name)
        for key, shape in group.items():
            assembly.add(shape, name=key)
        path = str(OUT/(name+".step"))
        assembly.export(path)
        solids = cq.importers.importStep(path).solids().vals()
        assert len(solids) == len(group) and all(s.isValid() for s in solids)
        print(name, len(solids), "STEP solids verified")
