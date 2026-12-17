"""OpenPan manual film-back study. All dimensions in mm, +Z toward subject."""
from dataclasses import dataclass
from itertools import product, combinations
from pathlib import Path
import cadquery as cq
from math import pi

OUT = Path(__file__).parent / "out"


@dataclass(frozen=True)
class Design:
    register: float = 60.1
    donor_stack: float = 6.0
    shim: float = 0.5
    advance: float = 67.0
    width: float = 168
    height: float = 62
    front: float = 29
    aperture: float = 65
    film: float = 0.14
    bore: float = 54
    spool_x: float = 63
    roller_x: float = 45
    gate_screw_y: float = 20
    gate_pilot: float = 2.5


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
    if p.register-p.donor_stack-p.shim <= p.front+8 or min(p.shim, p.donor_stack) < 0:
        raise ValueError("Check adapter stack")
    parts = {}
    signs = list(product((-1, 1), repeat=2))
    board_holes = [(37*i, 24*j) for i, j in signs]
    gate_holes = [(36*i, p.gate_screw_y*j) for i, j in signs]
    back_holes = [((p.width/2-3)*i, 22*j) for i, j in signs]
    # Open rear cavity, 3 mm front web and integral pillars for gate screws.
    d = p.front
    body = box(p.width, p.height, d+5, z=(d-5)/2).edges("|Y").fillet(2)
    body = body.cut(box(p.width-12, 51, d+3, z=(d-9)/2))
    body = body.cut(box(68, 34, 6, z=d-1))
    for x, y in gate_holes:
        body = body.union(box(7, 7, d-6, x, y, d/2))
    body = drill(body, gate_holes, p.gate_pilot/2, 10, 2)
    body = drill(body, board_holes, 1.25, 6, d-5)
    body = drill(body, back_holes, 1.25, 11, -6)
    board = box(82, 58, 4, z=d+2).edges("|Z").fillet(4)
    board = board.cut(cq.Workplane("XY").circle(p.bore/2).extrude(d+5))
    parts["lens_board"] = drill(board, board_holes, 1.7, 6, d-1)
    # Bond-on adapter blank. Machine donor fixing pattern after measurement.
    h = p.register-p.donor_stack-p.shim-d-4
    parts["press_adapter"] = (cq.Workplane("XY", origin=(0, 0, d+4))
                              .circle(32).circle(p.bore/2).extrude(h))
    gate = box(79, 47, 3, z=1.5).cut(box(p.aperture, 24, 6, z=2))
    # Recess perforation bands and clear screw heads outside the film path.
    for sign in (-1, 1):
        gate = gate.cut(box(82, 4.5, 0.6, y=sign*15.75))
    gate = drill(gate, gate_holes, 1.65, 5, -1)
    parts["gate"] = drill(gate, gate_holes, 2.85, 2, -0.5)
    parts["back"] = drill(box(p.width, p.height, 3, z=-6.5),
                          back_holes, 1.7, 5, -9)
    # Compressed die-cut gasket in a shallow recess in the back.
    gasket = box(p.width-2, p.height-2, .6, z=-5.3).cut(box(p.width-10, 53, 2, z=-5))
    gasket = drill(gasket, back_holes, 1.8, 2, -6)
    parts["back"] = parts["back"].cut(gasket)
    parts["door_seal"] = gasket
    parts["pressure_plate"] = box(76, 33, 1.5, z=-p.film-0.75).edges("|Z").fillet(2)
    for i, (sx, sy) in enumerate(signs):
        gap = 5-p.film-1.5
        parts[f"pad_{i}"] = box(12, 6, gap, 25*sx, 10*sy, -5+gap/2)

    # Rollers and their removable through-pins. Spacers integral to sleeves.
    x = -p.roller_x
    body = body.cut(axle(x, 3.5, 1.1, p.height-1, 1.5))
    parts["feed_pin"] = axle(x, 3.5, 1, p.height-2, 1)
    sleeve = axle(x, 3.5, 3.5, 36).union(axle(x, 3.5, 2, 50.6))
    parts["feed_guide"] = sleeve.cut(axle(x, 3.5, 1.15, 52))
    top = p.height/2
    # Two partial saddles open toward the rear. Leave the lip path unobstructed.
    x = -p.spool_x
    for sign in (-1, 1):
        saddle = box(28, 3, 14, x, sign*19.5, 19.5)
        body = body.union(saddle.cut(axle(x, 13, 12.8, 50)))
        parts["cassette_pad_"+str(sign)] = box(9, 3, 5.5, x, sign*19.5, -2.25)
    body = body.cut(axle(x, 13, 3.25, 16, top))
    fork = axle(x, 13, 3, top+1-20, (top+1+20)/2)
    fork = fork.cut(box(2.4, 6, 8, x, 22, 13))
    rewind = fork.union(axle(x, 13, 10, 6, top+3.5))
    parts["rewind"] = rewind.cut(axle(x+6, 13, 2, 2, top+6.5))
    # Edge-contact measuring wheel. The smaller waist clears the image.
    x = p.roller_x
    r = p.advance/(4*pi)
    body = body.cut(axle(x, r, 1.65, p.height-1, 1.5))
    parts["wind_pin"] = axle(x, r, 1.5, p.height+2, 3)
    wheel = axle(x, r, r-1, 36).union(axle(x, r, 2.5, 50.6))
    # Opposing free roller on the removable back. Bond pin into cheeks.
    z = -p.film-2
    for sign in (-1, 1):
        wheel = wheel.union(axle(x, r, r, 1, sign*12.8))
        cheek = box(6, 3, 5, x, sign*20, -2.5)
        parts["back"] = parts["back"].union(cheek.cut(axle(x, z, .85, 46)))
    parts["wind_guide"] = wheel.cut(axle(x, r, 1.55, 52))
    parts["idler_pin"] = axle(x, z, .75, 43)
    idler = axle(x, z, 1.55, 36.6)
    for sign in (-1, 1):
        idler = idler.union(axle(x, z, 2, 1, sign*12.8))
    parts["idler"] = idler.cut(axle(x, z, .9, 40))
    dial = axle(x, r, 6.5, 4, top+2.5).cut(axle(x, r, 1.55, 6, top+2.5))
    parts["index"] = dial.cut(box(1, 2, 4, x, top+4.5, r+5.5))
    body = body.cut(box(1, 1, 4, x, top, r+9))
    x = p.spool_x
    body = body.cut(axle(x, 13, 3.7, p.height-1, 1.5))
    spool = axle(x, 13, 7, 50.5)
    for sign in (-1, 1):
        spool = spool.union(axle(x, 13, 12.5, 1.6, sign*18.8))
    # Chord slot leaves the central drive socket intact.
    spool = spool.cut(box(18, 35.6, 1, x, 0, 8))
    parts["take_up"] = spool.cut(hexbar(x, 53, 0, 6.3))
    parts["drive"] = hexbar(x, p.height+3, 3.5, 6)
    knob = axle(x, 13, 11, 7, p.height/2+4)
    knob = knob.cut(hexbar(x, 7, p.height/2+2, 6.25))
    parts["wind_knob"] = knob.cut(axle(x+7, 13, 2, 2, p.height/2+7.5))
    # Felt face seals under rotating controls, installed thickness.
    for name, pos, center, inner, outer in [
        ("wind", x, 13, 4, 9), ("meter", p.roller_x, r, 2, 5),
        ("rewind", -x, 13, 3.5, 8),
    ]:
        ring = axle(pos, center, outer, .5, top+.25)
        parts[name+"_felt"] = ring.cut(axle(pos, center, inner, 2, top))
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
        "cassette": axle(-p.spool_x, 13, 12.5, 49).cut(
            axle(-p.spool_x, 13, 3.5, 6, 22.5)),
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
