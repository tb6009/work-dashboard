"""연구 소개의 군집 관계망 그림. 공개된 에버티 관계망 화면의 데이터를 읽어 SVG를 만든다."""
import collections, json, math
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent / "app/public/jiniius-system"
html = (SITE / "에버티/04_UI/01_에버티_검색관계망_지니어스.html").read_text(encoding="utf-8")
data = json.JSONDecoder().raw_decode(html[html.index("const DATA = ") + 13:])[0]
nodes = {n["id"]: n["cluster"] for n in data["nodes"] if n["cluster"] != "C06"}
key = "links" if "links" in data else "edges"
def ends(e):
    a = e.get("source", e.get("from")); b = e.get("target", e.get("to"))
    return (a, b)
edges = {tuple(sorted(ends(e))) for e in data[key]}
edges = [(a, b) for a, b in edges if a in nodes and b in nodes and a != b]
deg = collections.Counter(x for e in edges for x in e)
# 군집 위치는 손으로 정한다. 이름은 보고서의 군집 이름이다.
PLACE = {"C02": (250, 190, "칼로리·당류·저당"), "C03": (710, 190, "카페인·임산부·디카페인"), "C99": (480, 360, "일반 품목·맛"),
         "C01": (200, 530, "카페메뉴 대체"), "C04": (750, 530, "추출·냉침·레시피"), "C05": (480, 600, "선물·추천·비교")}
pos, rad = {}, {}
for c, (cx, cy, _) in PLACE.items():
    ids = sorted((i for i in nodes if nodes[i] == c), key=lambda i: (-deg[i], i))
    for k, i in enumerate(ids):
        r = 8.6 * math.sqrt(k + .5); t = k * 2.39996
        pos[i] = (cx + r * math.cos(t), cy + r * math.sin(t))
    rad[c] = 8.6 * math.sqrt(len(ids)) + 6
o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 75 960 685" font-family="Pretendard,Apple SD Gothic Neo,sans-serif"><rect width="960" height="720" fill="#fff"/>']
for a, b in edges:
    (x1, y1), (x2, y2) = pos[a], pos[b]
    cross = nodes[a] != nodes[b]
    o.append(f'<path d="M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}" stroke="#000" stroke-width="{.5 if cross else .7}" stroke-opacity="{.13 if cross else .22}"/>')
mine = [i for i in pos if "에버티" in i]
for i, (x, y) in pos.items():
    if i not in mine:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.2 + min(deg[i], 25) * .22:.1f}" fill="#000"/>')
for i in mine:
    x, y = pos[i]; o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#ffd900" stroke="#000" stroke-width="1.2"/>')
def text(x, y, s, size, w=400, fill="#000"):
    o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="middle" stroke="#fff" stroke-width="5" paint-order="stroke">{s}</text>')
for c, (cx, cy, name) in PLACE.items():
    n = sum(1 for i in pos if nodes[i] == c)
    ev = sum(1 for i in mine if nodes[i] == c)
    top = max((i for i in pos if nodes[i] == c), key=lambda i: deg[i])
    text(cx, cy - rad[c] - 10, name, 19, 700)
    text(cx, cy + rad[c] + 18, f"문구 {n} · 에버티 {ev}", 13, 400, "#666")
    text(pos[top][0], pos[top][1] - 9, top, 12, 700)
    print(name, n, ev, top)
(SITE / "intro/everty-network.svg").write_text("".join(o) + "</svg>", encoding="utf-8")
print("nodes", len(pos), "edges", len(edges))
