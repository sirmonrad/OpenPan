"""Projected obscuration by a conservative barrel envelope at the nominal eye."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from handheld import EYE_X, EYE_Z, START, END, RADIUS, OUT, frame, FRAME_Z


def boundary(x, height):
    # Project upper circular silhouette from every axial slice to the frame.
    edge = np.full_like(x, -np.inf)
    for z in np.linspace(START, END, 281):
        scale = (z-EYE_Z)/(FRAME_Z-EYE_Z)
        radicand = RADIUS**2 - (EYE_X+x*scale)**2
        y = (np.sqrt(np.maximum(0, radicand))-height)/scale
        edge = np.maximum(edge, np.where(radicand >= 0, y, -np.inf))
    return edge


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    fig, axes = plt.subplots(2, 1, figsize=(9, 8))
    fig.subplots_adjust(left=.06, right=.94, top=.86, bottom=.10, hspace=.36)
    fig.text(.5,.94,"OPENPAN    /    50 mm sight study", ha="center", size=18, weight="bold")
    w, h = frame(50)
    x = np.linspace(-w/2, w/2, 2001)
    for ax, height in zip(axes, (54,84)):
        edge = np.clip(boundary(x, height), -h/2, h/2)
        hidden = 100*np.trapezoid(edge+h/2, x)/(w*h)
        print(height, round(hidden,2), "percent hidden")
        ax.set(xlim=(-w/2,w/2),ylim=(-h/2,h/2),aspect="equal",xticks=[],yticks=[])
        ax.set_facecolor("#e6f4f2")
        for sign in (-1,1):
            ax.axvline(sign*w/6,color="white",lw=2)
            ax.axhline(sign*h/6,color="white",lw=2)
        ax.fill_between(x,-h/2,edge,color="#bb522f",linewidth=0)
        ax.plot(0,0,"+",color="#155c5b",ms=15)
        ax.set_title(f"Eye height {height} mm    /    {hidden:.1f}% of sight area hidden",loc="left",pad=9)
    fig.text(.5,.04,"Orange shows obstruction at the sight only. Assumed Ø92 mm barrel from Z 54 to 124 mm.",ha="center")
    fig.savefig(OUT/"visibility.png",dpi=140)


if __name__ == "__main__":
    main()
