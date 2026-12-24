"""Atlas of AI Practice 포스터 SVG를 로그인 화면용으로 정리한다. 원본은 읽기만 한다.
지우는 것: 맨프레드 관련 글자(063 지침), title·desc·metadata·data-*(원문 기록), 내 컴퓨터 경로 링크.
"""
import re
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent.parent / "20_DESIGN/02_Information_Design/10_AI_Work_History/Practice_Profiles_Atlas_v0.4/poster_A1.svg"
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS); ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
BAN = re.compile(r"맨프레드|manfred|/Users/", re.I)
tree = ET.parse(SRC)
def clean(el):
    for child in list(el):
        tag = child.tag.split("}")[-1]
        if tag in ("title", "desc", "metadata", "script") or (tag == "text" and BAN.search("".join(child.itertext()))):
            el.remove(child); continue
        clean(child)
    for k in list(el.attrib):
        name = k.split("}")[-1]
        if name.startswith("data-") or name in ("href", "aria-label") and not el.attrib[k].startswith("#"):
            del el.attrib[k]
root = tree.getroot(); clean(root)
root.attrib.pop("width", None); root.attrib.pop("height", None)
out = ET.tostring(root, encoding="unicode")
assert not BAN.search(out), "금지 문자열이 남았다"
(ROOT / "app/src/data/atlas-poster.json").write_text(__import__("json").dumps({"svg": out}, ensure_ascii=False), encoding="utf-8")
print(len(out), "bytes, viewBox", root.get("viewBox"))
