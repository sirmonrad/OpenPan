"""Generate the Classic gate, slip gauge and provisional fit assembly in mm."""
import os
from pathlib import Path
import sys
import cadquery as cq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cad"))
from model import Design, box, build, check, drill

OUT = Path(os.environ.get("OPENPAN_CHECK_OUT", HERE / "out"))
HOLES = [(x, y) for x in (-36, 36) for y in (-20.75, 20.75)]


def gate():
    plate = box(79, 47, 3, z=1.5).cut(box(65, 24, 5, z=1.5))
    for sign in (-1, 1):
        # Cutter starts 0.4 mm behind the film and ends 0.60 mm into metal.
        plate = plate.cut(box(82, 4.5, 1, y=sign*15.75, z=.1))
    return drill(plate, HOLES, 1.4, 5, -1).val()


def verify(solid):
    assert solid.isValid() and len(solid.Solids()) == 1
    assert abs(solid.BoundingBox().zmin) < 1e-6
    for sign in (-1, 1):
        band = box(79, 4.5, .6, y=sign*15.75, z=.3).val()
        assert solid.intersect(band).Volume() < 1e-5
        floor = band.translate((0, 0, .6))
        assert abs(solid.intersect(floor).Volume()-floor.Volume()) < 1e-5
        land = box(79, 1.5, 3, y=sign*12.75, z=1.5).val()
        assert abs(solid.intersect(land).Volume()-land.Volume()) < 1e-5
    assert solid.intersect(box(65, 24, 4, z=1.5).val()).Volume() < 1e-5
    for x, y in HOLES:
        bore = cq.Workplane("XY", origin=(x, y, 0)).circle(1.4).extrude(3)
        assert solid.intersect(bore.val()).Volume() < 1e-5
    expected = (79*47-65*24)*3 - 2*79*4.5*.6 - 4*3*3.14159265359*1.4**2
    assert abs(solid.Volume()-expected) < .001


def export(name, parts):
    assembly = cq.Assembly(name=name)
    for key, part in parts.items():
        assembly.add(part, name=key)
    path = str(OUT / (name+".step"))
    assembly.export(path)
    solids = cq.importers.importStep(path).solids().vals()
    assert len(solids) == len(parts) and all(s.isValid() for s in solids)
    print(name, len(solids), "valid solids")


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    params = Design(gate_screw_y=20.75, gate_pilot=2.05)
    parts = build(params)
    parts["gate"] = gate()
    check(parts, params)
    path = str(OUT / "gate.step")
    cq.exporters.export(parts["gate"], path)
    verify(cq.importers.importStep(path).val())
    for x, y in HOLES:
        head = cq.Workplane("XY", origin=(x, y, -2.5)).circle(2.25).extrude(2.5)
        assert all(head.val().intersect(p).Volume() < 1e-5 for p in parts.values())
        assert abs(y)-2.25-17.5 >= 1
    gauge = box(64.9, 23.9, 3, z=1.5).union(
        cq.Workplane("XY", origin=(0, 0, 3)).circle(7).extrude(36)).val()
    for key, part in parts.items():
        if key not in ("lens_board", "press_adapter"):
            assert gauge.intersect(part).Volume() < 1e-5, key
    gauge.exportStl(str(OUT / "gauge.stl"))
    export("fit_only", parts)


if __name__ == "__main__":
    main()
