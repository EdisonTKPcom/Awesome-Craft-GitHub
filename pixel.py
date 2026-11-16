#!/usr/bin/env python3
"""Workshop-and-pipeline pixel banner for Awesome Craft GitHub. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""

# Copper and slate workshop (original palette, not a product colourway)
wall = ["#101418", "#161c22", "#1c242c", "#222c36", "#283440", "#2e3c4a", "#344454"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0c1014")
r(0, 28, W, 1, "#4a3a28")

title = "CRAFT GITHUB"
tx, ty = 26, 2

def glyph(ch, x, y, col="#e8e4dc"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8e4dc")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#d4a574", "#7ea8b8", "#c4b8a0", "#8fbf90"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#4a3c2a")
r(2, 28, 96, 5, "#2a2218")
r(2, 28, 96, 1, "#6a5a40")

# Left: a commit cabinet with two branch pipes
r(6, 14, 14, 12, "#1a2228")
r(6, 14, 14, 1, "#d4a574")
r(8, 17, 10, 1, "#d4a574", "led")
r(8, 19, 6, 1, "#8fbf90", "led2")
r(8, 21, 8, 1, "#7ea8b8")
r(8, 23, 4, 1, "#4a5560")
# branch pipes
r(20, 18, 8, 1, "#94a3b8")
r(20, 22, 8, 1, "#94a3b8")
r(26, 18, 1, 5, "#94a3b8")

# Centre: an actions pipeline of three crates
r(30, 16, 12, 10, "#1e2830")
r(30, 16, 12, 1, "#7ea8b8")
r(32, 19, 8, 2, "#243038")
r(33, 19, 3, 1, "#7ea8b8", "led")
r(44, 20, 4, 1, "#94a3b8")
r(48, 16, 12, 10, "#1e2830")
r(48, 16, 12, 1, "#d4a574")
r(50, 19, 8, 2, "#302818")
r(51, 19, 3, 1, "#d4a574", "led2")
r(60, 20, 4, 1, "#94a3b8")
r(64, 16, 12, 10, "#1e2830")
r(64, 16, 12, 1, "#8fbf90")
r(66, 19, 8, 2, "#1c2a20")
r(67, 19, 3, 1, "#8fbf90", "led3")

# Right: a small pages board
r(80, 13, 16, 13, "#182028")
r(80, 13, 16, 1, "#c4b8a0")
r(82, 16, 5, 3, "#2a2018")
r(83, 17, 3, 1, "#d4a574", "glow")
r(89, 16, 5, 3, "#1c2830")
r(90, 17, 3, 1, "#7ea8b8", "glow2")
r(82, 20, 12, 3, "#243018")
r(84, 21, 8, 1, "#8fbf90", "glow3")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#d6c7a1">'
    f"&gt; pipeline green, pages published"
    f'<tspan class="blink">_</tspan></text>'
)


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-github.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
