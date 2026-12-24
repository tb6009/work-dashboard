"""에버티 인텐트 5단계 그림과 세부 화면을 연구 소개용으로 옮긴다.
원본: 16_jiniius/07_조사도구/생키비교 (build.py, detail.py 를 먼저 실행)"""
import csv, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parents[1] / "16_jiniius/07_조사도구/생키비교"
OUT = ROOT / "app/public/jiniius-system/intro"

def one(s, a, b):
    assert a in s, a
    return s.replace(a, b, 1)

section = next(x for x in re.findall(r"<section>.*?</section>", (SRC / "index.html").read_text(encoding="utf-8"), re.S) if "2-3." in x)
svg = re.search(r"<svg.*?</svg>", section, re.S).group(0)
style = "<style>text{font-family:Pretendard,'Apple SD Gothic Neo',sans-serif}.h{fill:#888;font-size:13px}</style>"
svg = re.sub(r'<svg viewBox="0 0 960 560">', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 560">' + style, svg)
(OUT / "everty-steps.svg").write_text(svg, encoding="utf-8")

page = (SRC / "에버티_5단계.html").read_text(encoding="utf-8")
page = one(page, " (내부용)</title>", " · jiniius</title>")
page = one(page, "<h1>", '<p><a href="../about.html" style="color:#000;font-weight:700">← jiniius 연구 소개</a></p>\n<h1>')
page = one(page, "검색 추천 문구를 겹치지 않게 모은 것입니다.", "2026년 12월에 수집한 검색 추천 문구를 겹치지 않게 모은 것입니다. 검색량이나 구매 비율이 아닙니다.")
(OUT / "everty-steps.html").write_text(page, encoding="utf-8")
print("ok", len(svg), len(page))
