"""Orthographic exploded rear view using a software depth buffer."""
import sys
import numpy as np
from PIL import Image
from model import OUT, build


def unit(v):
    return v / np.linalg.norm(v)


eye = unit(np.array([310, 245, -270]))
right = unit(np.cross([0, 1, 0], eye))
basis = np.array([right, np.cross(right, eye), eye]).T
light = unit(np.array([-.35, -.55, .8]))
depth = np.full((2200, 3600), -np.inf)
rgb = np.full((*depth.shape, 3), [236, 241, 241], dtype=np.uint8)


def draw(triangle, color):
    a, b, c = triangle
    u, v = b-a, c-a
    normal = np.cross(u, v)
    if normal[2] <= 1e-8:
        return
    x, y = np.maximum(0, triangle.min(axis=0)[:2].astype(int))
    end_x, end_y = np.minimum(depth.shape[::-1], triangle.max(axis=0)[:2].astype(int)+1)
    if x >= end_x or y >= end_y:
        return
    j, i = np.ogrid[y:end_y, x:end_x]
    s = ((i-a[0])*v[1] - (j-a[1])*v[0])/normal[2]
    t = ((j-a[1])*u[0] - (i-a[0])*u[1])/normal[2]
    z = a[2] + s*u[2] + t*v[2]
    region = depth[y:end_y, x:end_x]
    use = (s >= -1e-8) & (t >= -1e-8) & (s+t <= 1.00000001) & (z > region)
    region[use] = z[use]
    shade = .42 + .58*max(0, unit(normal) @ light)
    rgb[y:end_y, x:end_x][use] = np.array(color)*shade


if "--masks" in sys.argv:
    from PIL import ImageDraw, ImageFont
    sys.path.insert(0, str(OUT.parents[1]/"formats"))
    from masks import moving
    eye = unit(np.array([.22, .39, 1]))
    right = unit(np.cross([0, 1, 0], eye))
    basis = np.array([right, np.cross(right, eye), eye]).T
    gate = build()["gate"]
    for column, angle in enumerate((0, 90)):
        for name, solid in {"gate":gate, **moving(angle)}.items():
            color = (54,91,110)
            if name.startswith("blade"):
                color = (255,150,61)
            if name.startswith("lever"):
                color = (56,179,173)
            vertices, faces = solid.tessellate(.03, .15)
            xyz = np.array([v.toTuple() for v in vertices])
            projected = xyz @ basis * 19 + [900+1800*column, 890, 0]
            for face in faces:
                draw(projected[list(reversed(face))], color)
    image = Image.fromarray(rgb[:1810]).resize((1800,905), Image.Resampling.LANCZOS)
    labels = ImageDraw.Draw(image)
    font = ImageFont.truetype("DejaVuSans.ttf", 36)
    for x, text in [(450, "36 mm   /   levers inward"), (1350, "65 mm   /   levers forward")]:
        labels.text((x, 62), text, font=font, anchor="mm", fill="#183847")
    image.save(OUT.parents[1]/"formats"/"positions.png")
    sys.exit()

panel = "--panel" in sys.argv
installed = panel or "--finder" in sys.argv
parts = build()
if installed:
    sys.path.insert(0, str(OUT.parents[1]/"finder"))
    from rig import rig
    parts.update(rig())
    if panel:
        sys.path.insert(0, str(OUT.parents[1]/"controller"))
        from housing import pod
        parts.update(pod())

for name, solid in parts.items():
    offsets = dict(back=-146, door_seal=-129, pressure_plate=-88, gate=-42, lens_board=27, press_adapter=40, idler=-97, idler_pin=-97)
    dz = -110 if "pad" in name else offsets.get(name, 0)
    color = (54, 91, 110)
    if name in ("gate", "wind_knob", "take_up", "index", "rewind", "door_seal"):
        color = (255, 150, 61)
    elif name in ("pressure_plate", "lens_board", "press_adapter") or name.endswith("guide"):
        color = (56, 179, 173)
    elif name == "back":
        color = (124, 151, 164)
    if installed:
        dz = 0
        if name in ("mirror", "splitter"):
            color = (122, 224, 217)
        if name in ("pivot", "rocker", "iso", "aperture", "compensation"):
            color = (255, 150, 61)
    if name == "display":
        color = (15, 29, 34)
    if name == "cover":
        color = (46, 118, 128)
    vertices, faces = solid.tessellate(.03, .15)
    xyz = np.array([v.toTuple() for v in vertices]) + [0, 0, dz+26]
    if installed:
        xyz -= [0, 25, 40]
    projected = xyz @ basis * (11.8 if installed else 9.6) + [1800, 1100, 0]
    for face in faces:
        draw(projected[list(reversed(face))], color)
Image.fromarray(rgb).resize((1800, 1100), Image.Resampling.LANCZOS).save(OUT.parents[1]/("controller" if panel else "finder")/"installed.png" if installed else OUT.parent/"assembly.png")
