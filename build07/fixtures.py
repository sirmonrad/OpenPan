"""Non-production jigs for the OpenPan 0.6 datums. mm, installed coordinates."""
import sys
from pathlib import Path
from itertools import product
import cadquery as cq

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/"compact"))
from camera import box, drill, bodywork, moving

screws = list(product((-37,37),(-24,24)))
grid = list(product((-28,0,28),(-9,0,9)))


def parts():
    # Plate replaces lens board. Centre access through front web and open masks.
    plate = box(82,58,5,z=31.5).edges("|Z").fillet(4)
    plate = drill(plate, screws, 1.7, 7,28)
    plate = drill(plate, grid, 2.5, 7,28)
    # Back replacement. 2 mm glass recess up to z=-2, thin compressible strips.
    frame = box(168,62,4,z=-7).edges("|Z").fillet(2)
    boss = box(78,36,3.4,z=-3.3).edges("|Z").fillet(2)
    frame = frame.union(boss).cut(box(74,32,1.4,z=-2.3))
    frame = frame.cut(box(67,26,12,z=-5))
    frame = drill(frame,list(product((-81,81),(-22,22))),1.7,6,-10)
    # A reusable fit coupon with clearance candidates, left to right.
    coupon = box(70,18,4,z=2)
    for i,d in enumerate((1.5,1.6,1.7,1.9,2,2.1,2.3,2.5,2.7,3,3.4)):
        coupon = drill(coupon,[(6*i-30,0)],d/2,6,-1)
    coupon = coupon.cut(box(6,6,6,-35,9,2))
    return {"probe":plate.val(), "screen":frame.val(), "coupon":coupon.val()}


if __name__ == "__main__":
    jigs = parts()
    camera = {**bodywork(), **moving(90)}
    from checks import clear
    front = {k:v for k,v in camera.items() if k not in ("lens_board","press_adapter")}
    clear(jigs["probe"],front)
    off = {"back","door_seal","pressure_plate","idler","idler_pin","cover","board",
           "display","iso","aperture","compensation","thumb"}
    rear = {k:v for k,v in camera.items() if k not in off and "pad" not in k}
    clear(jigs["screen"],rear)
    clear(box(73,31,2,z=-1).val(),{**rear,"frame":jigs["screen"]})
    for x,y in grid:
        tip = cq.Workplane("XY", origin=(x,y,0)).circle(2).extrude(36).val()
        clear(tip, {**front,"probe":jigs["probe"]})
    for name,obj in jigs.items():
        assert obj.isValid() and len(obj.Solids())==1
        path = ROOT/"fixtures"/name
        obj.exportStl(str(path.with_suffix(".stl")),angularTolerance=.08)
        cq.exporters.export(obj,str(path.with_suffix(".step")))
        check=cq.importers.importStep(str(path.with_suffix(".step"))).val()
        assert check.isValid() and abs(check.Volume()-obj.Volume())<.01
        print(name, "verified")
