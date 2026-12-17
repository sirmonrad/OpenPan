"""OpenPan 0.6 packaging prototype, mm. +Z points toward the lens."""
import sys
from math import pi
from pathlib import Path
from itertools import product, combinations
import cadquery as cq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"formats"))
from masks import fixed, moving, box, axle, drill, rig, pod


OUT = HERE/"out"
LIFT = 3
EYE = (-22, 47+LIFT, -18)
FRONT = 18
REAR = -6.5


def cyl(x, y, z, radius, length):
    return cq.Workplane("XY", origin=(x,y,z)).circle(radius).extrude(length)


def finder(distance=float("inf")):
    # Preserve the 56 mm baseline. Move the reflecting centres to z=6.
    parts = {k:v.translate((6,-29,-4)) for k,v in rig(distance).items() if k != "stand"}
    # Bottom platform y=36..37.3 and low centre saddle on top of film body.
    base = box(96, 1.3, 26, -1, 36.65, 5).edges("|Y").fillet(2)
    base = base.union(box(68, 5+LIFT, 23, 0, 33.5-LIFT/2, 6).edges("|Y").fillet(2))
    base = base.union(box(9,3.7,5,-24,39.15,3.5))
    base = base.union(axle(34, 6, 5, 3.2, 38.9))
    base = base.cut(axle(34, 6, 1.65, 6, 39))
    for x in (-15, 15):
        base = base.cut(axle(x, 6, 1.7, 13, 32))
    parts["bridge"] = base.val()
    # Open underside, removable roof and window bezel in one piece.
    hood = box(96,20,26,-1,47.3,5).edges("|Y").fillet(2)
    hood = hood.cut(box(93,20,23,-1,45.8,5))
    # Front and rear openings defined by their edges farthest from the pupil.
    for plane in (FRONT, REAR):
        span = plane-EYE[2]
        w, h = span*65/50, span*24/50
        hood = hood.cut(box(w,h,3,-22,47,plane-.5))
    for sx, sy in product((-1,1), repeat=2):
        hood = hood.union(box(.55, 2, 1.5, -22+sx*12.96,47+sy*8.14,17.25))
    hood = hood.cut(box(13, 12, 4, 34, 47, 17))
    hood = hood.cut(box(7, 3.5, 4, 34, 54, -7))
    parts["hood"] = hood.val()
    return {k:v.translate((0,LIFT,0)) for k,v in parts.items()}


def controls(back):
    holes = list(product((-38,38),(-15,15)))
    parts = {}
    door = cq.Workplane(obj=back)
    cover = box(90,44,11.8,z=-13.9).edges("|Z").fillet(5)
    cover = cover.faces("<Z").edges().fillet(1.3)
    cover = cover.cut(box(86,40,11,z=-12.5).edges("|Z").fillet(3.2))
    cover = cover.cut(box(26,6,5,0,-21,-10))
    cover = cover.cut(box(27,16,5,19.2,-3,-19).edges("|Z").fillet(1))
    for x,y in holes:
        door = door.union(cyl(x,y,-11,3,3))
        cover = cover.union(cyl(x,y,-18,3,5.4))
    parts["back"] = drill(door,holes,1.05,4,-11.2).val()
    parts["board"] = drill(box(84,38,1.6,z=-11.8),holes,1.35,3,-13).val()
    parts["display"] = box(27,26,4,19.2,-3,-15.7).val()
    for name,x in zip(("iso","aperture","compensation"),(-1,-15,-29)):
        cover = drill(cover, [(x,-3)], 2.4, 5, -21)
        cover = drill(cover, [(x,-3)], 4.5, 1, -20.4)
        switch = box(6,6,3.5,x,-3,-14.35)
        parts[name] = switch.union(cyl(x,-3,-21.1,1.75,5)).val()
    parts["cover"] = drill(cover,holes,1.4,10,-21).val()
    return parts


