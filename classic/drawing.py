"""Generate a vector inspection sheet for the one-piece gate."""
from pathlib import Path
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

out = Path(os.getenv("OPENPAN_CHECK_OUT", Path(__file__).parent / "out"))
out.mkdir(exist_ok=True, parents=True)
fig = plt.figure(figsize=(11.69, 8.27))
ink, blue = "#152b40", "#006865"
fig.text(.06, .91, "OPENPAN   /   CLASSIC     +     G01", color=blue, weight="bold", size=14)
fig.text(.06, .845, "One-piece film gate", size=26, color=ink)
fig.text(.94, .91, "0.9   /   QUOTE & INSPECTION   /   mm   /   NTS", ha="right", color=ink)
a = fig.add_axes([.04,.28,.59,.56], aspect="equal")
a.set(xlim=(-49,49), ylim=(-34,34))
a.axis("off")
a.add_patch(Rectangle((-39.5,-23.5),79,47,fc="#e9eef1",ec=ink))
a.add_patch(Rectangle((-32.5,-12),65,24,fc="white",ec=ink))
for sign in (-1,1):
    a.add_patch(Rectangle((-39.5,sign*15.75-2.25),79,4.5,fc="#9cdbcf",ec=blue))
    for x in (-36,36):
        a.add_patch(Circle((x,sign*20.75),1.4,fc="white",ec=ink))
        a.plot([x,x],[sign*18.6,sign*23],color=ink,lw=.5)
        a.plot([x-2,x+2],[sign*20.75]*2,color=ink,lw=.5)
for w,y,label in [(39.5,28,"79"),(32.5,0,"65 ±0.05"),(36,-28,"72 hole centres")]:
    a.annotate("", (w,y), (-w,y), arrowprops=dict(arrowstyle="<->",color=ink))
    a.text(0,y,label,ha="center",va="center",backgroundcolor="white",color=ink)
for x,h,label in [(-44,23.5,"47"),(24,12,"24 ±0.05"),(44,20.75,"41.50")]:
    a.annotate("", (x,h), (x,-h), arrowprops=dict(arrowstyle="<->",color=ink))
    a.text(x,0,label,rotation=90,ha="center",va="center",backgroundcolor="white",color=ink)
a.text(0,-32,"Film side   /   X along travel   /   aperture centred",ha="center",color=ink)
fig.text(.65,.77,"FINISHED ALUMINIUM",color=blue,weight="bold")
fig.text(.65,.725,"""3.00 ±0.02 thick, Z = 0 at film
4 × Ø2.80 through, no counterbores
X ±36.00    Y ±20.75 from centre
M2.5 × 8, head ≤ Ø4.50 × 2.50

Both tinted bands run edge to edge
Width 4.50 centred at Y ±15.75
Depth 0.60 from film face
Support lands 1.50 each side
Clamped coplanarity ≤0.02""",va="top",linespacing=1.6,color=ink,size=11)
fig.text(.06,.22,"SECTION THROUGH UPPER LAND    /    depth exaggerated",color=blue,weight="bold")
b = fig.add_axes([.06,.08,.51,.11])
b.fill([12,13.5,13.5,18,18,23.5,23.5,12],[0,0,.6,.6,0,0,3,3],color="#c5dadf",ec=ink)
b.set(xticks=[12,13.5,18,23.5],yticks=[0,.6,3],ylim=(3.25,-.2))
b.spines[:].set_visible(False)
b.tick_params(length=0)
fig.text(.65,.22,"INSPECTION",color=blue,weight="bold")
fig.text(.65,.18,"""Polish lands and remove burrs.
Keep edge breaks outside the image.
Verify flatness after finish and clamping.
Agree unspecified tolerances before cutting.""",va="top",linespacing=1.55,color=ink)
fig.savefig(out/"gate.pdf",metadata={"CreationDate":None})
