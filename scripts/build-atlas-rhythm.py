"""일별 작업 리듬(daily-practice.html)을 기록 내용 없이 다시 만든다.
남기는 것: 날짜·시각·분야·도구·모델. 버리는 것: 작업 제목·파일 경로·프로젝트 이름·근거.
결과: app/public/outcome/rhythm.html (/outcome 아래라 로그인해야 열린다)."""
import json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parents[1] / "20_DESIGN/02_Information_Design/10_AI_Work_History/Practice_Profiles_Atlas_v0.4/daily-practice.html"
s = SRC.read_text(encoding="utf-8")
js = max(re.findall(r"<script[^>]*>(.*?)</script>", s, re.S), key=len)
dec = json.JSONDecoder()

def span(name):
    i = js.index(name + "=") + len(name) + 1
    value, n = dec.raw_decode(js[i:])
    return i, i + n, value

parts = {n: span(n) for n in ["const rows", "const events", "const fileDays", "const dotMeta", "const fileStamps", "const projectPaths", "logPaths"]}
rows, events, dot, stamps = (parts[n][2] for n in ["const rows", "const events", "const dotMeta", "const fileStamps"])

group_of = {r[3]: r[1] for r in rows if r[1] not in ("복수 경로", "경로 미확보")}
names = {pid: group_of.get(color, "기타") for pid, (_, color) in dot.items()}
gid = {g: str(i) for i, g in enumerate(sorted(set(names.values())))}
color_of = {names[pid]: c for pid, (_, c) in dot.items()}
labels = set(group_of.values()) | {"미귀속", "복수 그룹", "기타"}
new_events = []
for e in events:
    label = e[7] if e[7] in labels else group_of.get(e[6], "기타")
    new_events.append([e[0], e[1], e[2], label, e[4], e[5], e[6], label, ""])

new = {
    "const rows": [[r[0], r[1], "", r[3]] for r in rows],
    "const events": new_events,
    "const fileDays": [],
    "const dotMeta": {i: [g, color_of[g]] for g, i in gid.items()},
    "const fileStamps": [[d, gid[names[p]], t, ""] for d, p, t, _ in stamps],
    "const projectPaths": {},
    "logPaths": {},
}
for name, (a, b, _) in sorted(parts.items(), key=lambda kv: -kv[1][0]):
    js = js[:a] + json.dumps(new[name], ensure_ascii=False, separators=(",", ":")) + js[b:]

def swap(old, new_text):
    global js
    assert js.count(old) == 1, old
    js = js.replace(old, new_text)

# 누르면 나오던 작업 제목·파일 이름을 건수로 바꾼다
swap("for(const item of items){const li=document.createElement('li');li.textContent=item[2];list.append(li)}",
     "const li=document.createElement('li');li.textContent='기록 '+items.length+'건';list.append(li)")
swap("for(const f of files)node('li',list,f[2]+'　'+f[3],'')", "node('li',list,'수정 파일 '+files.length+'개','')")
swap("+' ｜ 첫 수정 '+r[5]+' ｜ 마지막 수정 '+r[7]", "")
swap("for(const r of matched)node('li',list,r[1]+' · '+r[2],'');",
     "const tally={};for(const r of matched)tally[r[1]]=(tally[r[1]]||0)+1;for(const [g,n] of Object.entries(tally))node('li',list,g+' · '+n+'건','');")
swap("e[7]+' / '+e[3]+' · '+e[4]+' / '+e[5]+(e[8]?' · '+e[8]:'')", "e[7]+' · '+e[4]+' / '+e[5]")
js = js.replace("날짜별 작업 제목을", "분야별 기록 수를").replace("작업 제목", "분야별 기록").replace("전체 프로젝트", "전체 분야")

html = s[:s.index("<script")]
css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
css = re.sub(r"@font-face\s*\{[^}]*\}", "", css)
body = html[html.index("<h1>"):]
body = re.sub(r"<details>.*?</details>", "", body, flags=re.S)
body = re.sub(r"<footer>.*?</footer>", "", body, flags=re.S)
body = re.sub(r'<label>작업폴더 (<select id="folderPick"[^>]*></select>)</label>', r"<span hidden>\1</span>", body)
body = body.replace("<label>프로젝트 <select", "<label>분야 <select")
body = body.replace("같은 프로젝트", "같은 분야").replace("선을 누르면 경과시간과 양 끝 파일이 보입니다.", "선을 누르면 경과시간이 보입니다.")
body = body.replace("시각과 프로젝트를", "시각과 분야를").replace("선택한 기간·프로젝트·폴더 기준", "선택한 기간·분야 기준")
body = body.replace("<h2>날짜별 작업 내용</h2>", "<h2>날짜별 분야 기록</h2>")

page = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>일별 작업 리듬 · jiniius</title><style>{css}
.wk-nav{{display:flex;gap:18px;flex-wrap:wrap;padding:14px 0;border-bottom:1px solid #e6e6e6;font-weight:700}}
.wk-nav a{{color:#000;text-decoration:none;border-bottom:3px solid #ffd900}}
.embed .wk-nav{{display:none}}</style></head><body><script>if(self!==top)document.documentElement.classList.add("embed")</script>
<nav class="wk-nav"><a href="/outcome">← jiniius Works</a><a href="/outcome/atlas">Atlas of AI Practice</a><a href="/outcome/insights.html">분야별 작업 방식</a><a href="/dataviz-history/index.html">지도를 만든 과정</a></nav>
{body}<script>{js}</script></body></html>"""

for bad in ("맨프레드", "보고살피다", "00_personal", "05_phD", "docs/logs", "/Users/", ".xlsx", ".md\"", "박준희", "김청"):
    assert bad not in page, (bad, page[max(0, page.index(bad) - 80):page.index(bad) + 40])
out = ROOT / "app/public/outcome/rhythm.html"
out.write_text(page, encoding="utf-8")
print(out.stat().st_size // 1024, "KB", len(rows), len(new_events), len(stamps), sorted(gid), Counter(e[3] for e in new_events).most_common(4))