def bodywork(old=None):
    old = old or fixed()
    parts = {k:v for k,v in old.items() if k not in {*rig(), *pod()}}
    parts.update(controls(old["back"]))
    chassis = cq.Workplane(obj=parts["chassis"])
    for x in (-15,15):
        chassis = chassis.cut(axle(x,6,1.25,4.5,29.25))
    # Blind bosses on the grip. Fasten from the cartridge cavity before loading.
    grip = box(36,59,20,-64,0,39).edges("|Y").fillet(9)
    grip = grip.faces(">Y or <Y").edges().fillet(3)
    cavity = box(30,53,19,-64,0,36.5).edges("|Y").fillet(7)
    grip = grip.cut(cavity)
    for y in (-15,15):
        grip = grip.union(cyl(-64,y,29,4,18))
        grip = grip.cut(cyl(-64,y,28,1.25,11))
        chassis = chassis.cut(cyl(-64,y,25,1.7,6)).cut(cyl(-64,y,25,3,2.4))
    for x in (-72,-68,-64,-60,-56):
        grip = grip.cut(axle(x,49.5,1.15,47))
    parts["grip"] = grip.val()
    parts["thumb"] = box(23,39,7,-63,3,-11.5).edges("|Z").fillet(6).faces("<Z").edges().fillet(3).val()
    for s in (-1,1):
        parts["foot_"+str(s)] = box(26,4,28,62*s,-33,12).edges("|Y").fillet(4).val()
    # Duplicate witness mark at an exposed part of the dial rim.
    r = 67/(4*pi)
    mark = box(.7,1,2.4,45,31,r+8).rotate((45,0,r),(45,1,r),140)
    parts["chassis"] = chassis.cut(mark).val()
    return parts


def assembly(angle=90):
    return {**bodywork(), **finder(), **moving(angle)}


def dims(parts):
    b = cq.Compound.makeCompound(list(parts.values())).BoundingBox()
    return tuple(round(n,2) for n in (b.xlen,b.ylen,b.zlen))


def check(parts):
    for k,v in parts.items():
        assert v.isValid() and len(v.Solids())==1,k
    for (a,u),(b,v) in combinations(parts.items(),2):
        if u.BoundingBox().wrapped.IsOut(v.BoundingBox().wrapped):
            continue
        overlap = u.intersect(v).Volume()
        assert overlap < 1e-5, (a,b,overlap)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    previous = fixed()
    base = bodywork(previous)
    optical = finder()
    # Direct-view air path for the central pupil. Allow for intentional tabs.
    depth = 53.6-EYE[2]
    cone = (cq.Workplane("XY", origin=(EYE[0],EYE[1],EYE[2]+.1))
            .rect(.13,.048).workplane(offset=depth-.1)
            .rect(1.30*depth,.48*depth).loft(ruled=True).val())
    for name, part in {**base, **optical}.items():
        if name not in ("hood","splitter") and not cone.BoundingBox().wrapped.IsOut(part.BoundingBox().wrapped):
            assert cone.intersect(part).Volume()<1e-5, name
    # Hood contributes only the four intentional narrow-format tabs.
    assert cone.intersect(optical["hood"]).Volume() < 7
    check(finder(800))
    print("0.5",dims({**previous,**moving(90)}))
    for angle in (90,0):
        parts = {**base,**optical,**moving(angle)}
        print("0.6",dims(parts))
        if angle:
            check(parts)
        else:
            from rig import validate
            validate(moving(0),{**base,**optical})
        assy = cq.Assembly(name="OpenPan06")
        for key, shape in parts.items():
            assy.add(shape,name=key)
            if angle and key in ("bridge","hood","back","grip","cover","chassis","thumb","foot_1"):
                shape.exportStl(str(OUT/(key+".stl")),angularTolerance=.1)
        path = str(OUT/("panorama.step" if angle else "standard.step"))
        assy.export(path)
        solids = cq.importers.importStep(path).solids().vals()
        assert len(solids)==len(parts) and all(s.isValid() for s in solids)
        print(len(solids),"solids verified")
