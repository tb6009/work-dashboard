"""아틀라스 화면의 「만드는 과정」과 「인사이트」 이미지. 원본은 읽기만 한다. 로그인 화면 전용이라 public에 두지 않는다."""
import base64, io, json, subprocess, tempfile
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parents[1] / "20_DESIGN/02_Information_Design/10_AI_Work_History"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
Image.MAX_IMAGE_PIXELS = None

def uri(im, width):
    im = im.convert("RGB")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=76)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

steps = [("v0.5", "A1_Editorial_v0.5", "첫 에디토리얼 구성", "프로젝트 이름을 양옆에 두고 흐름을 가운데에 세웠습니다."),
         ("v0.7", "A1_FullWidth_v0.7", "전폭 시간축", "지면 전체를 2월부터의 시간축으로 썼습니다."),
         ("v0.11", "A1_Radial_v0.11", "방사형 시험", "아래 한 점에서 가지가 벌어지게 했습니다."),
         ("v0.12", "A1_Spindle_v0.12", "방추형 시험", "벌어진 가지를 위에서 다시 모았습니다."),
         ("v0.23", "A1_FolderColor_Ring5pt_v0.23", "이름과 색 정리", "제목이 Atlas of AI Practice가 됐습니다."),
         ("v0.43", "A1_1209_Latest_v0.43", "최신 갱신", "12월 9일 기록까지 반영했습니다.")]
out = {"steps": [{"v": v, "title": t, "note": n, "src": uri(Image.open(SRC / d / "preview.png"), 360)} for v, d, t, n in steps], "insights": {}}
tmp = Path(tempfile.mkdtemp())
for name in ("profiles", "daily-practice"):
    png = tmp / f"{name}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,1500", "--virtual-time-budget=6000",
                    f"--screenshot={png}", (SRC / "Practice_Profiles_Atlas_v0.4" / f"{name}.html").as_uri()], capture_output=True, timeout=90)
    im = Image.open(png)
    box = (0, 1090, 1200, 1500) if name == "profiles" else (0, 520, 1200, 1030)
    out["insights"][name] = uri(im.crop(box), 1000)
    if name == "profiles":
        out["insights"]["head"] = uri(im.crop((0, 100, 1200, 870)), 1000)
(ROOT / "app/src/data/atlas-story.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print((ROOT / "app/src/data/atlas-story.json").stat().st_size)
