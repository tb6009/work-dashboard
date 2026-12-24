"""지니어스 소개에 쓰는 그림: 생키 다이어그램(꽁래쉬 검색 문구), 보고서 화면 4장, 아틀라스 대표 이미지.
먼저 app/public을 로컬 웹서버로 띄운다. 실행: python3 scripts/build-intro-images.py http://127.0.0.1:8765
"""
import base64, collections, csv, json, subprocess, sys, tempfile, urllib.parse
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "app/public/jiniius-system"
BASE = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = SITE / "intro"; OUT.mkdir(exist_ok=True)
TMP = Path(tempfile.mkdtemp())

def shot(url, dest, w=1280, h=860, size=960):
    png = TMP / "s.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={w},{h}",
                    "--virtual-time-budget=8000", f"--screenshot={png}", url], capture_output=True, timeout=90)
    subprocess.run(["sips", "-Z", str(size), "-s", "format", "jpeg", "-s", "formatOptions", "74", str(png), "--out", str(dest)], capture_output=True)
    png.unlink(missing_ok=True)

rows = list(csv.DictReader(open(SITE / "꽁래쉬/03_분석/08_검색의도_5단계.csv", encoding="utf-8-sig")))
def brand(r): return "브랜드명 포함" if r["꽁래쉬 포함"].strip().lower() in ("y", "yes", "true", "1", "o", "예", "포함") else "브랜드명 없음"
cols = [[r["기존여정"].split("_", 1)[-1] for r in rows], [r["명칭"] for r in rows], [brand(r) for r in rows]]
W, H, NW, GAP, TOP = 960, 520, 14, 14, 44
X = [170, 500, 810]
nodes = []
for c, vals in enumerate(cols):
    cnt = collections.Counter(vals)
    order = [k for k, _ in cnt.most_common()]
    unit = (H - TOP - 20 - GAP * (len(order) - 1)) / len(rows)
    y, d = TOP, {}
    for k in order:
        d[k] = {"y": y, "h": cnt[k] * unit, "n": cnt[k], "unit": unit, "out": y, "in": y}
        y += cnt[k] * unit + GAP
    nodes.append(d)
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Pretendard,Apple SD Gothic Neo,sans-serif"><rect width="{W}" height="{H}" fill="#fff"/>']
unit = min(n["unit"] for d in nodes for n in d.values())
for c in (0, 1):
    flows = collections.Counter(zip(cols[c], cols[c + 1]))
    a, b = nodes[c], nodes[c + 1]
    for (s, t), v in sorted(flows.items(), key=lambda kv: (a[kv[0][0]]["y"], b[kv[0][1]]["y"])):
        x0, x1 = X[c] + NW, X[c + 1]; xm = (x0 + x1) / 2
        h0, h1 = v * a[s]["unit"], v * b[t]["unit"]
        y0, y1 = a[s]["out"], b[t]["in"]; a[s]["out"] += h0; b[t]["in"] += h1
        color = "#ffd900" if t == max(b, key=lambda k: b[k]["n"]) else "#d9d9d9"
        svg.append(f'<path d="M{x0},{y0:.1f}C{xm},{y0:.1f} {xm},{y1:.1f} {x1},{y1:.1f}L{x1},{y1+h1:.1f}C{xm},{y1+h1:.1f} {xm},{y0+h0:.1f} {x0},{y0+h0:.1f}Z" fill="{color}" fill-opacity=".75"/>')
for c, title in enumerate(["구매 여정", "검색 의도", "브랜드명"]):
    svg.append(f'<text x="{X[c]}" y="22" font-size="13" fill="#8a8a8a">{title}</text>')
    for k, n in nodes[c].items():
        svg.append(f'<rect x="{X[c]}" y="{n["y"]:.1f}" width="{NW}" height="{n["h"]:.1f}" fill="#000"/>')
        anchor, x = ("end", X[c] - 8) if c == 0 else ("start", X[c] + NW + 8)
        svg.append(f'<text x="{x}" y="{n["y"] + max(n["h"] / 2 + 5, 11):.1f}" font-size="14" text-anchor="{anchor}" fill="#000" stroke="#fff" stroke-width="4" paint-order="stroke">{k} {n["n"]}</text>')
svg.append("</svg>")
(OUT / "sankey.svg").write_text("".join(svg), encoding="utf-8")
print(len(rows), [dict(collections.Counter(v)) for v in cols])

q = urllib.parse.quote
for name, path in [("report", "에버티/index.html"), ("network", "꽁래쉬/04_UI/02_꽁래쉬_5대군집_공백_심화보드.html"),
                   ("eda", "에버티/03_분석/03_에버티_EDA_foundation2.html"), ("dashboard", "디자인터칭데이_9개사/dashboard.html")]:
    shot(BASE + "/jiniius-system/" + q(path), OUT / f"{name}.jpg")
    print(name, (OUT / f"{name}.jpg").exists())
# 아틀라스는 로그인 화면에서만 쓰므로 공개 폴더가 아니라 데이터로 담는다.
poster = json.loads((ROOT / "app/src/data/atlas-poster.json").read_text(encoding="utf-8"))["svg"]
page = TMP / "a.html"; page.write_text('<meta charset="utf-8"><style>body{margin:0}svg{width:1200px;height:1698px;display:block}</style>' + poster, encoding="utf-8")
jpg = TMP / "a.jpg"; shot(page.as_uri(), jpg, 1200, 800, 1100)
(ROOT / "app/src/data/atlas-cover.json").write_text(json.dumps({"src": "data:image/jpeg;base64," + base64.b64encode(jpg.read_bytes()).decode()}), encoding="utf-8")
