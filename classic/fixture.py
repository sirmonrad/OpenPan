"""Loose pin bench fixture for scrap 135 strip contact trials, independent of body."""
from math import pi
import cadquery as cq
from build import OUT, box, export


def wheel(sprocket):
    # Local shaft is Z. Film mid-width lies at Z=0.
    r = 8*4.75/(2*pi) if sprocket else 67/(4*pi)
    w = cq.Workplane("XY", origin=(0, 0, -18)).circle(r-1).extrude(36)
    for sign in (-1, 1):
        # Run on the edge outside both perforation rows.
        ring = cq.Workplane("XY", origin=(0, 0, sign*16.5-.5)).circle(r).extrude(1)
        w = w.union(ring)
        if sprocket:
            tooth = box(2.1, 1.15, 1.8, x=r-.35, z=sign*14.075).edges(">X").fillet(.25)
            for i in range(8):
                w = w.union(tooth.rotate((0,0,0), (0,0,1), i*45))
    return w.cut(cq.Workplane("XY", origin=(0,0,-19)).circle(1.55).extrude(38)).val()


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    # A bridge at each end of the pin leaves both film edges visible.
    stand = box(42, 6, 51, y=-13)
    for z in (-23, 23):
        stand = stand.union(box(18, 19, 5, y=-2.5, z=z))
    stand = stand.cut(cq.Workplane("XY",origin=(0,0,-26)).circle(1.55).extrude(52)).val()
    pin = cq.Workplane("XY",origin=(0,0,-25.5)).circle(1.5).extrude(55).val()
    for name in ("sprocket", "roller"):
        rotor = wheel(name == "sprocket")
        for a,b in ((stand, rotor), (pin, rotor), (stand, pin)):
            assert a.intersect(b).Volume() < 1e-5
        export(name+"_trial", dict(stand=stand, rotor=rotor, pin=pin))
        rotor.exportStl(str(OUT/(name+".stl")), tolerance=.01, angularTolerance=.05)
    stand.exportStl(str(OUT/"stand.stl"))


if __name__ == "__main__":
    main()
