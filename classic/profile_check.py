"""Conservative eye-height bound from a stepped bounding envelope."""
import csv
from math import isfinite
import sys


def minimum_height(rows, focal):
    if not rows or len({r["sample_id"] for r in rows}) != 1 or not rows[0]["sample_id"].strip():
        raise ValueError("one donor required")
    if {r["focus"] for r in rows} != {"near", "infinity"}:
        raise ValueError("supply near and infinity envelopes")
    height = 0
    for focus in ("near", "infinity"):
        previous = None
        for row in rows:
            if row["focus"] != focus:
                continue
            start, end, radius, allowance = (float(row[k]) for k in
                ("z_start_mm", "z_end_mm", "radius_mm", "allowance_mm"))
            if not all(map(isfinite,(start,end,radius,allowance))) or not (
                    18 <= start < end and radius > 0 and allowance >= 0):
                raise ValueError("invalid barrel interval")
            if previous is not None and previous != start:
                raise ValueError("cover each focus position in contiguous ascending bands")
            previous = end
            height = max(height, radius + allowance + (end+18)*12*.95/focal)
    return height


if __name__ == "__main__":
    with open(sys.argv[1], newline="") as stream:
        rows = list(csv.DictReader(stream))
    for focal in (45,47,50):
        h = minimum_height(rows, focal)
        print(f"{focal} mm | limiting eye height {h:.3f} mm | low margin {54-h:+.3f} | raised {84-h:+.3f}")
