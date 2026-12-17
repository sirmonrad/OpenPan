"""Generate millimetre sheet profiles for a fixed-panorama trial assembly."""
import sys
import os
from pathlib import Path
from itertools import product
import cadquery as cq

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"cad"))
from model import build, Design, check, box, drill

OUT = Path(os.environ.get("OPENPAN_CHECK_OUT", HERE/"out"))
HOLES = list(product((-36,36),(-20.75,20.75)))


def gate():
    # Film rests on z=0. The forward opening is oversized to allow alignment.
    rail = box(79,47,1.5,z=.75).cut(box(65,24,4,z=1))
    for sign in (-1,1):
        slot = box(68,4.5,4,0,sign*15.75,1).edges("|Z").fillet(2)
        rail = rail.cut(slot)
    rail = drill(rail,HOLES,1.4,4,-1)
    spacer = box(79,47,1.5,z=2.25).cut(box(65.6,24.6,5,z=2))
    spacer = drill(spacer,HOLES,1.4,4,0)
    return {"rail":rail.val(), "spacer":spacer.val()}


def single_gate():
    # Keep the 0.7 relief depth, with 0.8 screw spacing and no counterbores.
    plate = box(79,47,3,z=1.5).cut(box(65,24,5,z=1.5))
    for sign in (-1,1):
        plate = plate.cut(box(82,4.5,.6,y=sign*15.75))
    return drill(plate,HOLES,1.4,5,-1).val()


def profiles(parts):
    for name in ("rail","spacer","pressure_plate","door_seal","lens_board"):
        solid = parts[name]
        face = cq.Workplane(obj=solid).faces(">Z").val()
        flat = face.translate((0,0,-face.Center().z))
        path = str(OUT/(name+".dxf"))
        cq.exporters.exportDXF(cq.Workplane(obj=flat), path)
        # Meshed bounds can include STL deflection. Use the actual plane pair.
        bottom = cq.Workplane(obj=solid).faces("<Z").val().Center().z
        test = cq.importers.importDXF(path).wires().toPending().extrude(face.Center().z-bottom)
        assert len(test.solids().vals()) == 1 and test.val().isValid(),name
        placed = test.val().translate((0,0,bottom))
        shared = placed.intersect(solid).Volume()
        assert abs(placed.Volume()-shared)+abs(solid.Volume()-shared)<.001,name
        print(name,"round trip OK")


if __name__=="__main__":
    OUT.mkdir(exist_ok=True)
    params = Design(gate_screw_y=20.75,gate_pilot=2.05)
    parts = build(params)
    parts.pop("gate")
    fallback = single_gate()
    check({**parts, "gate":fallback},params)
    fallback_path = str(OUT/"single_gate.step")
    cq.exporters.export(fallback,fallback_path)
    restored = cq.importers.importStep(fallback_path).val()
    assert restored.isValid() and abs(restored.Volume()-fallback.Volume()) < .001
    parts.update(gate())
    check(parts, params)
    # Worst permitted circular head envelope on the film side.
    for x,y in HOLES:
        head = cq.Workplane("XY",origin=(x,y,-2.5)).circle(2.25).extrude(2.5).val()
        for key, part in parts.items():
            assert head.intersect(part).Volume()<1e-5,key
        assert abs(y)-2.25-17.5 >= 1
    # Alignment plug withdraws through the front before fitting the lens board.
    plug = box(64.9,23.9,1.45,z=.775).union(box(65.5,24.5,2,z=2.5))
    plug = plug.union(cq.Workplane("XY",origin=(0,0,3.5)).circle(7).extrude(36)).val()
    for key,part in parts.items():
        if key not in ("lens_board","press_adapter"):
            assert plug.intersect(part).Volume()<1e-5,key
    assert plug.isValid() and len(plug.Solids())==1
    plug.exportStl(str(OUT/"alignment.stl"),angularTolerance=.08)
    for key in ("chassis","back"):
        parts[key].exportStl(str(OUT/(key+".stl")),angularTolerance=.08)
    profiles(parts)
    assembly = cq.Assembly(name="PanoramaTrial")
    for name,part in parts.items():
        assembly.add(part,name=name)
    path = str(OUT/"manual.step")
    assembly.export(path)
    solids=cq.importers.importStep(path).solids().vals()
    assert len(solids)==len(parts) and all(s.isValid() for s in solids)
    print(len(parts),"solids verified")
