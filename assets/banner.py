"""Draw assets/banner-light.svg and assets/banner-dark.svg, the profile header.

    pip install fonttools
    npm pack @fontsource/ibm-plex-sans && tar -xzf fontsource-ibm-plex-sans-*.tgz
    python assets/banner.py package/files

The picture is the idea behind anomaly-detection-lab: a reading that never leaves its normal
range, but drifts away from what the other sensors predict, and that gap raises the alarm.
The trace comes from a fixed seed, so the files only change when this script does.
IBM Plex Sans is embedded as a subset; it is under the SIL Open Font License.
"""

from __future__ import annotations

import base64
import io
import math
import random
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).parent
W, H = 1200, 390
NAME, ROLE = "Sagar Chaudhary", "AI engineer for industrial sensor data"
LEGEND = ["sensor reading", "what the other sensors predict", "normal range", "alarm raised"]

# Calm, low-saturation blues for the normal state; the one warm colour is kept for the alarm,
# the way industrial control screens reserve colour for what needs attention.
THEMES = {
    "light": dict(bg="#f4f7fb", ink="#14263b", slate="#566579", grid="#dde5ee",
                  blue="#2563c9", teal="#0f8f7e", amber="#b8740a", wash=".18"),
    "dark": dict(bg="#0f2136", ink="#e6edf5", slate="#9aabbf", grid="#1e3450",
                 blue="#5b97f0", teal="#2fb39c", amber="#d38c24", wash=".32"),
}

# the run: operating levels over 2000 samples, and a fault that stays inside the limits
LEVELS = [(0, 380), (200, 380), (260, 522), (460, 522), (510, 612), (680, 612), (720, 570),
          (1080, 570), (1120, 505), (1800, 500), (1850, 375), (2000, 375)]
LOW, HIGH = 367, 742
FAULT = (900, 1060, 60)
X0, X1, Y0, Y1, VMIN, VMAX = 64, 1136, 352, 196, 330, 790


def level(t: float) -> float:
    for (t0, v0), (t1, v1) in zip(LEVELS, LEVELS[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return LEVELS[-1][1]


def x(t: float) -> float:
    return X0 + (X1 - X0) * t / 2000


def y(v: float) -> float:
    return Y0 + (Y1 - Y0) * (v - VMIN) / (VMAX - VMIN)


def path(points) -> str:
    return "M" + " L".join(f"{x(t):.1f},{y(v):.1f}" for t, v in points)


def font_face(files: Path, weight: int, text: str) -> str:
    font = TTFont(files / f"ibm-plex-sans-latin-{weight}-normal.woff", recalcTimestamp=False)
    sub = subset.Subsetter(subset.Options(flavor="woff", layout_features=["kern", "liga"]))
    sub.populate(text=text)
    sub.subset(font)
    font.flavor = "woff"
    buf = io.BytesIO()
    font.save(buf)
    data = base64.b64encode(buf.getvalue()).decode()
    return (f"@font-face{{font-family:Plex;font-weight:{weight};"
            f"src:url(data:font/woff;base64,{data}) format('woff')}}")


def draw(c: dict, faces: str) -> str:
    rnd = random.Random(7)
    ts = range(0, 2001, 4)
    predicted = [(t, level(t)) for t in ts]
    sensor = [(t, level(t) + rnd.gauss(0, 2.2) + (FAULT[2] if FAULT[0] <= t < FAULT[1] else 0)) for t in ts]
    fx0, fx1 = x(FAULT[0]), x(FAULT[1])
    # the drawn path's own length, so the line finishes exactly when the animation does
    pts = [(round(x(t), 1), round(y(v), 1)) for t, v in sensor]
    length = math.ceil(sum(math.dist(a, b) for a, b in zip(pts, pts[1:])))

    legend, lx, ly = [], 760, 70
    swatches = [
        f'<line x1="0" y1="0" x2="26" y2="0" stroke="{c["blue"]}" stroke-width="3"/>',
        f'<line x1="0" y1="0" x2="26" y2="0" stroke="{c["slate"]}" stroke-width="2" stroke-dasharray="5 4"/>',
        f'<path d="M0,-6 H26 M0,6 H26" stroke="{c["teal"]}" stroke-width="1.5" stroke-dasharray="5 4"/>',
        f'<rect x="0" y="-7" width="26" height="14" fill="{c["amber"]}" fill-opacity="{c["wash"]}"/>'
        f'<rect x="0" y="-7" width="26" height="3" fill="{c["amber"]}"/>',
    ]
    for i, (label, swatch) in enumerate(zip(LEGEND, swatches)):
        legend.append(f'<g transform="translate({lx},{ly + i * 26})">{swatch}'
                      f'<text x="38" y="6" class="small">{label}</text></g>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">{NAME}, {ROLE}. A sensor reading stays inside its normal range, but moves away from what the other sensors predict, and that gap raises the alarm.</title>
<style>
{faces}
text{{font-family:Plex,"IBM Plex Sans","Segoe UI",system-ui,sans-serif}}
.name{{font-size:58px;font-weight:600;fill:{c["ink"]};letter-spacing:-.5px}}
.role{{font-size:26px;font-weight:400;fill:{c["slate"]}}}
.small{{font-size:19px;font-weight:400;fill:{c["slate"]}}}
.alarm{{font-size:19px;font-weight:600;fill:{c["ink"]}}}
.draw{{stroke-dasharray:{length};animation:draw 2.4s cubic-bezier(.3,.6,.3,1) both}}
.late{{animation:show .5s 2.1s both}}
@keyframes draw{{from{{stroke-dashoffset:{length}}}to{{stroke-dashoffset:0}}}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.draw,.late{{animation:none}}}}
</style>
<rect width="{W}" height="{H}" rx="16" fill="{c["bg"]}"/>
<text x="64" y="104" class="name">{NAME}</text>
<text x="64" y="148" class="role">{ROLE}</text>
{"".join(legend)}
<path d="M{X0},{y(HIGH):.1f} H{X1} M{X0},{y(LOW):.1f} H{X1}" stroke="{c["teal"]}" stroke-width="1.5" stroke-dasharray="6 5"/>
<g class="late">
<rect x="{fx0:.1f}" y="{Y1 - 8}" width="{fx1 - fx0:.1f}" height="{Y0 - Y1 + 16}" fill="{c["amber"]}" fill-opacity="{c["wash"]}"/>
<rect x="{fx0:.1f}" y="{Y1 - 8}" width="{fx1 - fx0:.1f}" height="4" fill="{c["amber"]}"/>
<text x="{(fx0 + fx1) / 2:.1f}" y="{Y1 - 18}" text-anchor="middle" class="alarm">alarm</text>
</g>
<path d="{path(predicted)}" fill="none" stroke="{c["slate"]}" stroke-width="2" stroke-dasharray="5 4"/>
<path d="{path(sensor)}" fill="none" stroke="{c["blue"]}" stroke-width="2.6" stroke-linejoin="round" class="draw"/>
</svg>
"""


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    files = Path(sys.argv[1])
    text = NAME + ROLE + "".join(LEGEND) + "alarm"
    faces = font_face(files, 600, NAME + "alarm") + "\n" + font_face(files, 400, text)
    for name, colours in THEMES.items():
        out = OUT / f"banner-{name}.svg"
        out.write_text(draw(colours, faces), encoding="utf-8")
        print(f"wrote {out.name} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
