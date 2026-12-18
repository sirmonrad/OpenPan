"""Independent engineering calculations for the OpenPan 0.8 review.

Run from the repository root: python review/2a97487/analysis/calcs.py
Writes review/2a97487/out/calcs.json and out/fig_*.png.

Every input that is an ASSUMPTION (not measured, not from a cited standard)
is labelled with the prefix A_ so readers can see what drives each result.
No value in this file is a measurement of OpenPan hardware: none exists.
"""
import json
import math
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent.parent / "out"
OUT.mkdir(exist_ok=True)
RNG = np.random.default_rng(20261218)
R = {}

# ---------------------------------------------------------------- 1. focus tolerance
# Image-side depth of focus (one side) = N * c.  Object-side focus tolerance in
# dioptres (1/m) for a lens of focal length f (mm): dV = N*c/f^2 * 1000.
LENSES = {"30/5.6": (30, 5.6), "45/4": (45, 4.0), "50/6.3": (50, 6.3), "90/4": (90, 4.0)}
COCS = (0.030, 0.020, 0.015, 0.010)
dof = {}
for name, (f, n) in LENSES.items():
    dof[name] = {}
    for c in COCS:
        dof[name][f"c={c}"] = {
            "one_side_depth_of_focus_mm": round(n * c, 4),
            "object_space_tolerance_dioptre": round(n * c / f**2 * 1000, 5),
        }
R["depth_of_focus"] = dof

# Error budget against the strict c = 0.015 mm (a 65x24 negative printed to
# ~100 cm wide is enlarged ~15x; 0.015 mm keeps ~1 arcmin at normal viewing).
# The contributors are ASSUMPTIONS for a PA12 body at f/6.3.
A_budget = {
    "film flatness in gate (pressure plate, curl) 1-sigma": 0.020,
    "registration after shim calibration (granularity 0.05 -> uniform +-0.025) 1-sigma": 0.025 / math.sqrt(3),
    "measurement of register on ground glass 1-sigma": 0.010,
    "PA12 thermal over +-15 K about calibration (26 mm path, 1.0e-4/K) 1-sigma": 26 * 1.0e-4 * 15 / math.sqrt(3),
    "PA12 moisture 0.1% swelling on 26 mm 1-sigma": 26 * 0.001 / math.sqrt(3),
    "mount reseat repeatability 1-sigma": 0.010,
    "board/lens moment tilt at film edge (0.3 mrad x 32.5 mm) 1-sigma": 0.3e-3 * 32.5 / math.sqrt(3),
}
rss = math.sqrt(sum(v**2 for v in A_budget.values()))
R["focus_budget_50_6.3"] = {
    "contributors_mm": {k: round(v, 4) for k, v in A_budget.items()},
    "rss_1sigma_mm": round(rss, 4),
    "two_sigma_mm": round(2 * rss, 4),
    "allowance_f6.3_c0.030_mm": round(6.3 * 0.030, 4),
    "allowance_f6.3_c0.015_mm": round(6.3 * 0.015, 4),
    "allowance_f4_c0.015_mm": round(4 * 0.015, 4),
}

# Monte Carlo of the registration stack (PA12 printed path), 200k builds.
n = 200_000
shim_res = RNG.uniform(-0.025, 0.025, n)
meas = RNG.normal(0, 0.010, n)
dT = RNG.uniform(-15, 15, n)          # temperature around calibration (K)
therm = 26 * 1.0e-4 * dT
moist = 26 * RNG.uniform(-0.001, 0.001, n)
creep = -np.abs(RNG.normal(0, 0.010, n))   # A_ creep under screw preload, one-sided
flat = RNG.normal(0, 0.020, n)
reseat = RNG.normal(0, 0.010, n)
total = shim_res + meas + therm + moist + creep + flat + reseat
R["registration_monte_carlo"] = {
    "n": n,
    "p95_abs_mm": round(float(np.percentile(np.abs(total), 95)), 4),
    "p99_abs_mm": round(float(np.percentile(np.abs(total), 99)), 4),
    "fraction_within_f6.3_c0.030 (0.189)": round(float(np.mean(np.abs(total) < 0.189)), 4),
    "fraction_within_f6.3_c0.015 (0.0945)": round(float(np.mean(np.abs(total) < 0.0945)), 4),
    "fraction_within_f4_c0.015 (0.060)": round(float(np.mean(np.abs(total) < 0.060)), 4),
    "fraction_within_f4_c0.010 (0.040)": round(float(np.mean(np.abs(total) < 0.040)), 4),
    "note": "Assumed PA12 CTE 1.0e-4/K over a 26 mm printed path; worst case thermal alone is "
            f"{26*1.0e-4*15:.3f} mm for 15 K; aluminium (23e-6/K) would be {26*23e-6*15:.4f} mm.",
}
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.hist(total, bins=200, color="#4a6fa5")
for x, lab in ((0.189, "f/6.3 c0.030"), (0.0945, "f/6.3 c0.015"), (0.060, "f/4 c0.015")):
    ax.axvline(x, color="k", lw=0.8, ls="--"); ax.axvline(-x, color="k", lw=0.8, ls="--")
    ax.text(x, ax.get_ylim()[1] * 0.9, lab, rotation=90, fontsize=7, ha="right")
