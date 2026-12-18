"""Independent inspection of published STEP assemblies (does not import project code).

Reads the committed STEP files, lists every solid with its bounding box, computes
pairwise minimum distances with OCC BRepExtrema (not the project's volume test) and
reports near-zero clearances, then measures specific film-path features against
ISO 1007 135-film geometry.
Usage: python -I step_inspect.py <repo_root> <out_dir>
"""
import sys, json, itertools
from pathlib import Path
import cadquery as cq
from OCP.BRepExtrema import BRepExtrema_DistShapeShape

ROOT = Path(sys.argv[1]); OUT = Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

# ISO 1007:2000 Table 2 (film): width 34.95±0.05, edge-to-perforation 2.00±0.15,
# perforation 2.80 (across) x 1.98 (along), pitch 4.75.
FILM_HALF = 34.95 / 2
PERF_OUTER = FILM_HALF - 2.00           # 15.475
PERF_INNER = FILM_HALF - 2.00 - 2.80    # 12.675


def load(path):
    asm = cq.importers.importStep(str(path))
    solids = asm.solids().vals()
    # STEP product names are not exposed by importStep; recover order from PRODUCT records
    import re
    names = re.findall(r"PRODUCT\('([^']+)'", path.read_text(errors="ignore"))
    names = [n for n in names if n not in ("OpenPan", "OpenPan06", "PanoramaTrial", "PanelStudy",
                                            "standard", "panorama", "finder", "installed")]
    return solids, names


def bbox(s):
    b = s.BoundingBox()
    return [round(v, 3) for v in (b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax)]


def mindist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value() if d.IsDone() else float("nan")


def survey(path, label, near=0.05):
    solids, names = load(path)
    report = {"file": str(path.relative_to(ROOT)), "solids": len(solids), "names_found": len(names)}
    named = list(zip(names, solids)) if len(names) == len(solids) else [(f"s{i}", s) for i, s in enumerate(solids)]
    report["bbox"] = {n: bbox(s) for n, s in named}
    contacts = []
    for (na, a), (nb, b) in itertools.combinations(named, 2):
        if a.BoundingBox().wrapped.IsOut(b.BoundingBox().wrapped):
            continue
        d = mindist(a, b)
        if d < near:
            contacts.append((na, nb, round(d, 4)))
    report["zero_or_near_clearance_pairs(<%.2f mm)" % near] = contacts
    allb = cq.Compound.makeCompound(solids).BoundingBox()
    report["envelope_mm"] = [round(allb.xlen, 2), round(allb.ylen, 2), round(allb.zlen, 2)]
    (OUT / f"{label}_survey.json").write_text(json.dumps(report, indent=1))
    return report, dict(named)


if __name__ == "__main__":
    r08, p08 = survey(ROOT / "manufacture/out/manual.step", "v08_manual")
    print("0.8 manual.step solids", r08["solids"], "envelope", r08["envelope_mm"])
    print("0.8 contact pairs (<0.05 mm):")
    for c in r08["zero_or_near_clearance_pairs(<0.05 mm)"]:
        print("   ", c)
    # Film-path measurements on 0.8
    rail = p08["rail"]; bb = rail.BoundingBox()
    # land between aperture (y=12) and relief slot: probe the rail at several y
    probes = {}
    for y in (12.2, 12.8, 13.4, 13.6, 15.0, 17.4, 18.2):
        stick = cq.Workplane("XY", origin=(0, y, -0.5)).box(0.05, 0.05, 4, centered=(True, True, False)).val()
        probes[y] = round(stick.intersect(rail).Volume() / 0.0025, 3)  # material height along z at (0,y)
    print("0.8 rail material height (mm) at x=0 vs y:", probes)
    # relief slot ends: film edge strip at y=16.5, scan along x
    ends = {}
    for x in (-39, -35, -34.2, -33.5, 0, 33.5, 34.2, 35, 39):
        stick = cq.Workplane("XY", origin=(x, 16.5, -0.5)).box(0.05, 0.05, 4, centered=(True, True, False)).val()
        ends[x] = round(stick.intersect(rail).Volume() / 0.0025, 3)
    print("0.8 rail material height at y=16.5 (film-edge strip) vs x:", ends)
    wg = p08["wind_guide"].BoundingBox()
    print("metering roller bbox", bbox(p08["wind_guide"]))
    # contact band location along y: slice the roller at its max radius
    print("ISO 1007 perforation band |y| =", round(PERF_INNER, 3), "to", round(PERF_OUTER, 3))
    # screw head envelope clearance from film edge
    print("film half-width", FILM_HALF)
    json.dump({"rail_height_vs_y": probes, "rail_height_vs_x_at_y16.5": ends}, open(OUT / "v08_gate_probe.json", "w"), indent=1)

    r06, p06 = survey(ROOT / "compact/out/panorama.step", "v06_panorama")
    print("0.6 panorama.step solids", r06["solids"], "envelope", r06["envelope_mm"])
    print("0.6 contact pairs (<0.05 mm):")
    for c in r06["zero_or_near_clearance_pairs(<0.05 mm)"]:
        print("   ", c)
    for k in ("grip", "press_adapter", "lens_board", "chassis", "gate", "blade_feed", "blade_wind", "hood", "bridge", "mirror", "splitter"):
        if k in p06:
            print(f"  {k:14s}", bbox(p06[k]))
