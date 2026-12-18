"""Cross-section (one film edge) of 0.8 gate rail from STEP probe vs ISO 1007 film features."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "out"
fig, ax = plt.subplots(figsize=(7, 2.8))
# ISO 1007: width 34.95, perf 2.80 across, edge-to-perf 2.00 -> perf band 12.675..15.475 from centre
ax.add_patch(plt.Rectangle((0, -0.14), 17.475, 0.14, color="#c9a227", alpha=.6, label="film (ISO 1007, half width 17.475)"))
ax.add_patch(plt.Rectangle((12.675, -0.14), 2.8, 0.14, color="white", ec="k", lw=.6, label="perforation band 12.675-15.475"))
ax.add_patch(plt.Rectangle((12.0, 0.0), 1.5, 1.5, color="#888", label="rail land |y| 12.0-13.5 (probed 1.5 mm)"))
ax.add_patch(plt.Rectangle((18.0, 0.0), 2.0, 1.5, color="#888"))
ax.add_patch(plt.Rectangle((12.3, 0.0), 1.0, 0.35, color="#4a6fa5", alpha=.8, label="metering roller band 12.3-13.3, emulsion side (at x=+45, projected)"))
ax.add_patch(plt.Rectangle((12.3, -0.54), 1.0, 0.4, color="#9bb7d4", label="idler band 12.3-13.3 on base side (at x=+45, projected)"))
ax.axvline(12.0, color="k", lw=.5, ls=":"); ax.text(6, 0.5, "image 24 mm tall\n(|y| < 12)", ha="center", fontsize=7)
ax.text(15.8, 1.0, "closed slot\n|x|<34", fontsize=7, ha="center")
ax.set_xlim(0, 21); ax.set_ylim(-0.6, 2.0); ax.set_xlabel("distance from film centreline y (mm)")
ax.set_ylabel("z (mm, + toward lens)")
ax.set_title("OpenPan 0.8 gate, x = 0 section: lands and roller band overlap the perforation band", fontsize=8)
ax.legend(fontsize=6, loc="upper left"); fig.tight_layout(); fig.savefig(OUT / "fig_gate_section.png", dpi=150)