ax.set_xlabel("film-plane focus error (mm), assumed PA12 stack")
ax.set_ylabel("builds")
ax.set_title("Registration Monte Carlo (assumptions, not measurements)", fontsize=9)
fig.tight_layout(); fig.savefig(OUT / "fig_registration_mc.png", dpi=150); plt.close(fig)

# Tilt: lens board deflection under lens moment.  Mamiya Press 50/6.3 = 610 g
# (Mamiya 1976 catalogue).  Centre of mass assumed 35 mm in front of board.
m = 0.610
arm = 0.035
M_static = m * 9.81 * arm
R["lens_moment"] = {
    "static_Nm": round(M_static, 3),
    "dynamic_3g_Nm": round(3 * M_static, 3),
    "tilt_limit_mrad_for_0.03mm_at_32.5mm": round(0.03 / 32.5 * 1000, 3),
    "tilt_limit_mrad_for_0.03mm_at_12mm": round(0.03 / 12 * 1000, 3),
}
# Front web: cad/model.py cuts a 156 x 51 rear cavity leaving a 3 mm front web
# with a 68 x 34 opening, so the web strips above and below the opening span
# (51-34)/2 = 8.5 mm between opening and side wall.  The lens moment is
# reacted as a force couple on these two strips (fixed-guided beams).
E_pa12 = 1.7e9   # A_ MJF PA12 tensile modulus ~1.7-1.8 GPa (HP datasheet range)
t, span, b = 0.003, 0.0085, 0.100   # b: A_ effective strip length along x
h = 0.034 + span                    # lever between strip load lines
I = b * t**3 / 12
F = M_static / h
delta = F * span**3 / (12 * E_pa12 * I)
theta = 2 * delta / h
R["front_web_rotation"] = {
    "assumptions": "two 3 mm PA12 strips, 8.5 mm span, 100 mm effective length, fixed-guided, E=1.7 GPa",
    "couple_force_N": round(F, 2),
    "static_rotation_mrad": round(theta * 1000, 4),
    "dynamic_3g_rotation_mrad": round(3 * theta * 1000, 4),
    "edge_defocus_3g_mm_at_32.5": round(3 * theta * 32.5, 5),
    "conclusion": "Plate bending is not limiting; the screw joints (M3 thread-formed into 3 mm PA12, "
                  "bonded adapter) and creep of preload are, and cannot be computed without test data.",
}

# ---------------------------------------------------------------- 2. image circle & falloff
def half_diag(w, h): return math.hypot(w / 2, h / 2)
ic = {}
for fmt, (w, h) in {"65x24": (65, 24), "36x24": (36, 24)}.items():
    hd = half_diag(w, h)
    ic[fmt] = {"diagonal_mm": round(2 * hd, 2),
               "required_IC_with_1mm_decentre_and_2mm_margin": round(2 * hd + 2 + 2, 1)}
    for name, (f, _) in {"30": (30, 0), "45": (45, 0), "50": (50, 0), "55": (55, 0), "90": (90, 0)}.items():
        ang = math.degrees(math.atan(hd / f))
        ic[fmt][f"{name}mm"] = {"corner_field_deg": round(ang, 1),
                                "cos4_corner_EV": round(math.log2(math.cos(math.radians(ang))**4), 2),
                                "horizontal_FOV_deg": round(2 * math.degrees(math.atan(w / 2 / f)), 1)}
R["image_circle"] = ic

# ---------------------------------------------------------------- 3. mask penumbra
# Mask edge at height z in front of film, exit pupil diameter d at distance D.
# Blur width on film = d*z/(D - z); projected edge = x_mask * D/(D - z).
# Exit pupil of the Mamiya Press 50/6.3 is NOT published: D is swept.
pen = []
for D in (25, 30, 40, 50, 60):
    for N in (6.3, 8, 11, 16, 22):
        d = 50 / N                     # A_ exit pupil ~ entrance pupil (symmetric Biogon type)
        for z in (0.3, 1.5, 5.0):
            blur = d * z / (D - z)
            pen.append({"D_exit_pupil_mm": D, "N": N, "mask_height_mm": z,
                        "penumbra_mm": round(blur, 3),
                        "edge_scale": round(D / (D - z), 4),
                        "edge_shift_at_18mm_mm": round(18 * (D / (D - z) - 1), 3)})
