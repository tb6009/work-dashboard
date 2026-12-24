"""작업 인사이트(profiles.html)를 기록 내용 없이 다시 만든다.
남기는 것: 기록별 날짜·분야·활동 태그·확실/추정. 버리는 것: 제목·파일 경로·근거·복구 목록.
결과: public/outcome/insights.html (/outcome 아래라 로그인해야 열린다)."""
import json, re
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"
SRC = APP.parents[2] / "20_DESIGN/02_Information_Design/10_AI_Work_History/Practice_Profiles_Atlas_v0.4/profiles.html"
s = SRC.read_text(encoding="utf-8")
js = max(re.findall(r"<script[^>]*>(.*?)</script>", s, re.S), key=len)
start = js.index("const data=") + len("const data=")
data, end = json.JSONDecoder().raw_decode(js[start:])
rest = js[start + end:]

clean = {k: data[k] for k in ("labels", "activityOrder", "months", "rangeStart", "asOf", "logRange")}
clean["groups"] = [{
    "id": g["id"], "name": g["name"], "color": g["color"],
    "firstLogDate": g.get("firstLogDate"),
    "firstLinkedProjectObservation": g.get("firstLinkedProjectObservation"),
    "creation": {"date": g["creation"]["date"]} if g.get("creation") else None,
    "examples": [{k: r.get(k) for k in ("date", "month", "tags", "group", "confidence")} for r in g["examples"]],
} for g in data["groups"]]
clean["atlasProjects"] = [{"folderId": p.get("folderId")} for p in data["atlasProjects"]]

def line(name):
    m = re.search(r"^(?:const " + name + r"=|function " + name + r"\().*$", rest, re.M)
    assert m, name
    return m.group(0)

names = ["esc", "qs", "state", "selectedGroup", "inRange", "setCertainty", "chooseGroup", "chooseMonth",
         "setRange", "tx", "matrix", "trend", "detail", "insights"]
code = "\n".join(line(n) for n in names)
code, n = re.subn(r'<button class="link-button" onclick="goAtlas\(\)">.*?</button>', "", code)
assert n == 1
code = code.replace("개 아틀라스 프로젝트", "개 프로젝트")

render = """function render(){
document.getElementById('insights').innerHTML=insights();
document.getElementById('matrix').innerHTML=matrix();
document.getElementById('detail').innerHTML=detail();
document.getElementById('months').innerHTML=['all',...data.months].map(m=>`<button onclick="chooseMonth('${m}')" aria-pressed="${m==='all'?state.from===data.rangeStart&&state.to===data.asOf:state.from.slice(0,7)===m&&state.to.slice(0,7)===m}">${m==='all'?'첫 기록부터':m.slice(5)+'월'}</button>`).join('');
document.querySelectorAll('[data-certainty]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.certainty===state.certainty));
document.getElementById('from').value=state.from;document.getElementById('to').value=state.to;document.getElementById('range-error').textContent='';
const rr=data.groups.flatMap(g=>g.examples).filter(inRange).filter(included);
document.getElementById('coverage').textContent=`${state.from} – ${state.to} · 작업 기록 ${rr.length.toLocaleString()}건 · ${state.certainty==='certain'?'확실한 기록만':'추정 포함'}`;
}
render();"""

body = s[s.index('<div class="controls">'):]
controls = body[:body.index('<div class="layout">')]
layout = body[body.index('<div class="layout">'):]
layout = layout[:layout.index('<h2 class="records-head"')]
layout = re.sub(r'(<div class="matrix-wrap" id="matrix">).*?</svg>', r"\1", layout, flags=re.S) + "</section>"
aside = re.search(r'<aside[^>]*id="detail"[^>]*>', s)
assert aside, "detail panel"
layout += aside.group(0) + "</aside></div>"
controls = controls.replace('max="2026-12-09"', f'max="{clean["asOf"]}"')

css = "".join(re.findall(r"<style[^>]*>(.*?)</style>", s, re.S))
css = re.sub(r"@font-face\s*\{[^}]*\}", "", css)

html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>분야마다, 일하는 방식이 다르다 · jiniius</title>
<style>{css}
.wk-nav{{display:flex;gap:18px;flex-wrap:wrap;padding:14px 0;border-bottom:1px solid #e6e6e6;font-weight:700}}
.wk-nav a{{color:#000;text-decoration:none;border-bottom:3px solid #ffd900}}
.certainty-controls{{margin:10px 0}}
.embed .wk-nav,.embed header{{display:none}}</style></head><body><script>if(self!==top)document.documentElement.classList.add("embed")</script><main>
<nav class="wk-nav"><a href="/outcome">← jiniius Works</a><a href="/outcome/atlas">Atlas of AI Practice</a><a href="/outcome/rhythm.html">일별 작업 리듬</a><a href="/dataviz-history/index.html">지도를 만든 과정</a></nav>
<header><small>PRACTICE PROFILES</small><h1>분야마다, 일하는 방식이 다르다</h1>
<p>분야별 작업 기록에 어떤 활동이 함께 적혔는지 비교합니다. 원이나 분야 이름을 누르면 오른쪽에 상세가 나옵니다.</p>
<p class="micro">작업 시간·능력·성과를 뜻하지 않습니다. 태그는 글자 규칙으로 붙였습니다.</p></header>
<div class="certainty-controls"><button data-certainty="certain" onclick="setCertainty('certain')">확실한 기록만</button> <button data-certainty="all" onclick="setCertainty('all')">추정 포함해서 보기</button></div>
<section class="insights" id="insights"></section>
<div class="coverage" id="coverage"></div>
{controls}{layout}
</main><script>
const data={json.dumps(clean, ensure_ascii=False, separators=(",", ":"))};
{code}
{render}
</script></body></html>"""

for bad in ("맨프레드", "보고살피다", "00_personal", "docs/logs", "source_snapshots", "/Users/", "박준희", "김청"):
    assert bad not in html, bad
out = APP / "public/outcome/insights.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print(out.stat().st_size // 1024, "KB", sum(len(g["examples"]) for g in clean["groups"]), "records")
