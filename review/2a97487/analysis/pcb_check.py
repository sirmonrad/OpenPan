"""Independent connectivity and clearance check of controller/panel.kicad_pcb.

Does not use KiCad. Parses the S-expression, computes absolute pad centres
(footprint rotation applied), builds a copper connectivity graph from tracks and
through-hole pads, and compares the resulting electrical islands with the net
names assigned in the file. Also performs a coarse different-net clearance check.
Usage: python -I pcb_check.py <kicad_pcb>
"""
import sys, math, re, itertools


def parse(text):
    tokens = re.findall(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+', text)
    stack = [[]]
    for t in tokens:
        if t == "(":
            stack.append([])
        elif t == ")":
            node = stack.pop(); stack[-1].append(node)
        else:
            stack[-1].append(t.strip('"'))
    return stack[0][0]


def find(node, key):
    return [c for c in node if isinstance(c, list) and c and c[0] == key]


def first(node, key):
    r = find(node, key); return r[0] if r else None


tree = parse(open(sys.argv[1]).read())
NETS = {n[1]: n[2] for n in find(tree, "net")}
pads = []  # (ref, padnum, net, x, y, rx, ry)
for fp in find(tree, "footprint"):
    at = first(fp, "at"); fx, fy = float(at[1]), float(at[2]); rot = float(at[3]) if len(at) > 3 else 0.0
    ref = None
    for p in find(fp, "property"):
        if p[1] == "Reference": ref = p[2]
    for pad in find(fp, "pad"):
        pat = first(pad, "at"); px, py = float(pat[1]), float(pat[2])
        a = math.radians(rot)
        # KiCad: positive rotation is counter-clockwise on screen with y pointing down
        x = fx + px * math.cos(a) + py * math.sin(a)
        y = fy - px * math.sin(a) + py * math.cos(a)
        size = first(pad, "size"); net = first(pad, "net")
        pads.append((ref, pad[1], net[2] if net else "", x, y, float(size[1]) / 2, float(size[2]) / 2, pad[2]))
segs = []
for s in find(tree, "segment"):
    st, en = first(s, "start"), first(s, "end")
    segs.append(((float(st[1]), float(st[2])), (float(en[1]), float(en[2])), float(first(s, "width")[1]),
                 first(s, "layer")[1], NETS[first(s, "net")[1]]))

# union-find over pads and segments
parent = {}
def f(a):
    parent.setdefault(a, a)
    while parent[a] != a:
        parent[a] = parent[parent[a]]; a = parent[a]
    return a
def u(a, b): parent[f(a)] = f(b)

def on_pad(pt, pad):
    return abs(pt[0] - pad[3]) <= pad[5] + 1e-6 and abs(pt[1] - pad[4]) <= pad[6] + 1e-6

def dist_pt_seg(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    t = 0 if dx == dy == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))

for i, s in enumerate(segs):
    for j, p in enumerate(pads):
        if p[7] in ("thru_hole", "smd") and (on_pad(s[0], p) or on_pad(s[1], p)):
            u(("s", i), ("p", j))
    for k, t in enumerate(segs[:i]):
        if s[3] == t[3] and min(dist_pt_seg(e, t[0], t[1]) for e in s[:2]) <= (s[2] + t[2]) / 2 - 1e-6:
            u(("s", i), ("s", k))
# Same-numbered pads inside one switch footprint are internally connected in the part
for (a, pa), (b, pb) in itertools.combinations(enumerate(pads), 2):
    if pa[0] == pb[0] and pa[1] == pb[1] and pa[0].startswith("SW"):
        u(("p", a), ("p", b))

islands = {}
for j, p in enumerate(pads):
    if p[7] == "np_thru_hole" or not p[2]:
        continue
    islands.setdefault(f(("p", j)), set()).add((p[2], f"{p[0]}.{p[1]}"))
print("Electrical islands (net names present on pads in each copper island):")
problems = 0
for k, members in islands.items():
    names = {m[0] for m in members}
    flag = "  <-- SHORT between nets" if len(names) > 1 else ""
    problems += bool(flag)
    print(f"  {sorted(names)} : {sorted(m[1] for m in members)}{flag}")
by_net = {}
for k, members in islands.items():
    for n, _ in members:
        by_net.setdefault(n, set()).add(k)
for n, ks in by_net.items():
    if len(ks) > 1:
        problems += 1
        print(f"  UNROUTED: net {n} split into {len(ks)} islands")
# coarse clearance: different-net segments on the same layer
CLR = 0.2
for (i, s), (k, t) in itertools.combinations(enumerate(segs), 2):
    if s[3] != t[3] or s[4] == t[4]:
        continue
    d = min(dist_pt_seg(s[0], *t[:2]), dist_pt_seg(s[1], *t[:2]), dist_pt_seg(t[0], *s[:2]), dist_pt_seg(t[1], *s[:2]))
    if d - (s[2] + t[2]) / 2 < CLR:
        problems += 1; print("  CLEARANCE seg/seg", s[4], t[4], round(d, 3))
for i, s in enumerate(segs):
    for p in pads:
        if p[2] and p[2] != s[4] and p[7] != "np_thru_hole":
            d = dist_pt_seg((p[3], p[4]), s[0], s[1]) - max(p[5], p[6]) - s[2] / 2
            if d < CLR:
                problems += 1; print("  CLEARANCE seg/pad", s[4], f"{p[0]}.{p[1]}({p[2]})", round(d, 3))
print("components:", sorted({p[0] for p in pads}))
print("problems found:", problems)