R["mask_penumbra"] = pen
# focus-dependent shift: at 1 m focus the lens racks out ~2.6 mm (50 mm lens)
ext = 50**2 / (1000 - 50)
R["mask_focus_shift"] = {
    "extension_at_1m_50mm_mm": round(ext, 3),
    "note": "Exit pupil moves forward by the helicoid extension; with z=5 mm the projected edge "
            "position changes by 18*z*(1/(D-z)-1/(D+ext-z)) mm.",
    "edge_change_D30_mm": round(18 * 5 * (1 / (30 - 5) - 1 / (30 + ext - 5)), 3),
    "edge_change_D40_mm": round(18 * 5 * (1 / (40 - 5) - 1 / (40 + ext - 5)), 3),
}
fig, ax = plt.subplots(figsize=(6, 3.2))
for D in (30, 40, 50):
    Ns = np.linspace(6.3, 22, 50)
    ax.plot(Ns, 50 / Ns * 5 / (D - 5), label=f"z=5 mm, D={D}")
    ax.plot(Ns, 50 / Ns * 0.3 / (D - 0.3), ls=":", label=f"z=0.3 mm, D={D}")
ax.axhline(2.0, color="k", lw=0.8, ls="--"); ax.text(20, 2.05, "2 mm frame gap", fontsize=7, ha="right")
ax.set_xlabel("f-number"); ax.set_ylabel("mask penumbra on film (mm)")
ax.set_title("Mask edge blur vs exit-pupil distance D (pupil = f/N, assumed)", fontsize=9)
ax.legend(fontsize=6, ncol=2); fig.tight_layout(); fig.savefig(OUT / "fig_mask_penumbra.png", dpi=150); plt.close(fig)

# ---------------------------------------------------------------- 4. rangefinder
BASE, MAG, ARM = 56.0, 1.0, 20.0
EBL = BASE * MAG
k_tip = 0.559 / 1.0       # mm of tip travel per dioptre (repo finder/optics.py at 1 m)
rf = {"EBL_mm": EBL, "Mamiya_Press_EBL_mm (60 x 0.66)": 39.6,
      "Leica_M_0.72_EBL_mm": round(69.25 * 0.72, 1)}
for name, (f, N) in LENSES.items():
    for c in (0.030, 0.015):
        tol_d = N * c / f**2 * 1000            # dioptre
        rf[f"{name} c={c}"] = {
            "required_dioptre": round(tol_d, 4),
            "RF_resolution_dioptre_1arcmin": round(2.909e-4 / (EBL / 1000), 4),
            "RF_resolution_dioptre_20arcsec_vernier": round(0.97e-4 / (EBL / 1000), 4),
            "allowed_tip_error_um (20 mm arm, 0.559 mm/dioptre)": round(tol_d * k_tip * 1000, 1),
        }
R["rangefinder"] = rf

# ---------------------------------------------------------------- 5. film transport
# Roller r chosen so 2 turns = 67 mm: r = 67/(4*pi)
r = 67 / (4 * math.pi)
tr = {"roller_radius_mm": round(r, 4),
      "travel_sensitivity_mm_per_mm_radius_for_67mm": round(67 / r, 3)}
tr["radius_window_for_+-0.5mm"] = round(0.5 / (67 / r), 4)
for t_film in (0.11, 0.125, 0.14):
    tr[f"full_wrap_neutral_axis_offset_t={t_film}_mm"] = round(67 * (t_film / 2) / r, 3)
tr["POM_thermal_30K_mm_per_frame"] = round(67 * 110e-6 * 30, 3)
tr["slip_for_0.5mm_error_percent"] = round(0.5 / 67 * 100, 2)
tr["AS5600_lsb_mm"] = round(33.5 / 4096, 4)
tr["AS5600_INL_1deg_mm"] = round(33.5 / 360, 4)

