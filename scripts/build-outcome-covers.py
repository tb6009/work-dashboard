"""outcomes.json의 묶음마다 대표 페이지를 골라 표지 이미지를 캡처하고 outcome-covers.json을 만든다.
먼저 app/public을 로컬 웹서버로 띄운다. 실행: python3 scripts/build-outcome-covers.py http://127.0.0.1:8765
"""
import json, subprocess, sys, urllib.parse, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT = ROOT / "app/public/outcome-covers"; OUT.mkdir(exist_ok=True)
DECK = {"jiniius 시스템": "검색어와 후기에서 고객의 질문을 찾는 기업 조사", "기람테크": "딥체크 전시에서 회사 소개와 웹사이트까지",
 "박사 연구모델": "생성형 AI 사용과 업무 성과의 연구 모델", "LifeOS 디자인": "하루를 기록하는 앱의 정보구조 시안",
 "아이엔 컨셉 작업": "임차인 케어 서비스의 타깃과 컨셉", "이미지 케이스": "생성 이미지 제작 사례 모음",
 "워크 대시보드 디자인": "작업 기록을 보여 주는 화면 설계", "계원 입시 커뮤니케이션": "입시 메시지와 화면 시안",
 "이미지 프로세스 최적화": "이미지 제작 절차의 정리", "개별 포트폴리오": "프로젝트별 단독 소개 페이지",
 "디자인터칭데이": "의왕시 기업과 대학의 만남", "Value-up 터칭데이": "기업 진단에서 교수 연결까지",
 "Value-up 인포그래픽": "Value-up 연구회를 한눈에", "DataViz 작업 히스토리": "AI 작업 기록의 시각화",
 "마음이 캐릭터": "캐릭터의 비율, 표정, 색", "에이전트 수업": "비개발자를 위한 에이전트 만들기",
 "SYNC 프레임워크": "SYNC 프레임워크 소개", "SYNC 프로세스": "SYNC 작업 과정", "KCS 학습모듈 이미지": "AI 비주얼 스토리텔링 교재 도판"}
items = json.loads((ROOT / "app/src/data/outcomes.json").read_text(encoding="utf-8"))
groups = {}
for i in items: groups.setdefault(i["group"], []).append(i)
rank = lambda i: (i["path"].count("/"), not i["path"].endswith("/index.html"), i["path"])
covers = []
for name, pages in groups.items():
    lead = sorted(pages, key=rank)[0]
    sections = [p for p in sorted(pages, key=rank) if p["path"].endswith("/index.html") and p["path"] != lead["path"]][:5]
    fn = hashlib.md5(name.encode()).hexdigest()[:10] + ".jpg"
    png = OUT / "tmp.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1280,860",
                    "--virtual-time-budget=6000", f"--screenshot={png}", BASE + urllib.parse.quote(lead["path"])],
                   capture_output=True, timeout=90)
    subprocess.run(["sips", "-Z", "960", "-s", "format", "jpeg", "-s", "formatOptions", "72", str(png), "--out", str(OUT / fn)], capture_output=True)
    png.unlink(missing_ok=True)
    covers.append({"group": name, "deck": DECK.get(name, ""), "path": lead["path"], "image": "/outcome-covers/" + fn,
                   "count": len(pages), "latest": pages[0]["date"],
                   "sections": [{"title": s["title"], "path": s["path"]} for s in sections]})
    print(name, lead["path"], (OUT / fn).exists())
(ROOT / "app/src/data/outcome-covers.json").write_text(json.dumps(covers, ensure_ascii=False, indent=1), encoding="utf-8")
