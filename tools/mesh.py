"""Report axis spans of a binary STL in file units."""
import struct
import sys
from pathlib import Path


def spans(path):
    data = Path(path).read_bytes()
    count, = struct.unpack_from("<I", data, 80)
    if not count or len(data) != 84 + 50 * count:
        raise ValueError("Expected a nonempty binary STL")
    points = [vertex for face in struct.iter_unpack("<12x9f2x", data[84:])
              for vertex in (face[:3], face[3:6], face[6:])]
    return [round(max(axis) - min(axis), 3) for axis in zip(*points)]


if __name__ == "__main__":
    print(spans(sys.argv[1]))
