"""Screen one donor or one transport per CSV. No fabrication approval."""
import csv
from decimal import Decimal as D, InvalidOperation
from math import hypot
from statistics import stdev
import sys


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def number(row, field):
    n = D(row[field])
    require(n.is_finite(), field)
    return n


def donor(rows):
    require(len(rows) == 3, "need three independent infinity remounts")
    for field in ("sample_id", "lens_version", "datum"):
        require(rows[0][field].strip() and len({r[field] for r in rows}) == 1, field)
    registers = [number(r, "register_mm") for r in rows]
    require(min(registers) > 0 and max(registers)-min(registers) <= D(".03"),
            "invalid register or spread above 0.03 mm")
    for r in rows:
        require(number(r, "sweep_clearance_mm") > number(r, "uncertainty_mm") > 0,
                "insufficient measured clearance")
    return f"mean register {sum(registers)/3:.4f} mm, spread {max(registers)-min(registers)} mm"


def transport(rows):
    stocks = {r["stock"].strip() for r in rows}
    mechanisms = {r["mechanism"] for r in rows}
    require(len(mechanisms) == 1 and mechanisms <= {"roller", "sprocket"}, "one mechanism")
    require(len(rows) == 90 and len(stocks) == 3 and "" not in stocks, "need 3 stocks × 30 pitches")
    pitches = []
    for stock in sorted(stocks):
        for fill in ("low", "mid", "high"):
            group = [r for r in rows if r["stock"].strip() == stock and r["fill"] == fill]
            require(len(group) == 10 and {int(r["index"]) for r in group} == set(range(1,11)),
                    f"{stock} {fill} needs pitches 1–10")
            values = [number(r, "pitch_mm") for r in group]
            require(all(r["clean"] == "yes" for r in group), f"damage or jam in {stock} {fill}")
            require(min(values) >= D("66.5") and max(values) <= D("67.5")
                    and stdev(values) <= D(".15"), f"pitch failure in {stock} {fill}")
            pitches.extend(values)
    require(stdev(pitches) <= D(".15"), "overall pitch deviation exceeds 0.15 mm")
    return f"90 pitches, range {min(pitches)}–{max(pitches)} mm, sample SD {stdev(pitches):.4f} mm"


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print(f"Required circle {hypot(65,24):.2f} mm. Crop full-frame to 36 × {36*24/65:.2f} mm.")
        for focal in (45, 47, 50):
            print(f"{focal} mm panorama -> {36*focal/65:.2f} mm Sony preview")
        print("14 perforations × 4.75 mm = 66.50 mm. Margin to lower limit = 0 mm.")
    elif len(sys.argv) == 3 and sys.argv[1] in ("donor", "transport"):
        try:
            with open(sys.argv[2], newline="") as f:
                rows = list(csv.DictReader(f))
            print((donor if sys.argv[1] == "donor" else transport)(rows))
        except (InvalidOperation, ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
            sys.exit(f"Hold for review — {exc}")
    else:
        sys.exit("usage: qualify.py [donor|transport measurements.csv]")
