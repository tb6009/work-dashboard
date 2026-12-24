"""app/public에 이미 공개된 HTML만 모아 app/src/data/outcomes.json을 만든다.
날짜는 git에 처음 올린 날(없으면 파일 수정일). 실행: python3 scripts/build-outcomes.py
"""
import datetime, html, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "app/public"
NAMES = {"jiniius-system": "jiniius 시스템", "gilam": "기람테크", "phd-research-model": "박사 연구모델",
         "lifeos-design": "LifeOS 디자인", "ien-process": "아이엔 컨셉 작업", "image-case-studies": "이미지 케이스",
         "workdashboard-design": "워크 대시보드 디자인", "kaywon-process": "계원 입시 커뮤니케이션",
         "image-process-optimization": "이미지 프로세스 최적화", "portfolio": "개별 포트폴리오",
         "design-touching-day": "디자인터칭데이", "valueup-touchingday": "Value-up 터칭데이",
         "valueup-infographics": "Value-up 인포그래픽", "dataviz-history": "DataViz 작업 히스토리",
         "higgsfield-maeumi-portfolio": "마음이 캐릭터", "agent-class-process": "에이전트 수업",
         "sync-portfolio": "SYNC 프레임워크", "sync-process-portfolio": "SYNC 프로세스",
         "kcs-module-images": "KCS 학습모듈 이미지"}
dates, day = {}, ""
log = subprocess.run(["git", "-c", "core.quotepath=false", "log", "--diff-filter=A", "--name-only",
                      "--pretty=@%cs", "--", "app/public"], cwd=ROOT, capture_output=True, text=True).stdout
import unicodedata
nfc = lambda s: unicodedata.normalize("NFC", s)
for line in log.splitlines():
    if line.startswith("@"): day = line[1:]
    elif line: dates[nfc(line)] = day  # 오래된 커밋이 마지막에 덮어쓴다
items = []
for p in sorted(PUB.rglob("*.html")):
    rel = p.relative_to(PUB)
    # dataviz-history는 Atlas의 「지도를 만든 과정」으로만 연결한다. /outcome 아래 화면도 목록에 넣지 않는다.
    if len(rel.parts) < 2 or rel.parts[0] in ("dataviz-history", "outcome"): continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    title = html.unescape(re.sub(r"\s+", " ", m.group(1)).strip()) if m else ""
    d = dates.get(nfc(f"app/public/{rel.as_posix()}")) or datetime.date.fromtimestamp(p.stat().st_mtime).isoformat()
    items.append({"group": NAMES.get(rel.parts[0], rel.parts[0]), "title": nfc(title or p.stem),
                  "path": "/" + rel.as_posix(), "sub": nfc("/".join(rel.parts[1:-1])), "date": d})
items.sort(key=lambda x: (x["date"], x["path"]), reverse=True)
(ROOT / "app/src/data/outcomes.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(items), "pages,", len({i["group"] for i in items}), "groups")
