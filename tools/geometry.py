"""Nominal distances in millimetres. Run from repository root."""
from math import atan, degrees, hypot
from pathlib import Path


def field(focal, width=65):
    if min(focal, width) <= 0:
        raise ValueError("Positive dimensions required")
    return degrees(2 * atan(width / (2 * focal)))


def centres(widths, gap=2):
    """Film coordinates relative to the first exposed left edge."""
    if gap < 0:
        raise ValueError("Frames must not overlap")
    edge = 0
    for width in widths:
        if width not in (36, 65):
            raise ValueError("Unknown format")
        yield edge + width / 2
        edge += width + gap


def diagram():
    widths = [36, 65, 36, 36, 65]
    xs = list(centres(widths))
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1064 268">',
             '<title>Mixed exposures on 35 mm film at a nominal 2 mm gap</title>',
             '<rect width="1064" height="268" fill="#112832"/>',
             '<g font-family="sans-serif" fill="#fff" text-anchor="middle">',
             '<text x="532" y="33" font-size="20">Film travel between exposure centres · mm</text>',
             '<rect x="20" y="55" width="1024" height="140" fill="#e1cfab"/>']
    for i in range(54):
        for y in (61, 182):
            parts.append(f'<rect x="{24+19*i}" y="{y}" width="10" height="7" rx="2" fill="#112832"/>')
    for i, (w, c) in enumerate(zip(widths, xs)):
        x = 40 + 4*c
        color = "#146962" if w == 65 else "#3c536c"
        parts.append(f'<rect x="{x-2*w}" y="77" width="{4*w}" height="96" fill="{color}"/>')
        parts.append(f'<text x="{x}" y="132" font-size="19">{w} × 24</text>')
        parts.append(f'<path d="M{x} 174V222" stroke="#fff"/>')
        if i:
            prev = 40 + 4*xs[i-1]
            parts.append(f'<path d="M{prev} 216H{x}" stroke="#fff"/>')
            parts.append(f'<text x="{(prev+x)/2}" y="247" font-size="18">{c-xs[i-1]:g}</text>')
    return "\n".join(parts + ["</g></svg>"]) + "\n"


if __name__ == "__main__":
    print(f"Gate diagonal {hypot(65,24):.3f} mm")
    for f in (30, 45, 47, 50, 55, 90):
        print(f"{f} mm  {field(f):.2f}°  horizontal equivalent {36*f/65:.2f} mm")
    Path("docs/spacing.svg").write_text(diagram(), encoding="utf-8")