# Monte Carlo of inter-frame gaps for the 0.8 (manual stop within +-0.5 window)
def gap_mc(nseq=20000):
    seqs = {}
    sys_err = RNG.normal(0, 0.15, nseq)      # A_ residual calibration error per roll (mm per 67 mm)
    for label, pattern in {"65-65": [65] * 21, "36-36": [36] * 37,
                           "mixed_random": None}.items():
        gaps = []
        for i in range(nseq):
            fmts = pattern or list(RNG.choice([36, 65], size=28))
            for a, b in zip(fmts[:-1], fmts[1:]):
                nominal = (a + b) / 2 + 2
                stop = RNG.uniform(-0.5, 0.5)                 # where the user stops inside window
                slip = abs(RNG.normal(0, 0.003)) * nominal    # A_ slip makes film travel more
                cal = sys_err[i] * nominal / 67
                mask_edge = RNG.normal(0, 0.15, 2)            # A_ mask edge/penumbra variability
                g = 2 + stop + slip + cal - mask_edge.sum() / 2
                gaps.append(g)
        g = np.array(gaps)
        seqs[label] = {"mean_gap": round(float(g.mean()), 3), "p_overlap(gap<0)": float(np.mean(g < 0)),
                       "p_gap<0.5": round(float(np.mean(g < 0.5)), 4), "p_gap>3.5": round(float(np.mean(g > 3.5)), 4)}
    return seqs
tr["gap_monte_carlo"] = gap_mc(4000)

# Roll yield.  ISO 1007 does not fix the usable length; 36-exposure rolls are
# nominally ~1.58-1.65 m including leader (manufacturer data varies).
yield_ = {}
for usable in (1380, 1420, 1460):
    yield_[f"usable_{usable}mm"] = {"pans_67": usable // 67, "36x24_38": usable // 38,
                                   "mixed_half": int(usable // ((67 + 38) / 2))}
R["roll_yield"] = yield_
# take-up spool diameter
D0, tf = 14.0, 0.14
for L in (1000, 1500, 1650):
    yield_[f"takeup_diameter_after_{L}mm"] = round(math.sqrt(D0**2 + 4 * L * tf / math.pi), 2)
# torque at roller due to film tension: cassette drag ~0.1-0.3 N (A_)
tr["cassette_drag_N_assumed"] = "0.1-0.3"
tr["wind_torque_at_D21_Nmm_for_0.3N"] = round(0.3 * 21 / 2, 2)
R["transport"] = tr

# ---------------------------------------------------------------- 6. metering
# BH1750: 1 count = 1/1.2 lx in H-res mode at default MTreg (datasheet).
lux_max = 65535 / 1.2
R["metering"] = {
    "saturation_lux": round(lux_max),
    "EV100_at_saturation (C=250 incident)": round(math.log2(lux_max * 100 / 250), 2),
    "EV100_sunny_16": 15,
    "direct_sun_lux_typ": "~100000",
    "note": "MTreg reduction to 31 extends range ~2.2x (datasheet); not implemented in panel.py.",
}

# ---------------------------------------------------------------- 7. cost scaling
# Indicative only.  Unit costs below are ASSUMPTIONS based on public price
# lists and typical quantity breaks, NOT quotations.
A_cost = {  # item: (qty1 price, learning exponent b where unit(n) = p1 * n**b, floor)
    "MJF/SLS PA12 parts (chassis, back, door, grip)": (180, -0.12, 60),
    "machined aluminium gate + spacer (CNC/laser)": (120, -0.30, 12),
    "machined lens receiver/adapter + shims": (110, -0.28, 15),
    "metering roller/idler (turned, ground)": (55, -0.30, 6),
    "donor Mamiya Press 50/6.3 (used market)": (450, 0.0, 450),   # does not scale
    "electronics (Pico, AS5600, BH1750, OLED, PCB, switches)": (45, -0.15, 18),
    "fasteners, felts, foam, springs, seals": (25, -0.20, 6),
    "external finder / viewfinder": (60, -0.10, 30),
    "assembly + calibration labour (h x rate)": (240, -0.25, 40),
}
costs = {}
for q in (1, 10, 50, 100, 500):
    row = {k: max(p * q**b, fl) for k, (p, b, fl) in A_cost.items()}
    costs[q] = {"items": {k: round(v) for k, v in row.items()}, "total": round(sum(row.values())),
                "total_ex_lens": round(sum(v for k, v in row.items() if "donor" not in k))}
R["cost_scaling_estimate"] = costs

(OUT / "calcs.json").write_text(json.dumps(R, indent=1))
print(json.dumps({k: R[k] for k in ("focus_budget_50_6.3", "registration_monte_carlo", "lens_moment",
                                    "front_web_rotation", "mask_focus_shift", "metering")}, indent=1))
print(json.dumps(R["transport"], indent=1))
print(json.dumps(R["roll_yield"], indent=1))
print({q: (c["total"], c["total_ex_lens"]) for q, c in costs.items()})
print(json.dumps(R["rangefinder"], indent=1))
print(json.dumps(R["image_circle"], indent=1))
