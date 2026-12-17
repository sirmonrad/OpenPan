"""Orthographic exploded rear view using a software depth buffer."""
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


for name, solid in build().items():
    offsets = dict(back=-146, door_seal=-129, pressure_plate=-88, gate=-42, lens_board=27, press_adapter=40, idler=-97, idler_pin=-97)
    dz = -110 if "pad" in name else offsets.get(name, 0)
    color = (54, 91, 110)
    if name in ("gate", "wind_knob", "take_up", "index", "rewind", "door_seal"):
        color = (255, 150, 61)
    elif name in ("pressure_plate", "lens_board", "press_adapter") or name.endswith("guide"):
        color = (56, 179, 173)
    elif name == "back":
        color = (124, 151, 164)
    vertices, faces = solid.tessellate(.03, .15)
    xyz = np.array([v.toTuple() for v in vertices]) + [0, 0, dz+26]
    projected = xyz @ basis * 9.6 + [1800, 1100, 0]
    for face in faces:
        draw(projected[list(reversed(face))], color)
Image.fromarray(rgb).resize((1800, 1100), Image.Resampling.LANCZOS).save(OUT.parent/"assembly.png")
