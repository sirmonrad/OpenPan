"""OpenPan manual film-back study. All dimensions in mm, +Z toward subject."""
from dataclasses import dataclass
from itertools import product, combinations
from pathlib import Path
import cadquery as cq

OUT = Path(__file__).parent / "out"


@dataclass(frozen=True)
class Design:
    width: float = 168
    height: float = 62
    front: float = 29
    aperture: float = 65
    film: float = 0.14
    bore: float = 54
    spool_x: float = 63
    roller_x: float = 45


def box(w, h, d, x=0, y=0, z=0):
    return cq.Workplane("XY").box(w, h, d).translate((x, y, z))


def axle(x, z, radius, length, y=0):
    return cq.Workplane("XZ").circle(radius).extrude(length/2, both=True).translate((x, y, z))


def hexbar(x, length, y, flat):
    return (cq.Workplane("XZ").polygon(6, flat, circumscribed=True)
            .extrude(length/2, both=True).translate((x, y, 13)))


def drill(part, pattern, radius, depth, start):
    holes = cq.Workplane("XY", origin=(0, 0, start)).pushPoints(pattern).circle(radius).extrude(depth)
    return part.cut(holes)


def build(p=Design()):
    if not (36 <= p.aperture <= 65 and 0 < p.bore <= 56 and p.film > 0):
        raise ValueError("Check aperture, board bore or film stock")
    parts = {}
    signs = list(product((-1, 1), repeat=2))
    board_holes = [(37*i, 24*j) for i, j in signs]
    gate_holes = [(36*i, 20*j) for i, j in signs]
    back_holes = [((p.width/2-3)*i, 22*j) for i, j in signs]
    # Open rear cavity, 3 mm front web and integral pillars for gate screws.
    d = p.front
    body = box(p.width, p.height, d+5, z=(d-5)/2).edges("|Y").fillet(2)
    body = body.cut(box(p.width-12, 51, d+3, z=(d-9)/2))
    body = body.cut(box(68, 34, 6, z=d-1))
    for x, y in gate_holes:
        body = body.union(box(7, 7, d-6, x, y, d/2))
    body = drill(body, gate_holes, 1.25, 10, 2)
    body = drill(body, board_holes, 1.25, 6, d-5)
    body = drill(body, back_holes, 1.25, 11, -6)
    board = box(82, 58, 4, z=d+2).edges("|Z").fillet(4)
    board = board.cut(cq.Workplane("XY").circle(p.bore/2).extrude(d+5))
    parts["lens_board"] = drill(board, board_holes, 1.7, 6, d-1)
    gate = box(79, 47, 3, z=1.5).cut(box(p.aperture, 24, 6, z=2))
    # Recess perforation bands and clear screw heads outside the film path.
    for sign in (-1, 1):
        gate = gate.cut(box(82, 4.5, 0.6, y=sign*15.75))
    gate = drill(gate, gate_holes, 1.65, 5, -1)
    parts["gate"] = drill(gate, gate_holes, 2.85, 2, -0.5)
    parts["back"] = drill(box(p.width, p.height, 3, z=-6.5),
                          back_holes, 1.7, 5, -9)
    parts["pressure_plate"] = box(76, 33, 1.5, z=-p.film-0.75).edges("|Z").fillet(2)
    for i, (sx, sy) in enumerate(signs):
        gap = 5-p.film-1.5
        parts[f"pad_{i}"] = box(12, 6, gap, 25*sx, 10*sy, -5+gap/2)

    # Rollers and their removable through-pins. Spacers integral to sleeves.
    for sign, side in [(-1, "feed"), (1, "wind")]:
        x = sign*p.roller_x
        body = body.cut(axle(x, 3.5, 1.1, p.height+2))
        parts[side+"_pin"] = axle(x, 3.5, 1, p.height)
        sleeve = axle(x, 3.5, 3.5, 36).union(axle(x, 3.5, 2, 50.6))
        parts[side+"_guide"] = sleeve.cut(axle(x, 3.5, 1.15, 52))
    x = p.spool_x
    body = body.cut(axle(x, 13, 3.7, p.height+2))
    spool = axle(x, 13, 7, 50.5)
    for sign in (-1, 1):
        spool = spool.union(axle(x, 13, 12.5, 1.6, sign*18.8))
    # Chord slot leaves the central drive socket intact.
    spool = spool.cut(box(18, 35.6, 1, x, 0, 8))
    parts["take_up"] = spool.cut(hexbar(x, 53, 0, 6.3))
    parts["drive"] = hexbar(x, p.height+5, 2.5, 6)
    knob = axle(x, 13, 11, 7, p.height/2+4)
    knob = knob.cut(hexbar(x, 7, p.height/2+2, 6.25))
    parts["wind_knob"] = knob.cut(axle(x+7, 13, 2, 2, p.height/2+7.5))
    parts["chassis"] = body
    return {name: part.val() for name, part in parts.items()}


def check(parts, p):
    def clear(a, b, label):
        if a.intersect(b).Volume() > 1e-5:
            raise ValueError("Interference: " + label)
    for name, solid in parts.items():
        if not solid.isValid() or len(solid.Solids()) != 1:
            raise ValueError(name)
    for (a, first), (b, second) in combinations(parts.items(), 2):
        clear(first, second, a+" / "+b)
    probes = {
        "film": box(2*p.roller_x, 35, p.film, z=-p.film/2),
        "cassette": axle(-p.spool_x, 13, 12.5, 49),
        "gate throat": box(p.aperture, 24, p.front, z=p.front/2),
    }
    for key, probe in probes.items():
        for name, solid in parts.items():
            clear(solid, probe.val(), key+" / "+name)


if __name__ == "__main__":
    params = Design()
    model = build(params)
    check(model, params)
    OUT.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="OpenPan")
    for name, solid in model.items():
        assembly.add(solid, name=name)
        solid.exportStl(str(OUT / (name+".stl")), tolerance=0.03, angularTolerance=0.12)
    path = str(OUT / "OpenPan.step")
    assembly.export(path)
    imported = cq.importers.importStep(path).solids().vals()
    assert len(imported) == len(model) and all(s.isValid() for s in imported)
    print(f"{len(model)} valid parts, no static overlaps, STEP round trip OK")
