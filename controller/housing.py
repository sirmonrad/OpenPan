"""Rear panel packaging study in the film-back coordinate system."""
import sys
from pathlib import Path
from itertools import product
import cadquery as cq

OUT = Path(__file__).resolve().parent
for directory in ("cad", "finder"):
    sys.path.insert(0, str(OUT.parent/directory))
from model import build, box, drill
from rig import rig, validate


def pod():
    parts = {}
    holes = list(product((-38, 38), (-15, 15)))
    tray = box(90, 44, 2, z=-9).edges("|Z").fillet(5)
    for x, y in holes:
        tray = tray.union(cq.Workplane("XY", origin=(x,y,-13)).circle(3).extrude(3))
    parts["tray"] = drill(tray, holes, 1.05, 4.5, -13.1)
    pcb = box(84, 38, 1.6, z=-13.8)
    parts["board"] = drill(pcb, holes, 1.35, 3, -15)
    shell = box(90, 44, 14, z=-17).edges("|Z").fillet(5)
    shell = shell.cut(box(86, 40, 13, z=-15.5).edges("|Z").fillet(3))
    shell = shell.cut(box(27, 16, 5, 19.2, -3, -23).edges("|Z").fillet(1))
    shell = shell.cut(box(26, 6, 5, 0, -21, -12))
    for x, y in holes:
        shell = shell.union(cq.Workplane("XY", origin=(x,y,-22)).circle(3).extrude(7.4))
    shell = drill(shell, holes, 1.4, 12, -25)
    for name, x in zip(("iso","aperture","compensation"), (-1,-15,-29)):
        shell = drill(shell, [(x,-3)], 3, 5, -25)
        button = box(6, 6, 3.5, x, -3, -16.35)
        parts[name] = button.union(cq.Workplane("XY", origin=(x,-3,-27.6)).circle(1.75).extrude(9.5))
    parts["cover"] = shell
    parts["display"] = box(27, 26, 4, 19.2, -3, -19.5)
    return {key: obj.val() for key, obj in parts.items()}


if __name__ == "__main__":
    parts = pod()
    body = {**build(), **rig()}
    validate(parts, body)
    for key in ("tray","cover"):
        parts[key].exportStl(str(OUT/(key+".stl")), angularTolerance=.1)
    assy = cq.Assembly(name="PanelStudy")
    for key, shape in {**body, **parts}.items():
        assy.add(shape, name=key)
    path = str(OUT/"installed.step")
    assy.export(path)
    solids = cq.importers.importStep(path).solids().vals()
    assert len(solids) == len(body)+len(parts) and all(s.isValid() for s in solids)
    print(len(solids), "valid STEP solids")
