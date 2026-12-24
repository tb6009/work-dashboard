"""지니어스 소개에 쓰는 그림: 생키 다이어그램(꽁래쉬 검색 문구), 연구 흐름도, 협업 관계도, 아틀라스 대표 이미지.
실행: python3 scripts/build-intro-images.py
"""
import base64, collections, csv, json, subprocess, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "app/public/jiniius-system"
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
def brand(r): return "꽁래쉬" if r["꽁래쉬 포함"].strip().lower() in ("y", "yes", "true", "1", "o", "예", "포함") else "다른 브랜드" if any(b in r["문구"] for b in ("깜빡", "올리오", "코링코", "피카소", "필리밀리")) else "브랜드명 없음"
cols = [[r["기존여정"].split("_", 1)[-1] for r in rows], [r["명칭"] for r in rows], [brand(r) for r in rows]]
W, H, NW, GAP, TOP = 720, 380, 12, 14, 44
X = [120, 345, 574]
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

# 20_DESIGN 기준: 흐름은 번호와 선, 협력 관계는 중심과 주변, 주인공만 색을 쓴다.
def text(x, y, t, size=15, weight=400, fill="#000", anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def save(name, w, h, body):
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Pretendard,Apple SD Gothic Neo,sans-serif"><rect width="{w}" height="{h}" fill="#fff"/><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#000"/></marker></defs>'
    (OUT / name).write_text(head + "".join(body) + "</svg>", encoding="utf-8")

body = []
groups = [("의도 분석", ["01 조사 범위", "02 반복 수집", "03 의도 분류"]), ("패턴 확인", ["04 검색 관계망·군집", "05 반복과 변화"]),
          ("실행과 검증", ["06 기업의 답 대조", "07 개선할 일", "08 전후 비교"])]
for i, (title, steps) in enumerate(groups):
    x = 30 + i * 240
    body.append(f'<rect x="{x}" y="70" width="180" height="3" fill="#000"/>' + text(x, 108, title, 22, 700))
    body += [text(x, 150 + j * 40, t, 17) for j, t in enumerate(steps)]
    if i < 2:
        body.append(f'<path d="M{x+188},100H{x+232}" stroke="#000" stroke-width="1.5" marker-end="url(#a)"/>')
body.append('<path d="M600,290V348H120V290" fill="none" stroke="#ffd900" stroke-width="10"/><path d="M120,310V278" stroke="#000" stroke-width="1.5" marker-end="url(#a)"/>')
body.append(text(360, 388, "남은 질문은 다음 조사로", 17, 700, anchor="middle"))
save("process.svg", 720, 480, ['<g transform="translate(0,12)">', *body, "</g>"])

body = []
def box(x, y, w, role, lines, fill="#fff"):
    body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{46 + 22 * len(lines)}" fill="{fill}" stroke="#000" stroke-width="1"/>')
    body.append(text(x + w / 2, y + 26, role, 13, 400, "#555", "middle"))
    body.extend(text(x + w / 2, y + 50 + 22 * i, t, 15, 700, anchor="middle") for i, t in enumerate(lines))
for d in ("M360,94V148", "M214,195H252", "M506,195H468", "M360,292V242"):
    body.append(f'<path d="{d}" stroke="#000" stroke-width="1.5" marker-end="url(#a)"/>')
box(245, 14, 230, "재원", ["RISE Value-up · 의왕시 앵커"])
box(14, 150, 200, "주관", ["의왕시", "AIPLUS 앵커사업단"])
box(254, 150, 212, "2026 의왕시", ["디자인터칭데이"], "#ffd900")
box(506, 150, 200, "협력", ["AGU벤처기업협회", "의왕시여성기업인협의회"])
box(245, 294, 230, "참가 기업 조사와 개선 제안", ["jiniius"])
save("collab.svg", 720, 390, body)

# 아틀라스는 로그인 화면에서만 쓰므로 공개 폴더가 아니라 데이터로 담는다.
poster = json.loads((ROOT / "app/src/data/atlas-poster.json").read_text(encoding="utf-8"))["svg"]
page = TMP / "a.html"; page.write_text('<meta charset="utf-8"><style>body{margin:0}svg{width:1200px;height:1698px;display:block}</style>' + poster, encoding="utf-8")
jpg = TMP / "a.jpg"; shot(page.as_uri(), jpg, 1200, 800, 1100)
(ROOT / "app/src/data/atlas-cover.json").write_text(json.dumps({"src": "data:image/jpeg;base64," + base64.b64encode(jpg.read_bytes()).decode()}), encoding="utf-8")
