"""Estimate corrections from measured film travel over repeated dial turns."""
from argparse import ArgumentParser
from math import pi, isfinite


def corrections(length, turns, target=67):
    if not all(isfinite(x) and x > 0 for x in (length, turns, target)):
        raise ValueError("Travel, turns and target must be positive finite values")
    per_turn = length / turns
    return {
        "travel per two turns (mm)": 2 * per_turn,
        "clear gap for 65 mm gate (mm)": 2 * per_turn - 65,
        "effective diameter (mm)": per_turn/pi,
        "diameter change if no slip (mm)": (target/2 - per_turn)/pi,
        "index correction per frame (degrees)": 360 * (target/per_turn - 2),
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("length", type=float, help="measured film travel in mm")
    parser.add_argument("turns", type=int, help="complete measuring dial turns")
    args = parser.parse_args()
    for label, value in corrections(args.length, args.turns).items():
        print(f"{label} = {value:.4f}")
