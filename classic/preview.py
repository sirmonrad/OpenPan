"""Export visible CAD parts for Blender plus a cosmetic dummy lens."""
import sys
from pathlib import Path
from handheld import body, sight, cq, RADIUS, START, END

dest = Path(sys.argv[1])
dest.mkdir(exist_ok=True, parents=True)
_, parts = body()
parts["sight"] = sight(int(sys.argv[2]))
for key, part in parts.items():
    part.exportStl(str(dest/(key+".stl")),angularTolerance=.08)


def ring(name, z, length, radius, bore=0):
    profile = cq.Workplane("XY",origin=(0,0,z)).circle(radius)
    if bore:
        profile = profile.circle(bore)
    profile.extrude(length).edges("%Circle").fillet(.25).val().exportStl(
        str(dest/(name+".stl")),angularTolerance=.06)


ring("collar", 53.6, START-53.6+7, 33)
ring("base", START+7, 9, 40)
ring("trim", 70, 2, 42)
ring("distance", 72, 10, 43)
ring("focus", 82, 19, RADIUS)
ring("trim2", 101, 2, 43)
ring("front", 103, END-103, 40, 26)
ring("glass", 104, 13, 26)
ring("rim", 117, 6, 26, 22)
