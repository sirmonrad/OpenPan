"""Estimate net volume of each new printed part from signed STL tetrahedra."""
from pathlib import Path
from collections import Counter
import csv
import struct
import math

root = Path(__file__).parent
with (root/"stock.csv").open("w", newline="") as out:
    table = csv.writer(out, lineterminator="\n")
    table.writerow(("part","qty","span_x_mm","span_y_mm","span_z_mm",
                    "net_cc_each","solid_1g_per_cc_total_g","solid_2.7g_per_cc_total_g"))
    for path in sorted((root/"out").glob("*.stl")):
        triples, vertices, edges = [], [], Counter()
        for row in struct.iter_unpack("<12x9f2x",path.read_bytes()[84:]):
            a,b,c = row[:3],row[3:6],row[6:]
            vertices.extend((a,b,c))
            edges.update(((a,b),(b,c),(c,a)))
            triples.append(sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
                               for i in range(3)))
        assert all(n == 1 and edges[b,a] == 1 for (a,b),n in edges.items()), path
        volume = math.fsum(triples)/6000
        assert volume > 0
        qty = 2 if path.stem == "foot_1" else 1
        table.writerow([path.stem,qty]+[round(max(v)-min(v),3) for v in zip(*vertices)]
                       +[round(m,2) for m in (volume,volume*qty,volume*qty*2.7)])
