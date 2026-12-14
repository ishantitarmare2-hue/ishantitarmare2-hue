"""Render a public GitHub contributionCalendar as a standalone animated SVG."""
import json
import math
import sys
from datetime import date, timedelta
from xml.etree import ElementTree as ET

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [(date.fromisoformat(d["date"]), d["contributionCount"])
        for week in calendar["weeks"] for d in week["contributionDays"]]
end = days[-1][0]
start = end - timedelta(days=364 + (end.weekday() + 1) % 7)
assert 360 <= len(days) <= 371 and sum(n for _, n in days) == calendar["totalContributions"]
weeks = [0] * 53
columns = [{} for _ in weeks]
for day, count in days:
    w, row = divmod((day - start).days, 7)
    assert 0 <= w < len(weeks) and count >= 0
    weeks[w] += count
    if count:
        columns[w][row] = count

teal, gold = "#62E2DA", "#FFBF69"
span = f"{days[0][0]:%d %b %Y} – {end:%d %b %Y}"
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 422" font-family="DejaVu Sans, sans-serif">',
       f'<title>Weekly contributions and animated calendar, {span}</title>',
       '<defs><linearGradient id="area" x2="0" y2="1"><stop stop-color="#62E2DA" stop-opacity=".45"/><stop offset="1" stop-color="#62E2DA" stop-opacity=".02"/></linearGradient></defs>']
add = out.append

def label(x, y, text, size=14, color="#C3D3E2", anchor="start"):
    weight = 700 if size > 18 else 500
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{text}</text>')

for y, height in [(1, 212), (225, 196)]:
    add(f'<rect x="1" y="{y}" width="898" height="{height}" rx="12" fill="#12263B" stroke="#27516A"/>')
label(26, 35, "Weekly contributions", 21, teal)
label(872, 34, span, 16, anchor="end")
step = max(1, math.ceil(max(weeks) / 4))
for i in range(5):
    y = 170 - 29 * i
    add(f'<path d="M48 {y}H866" stroke="#27516A"/>')
    label(36, y + 5, i * step, 13, anchor="end")
points = [(round(50 + i * 15.6, 1), round(170 - 29 * n / step, 2)) for i, n in enumerate(weeks)]
line = " L".join(f"{x} {y}" for x, y in points)
add(f'<path d="M{line} V170 H50Z" fill="url(#area)"/><path d="M{line}" stroke="{teal}" stroke-width="3" fill="none" stroke-linejoin="round"/>')
for i, (x, y) in enumerate(points):
    if weeks[i]:
        add(f'<circle cx="{x}" cy="{y}" r="4" fill="{gold}"><title>{weeks[i]} contributions</title></circle>')
    if i in (0, 9, 17, 26, 35, 43, 52):
        label(x, 196, max(days[0][0], start + timedelta(weeks=i)).strftime("%b"), anchor="middle")
label(26, 261, "Contribution snake", 21, teal)
label(872, 260, f"{sum(weeks):,} contributions", 16, gold, "end")

# Visit every active cell once, entering each column from the nearest end.
route = []
hits = {}
row = 3
for w, cells in enumerate(columns):
    route.append((w, row))
    if cells:
        lo, hi = min(cells), max(cells)
        for target in sorted({lo, hi}, key=lambda r: (abs(row - r), r)):
            while row != target:
                row += 1 if target > row else -1
                route.append((w, row))
    elif w % 6 == 2 and w < 52:
        row = 2 if row >= 3 else 3
        route.append((w, row))
for i, pos in enumerate(route):
    hits.setdefault(pos, i)
route.extend([(53, row), (54, row)])
frames = len(route) + 10
seconds = max(10, round(frames / 10))
def pct(i):
    return f"{100 * (i + 1) / frames:.3f}%"

style = ["@keyframes glide{0%{transform:translate(10px,332px)}"]
for i, (x, y) in enumerate(route):
    style.append(f"{pct(i)}{{transform:translate({26+x*16}px,{284+y*16}px)}}")
style.append("100%{transform:translate(900px,332px)}}")
for day, count in days:
    w, r = divmod((day - start).days, 7)
    rect = f'<rect x="{26+w*16}" y="{284+r*16}" width="13" height="13" rx="3"'
    add(rect + ' fill="#24445C"/>')
    if count:
        i = hits[w, r]
        color = teal if count >= 4 else "#40B4AE" if count > 1 else "#25868C"
        style.append(f"@keyframes eat{i}{{0%,{pct(i)}{{opacity:1}}{pct(i+1)},99%{{opacity:0}}100%{{opacity:1}}}}")
        add(rect + f' fill="{color}" style="animation:eat{i} {seconds}s linear infinite"/>')
style.append("@media(prefers-reduced-motion:reduce){rect{animation:none!important}}")
add("<style>" + "".join(style) + "</style>")
add('<clipPath id="box"><rect x="26" y="284" width="846" height="112"/></clipPath><g clip-path="url(#box)">')
for i in reversed(range(6)):
    delay = round(i * seconds / frames, 4)
    add(f'<rect width="13" height="13" rx="4" fill="{gold}" opacity="{1-i*.115:.3f}" transform="translate({282-i*16} 332)" style="animation:glide {seconds}s linear {delay}s infinite backwards"/>')
add("</g></svg>")
svg = "\n".join(out)
ET.fromstring(svg)
print(svg)
