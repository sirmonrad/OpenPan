"""Interchangeable 0.5 chassis with two independent manual mask shafts."""
import sys
from pathlib import Path
from edges import tip, Z, THICK
import cadquery as cq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"controller"))
from housing import build, pod, rig, validate, box, drill
from model import axle

OUT = HERE/"out"
X = 33.4


def fixed():
    parts = {**build(), **pod(), **rig()}
    chassis = cq.Workplane(obj=parts["chassis"])
    for s in (-1, 1):
        # Blind upper journal, through lower journal. Two bonded stop pins.
        x = s*X
        chassis = chassis.cut(axle(x, Z, .95, 63, -2))
        for dx, dz in ((-9,-2), (2,9)):
            chassis = chassis.union(axle(x+s*dx, Z+dz, 1, 4, -32))
        parts["shaft_seal_"+str(s)] = axle(x, Z, 3, .5, -31.25).cut(
            axle(x, Z, 1.1, 1, -31.25)).val()
    parts["chassis"] = chassis.val()
    return parts


def moving(angle):
    parts = {}
    for s, suffix in [(-1, "feed"), (1, "wind")]:
        x = s*X
        # Bond blade and flag sleeves to the shaft after insertion.
        shaft = axle(x, Z, .8, 62.5, -2.25)
        leaf = box(X-tip(), 28, THICK, s*(X+tip())/2, 0, Z)
        leaf = leaf.union(axle(x, Z, 1.35, 32.6)).cut(axle(x, Z, .85, 34))
        lever = box(12, 2, 2, x-6*s, -32.5, Z)
        lever = lever.union(axle(x, Z, 2.5, 2, -32.5)).cut(axle(x, Z, .85, 3, -32.5))
        for name, part in (("shaft", shaft), ("blade", leaf), ("lever", lever)):
            parts[name+"_"+suffix] = part.rotate((x,0,Z), (x,1,Z), s*angle).val()
    return parts


def main():
    stationary = fixed()
    validate({k:v for k,v in stationary.items() if k.startswith(("chassis","shaft_seal"))},
             {k:v for k,v in stationary.items() if not k.startswith(("chassis","shaft_seal"))})
    OUT.mkdir(exist_ok=True)
    for angle in range(0, 91, 5):
        dynamic = moving(angle)
        validate(dynamic, stationary)
        if angle not in (0,90):
            continue
        name = "standard" if angle == 0 else "panorama"
        assembly = cq.Assembly(name=name)
        parts = {**stationary, **dynamic}
        for key, part in parts.items():
            assembly.add(part, name=key)
            if angle == 0 and key.startswith(("chassis","blade_","lever_")):
                part.exportStl(str(OUT/(key+".stl")), angularTolerance=.1)
        path = str(OUT/(name+".step"))
        assembly.export(path)
        solids = cq.importers.importStep(path).solids().vals()
        assert len(solids) == len(parts) and all(s.isValid() for s in solids)
        print(name, len(solids), "valid STEP solids")
    print("19 sampled angles clear")


if __name__ == "__main__":
    main()
