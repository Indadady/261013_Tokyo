import sys, zipfile
from pathlib import Path
import fitz

sys.stdout.reconfigure(encoding="utf-8")
root = Path(r"G:\내 드라이브\1.여행행사관련\2.2026 행사\1.진행후\260519 사북중 일본_오사카_진행\9.출발전서류")
keys = ["호텔", "hotel", "Hotel", "ホテル", "Welina", "버스", "bus", "Bus", "バス", "젯트", "jet", "차량", "운송", "숙박", "식당", "산아리", "등록", "허가", "보험", "保険", "중之島", "ほたる", "TARU", "情", "여행", "가이드", "성범"]

def scan(data, label):
    doc = fitz.open(stream=data, filetype="pdf")
    print(f"\n=== {label} ({doc.page_count}p) ===")
    for i in range(doc.page_count):
        t = doc[i].get_text().replace("\n", " ")
        found = [k for k in keys if k in t or k.lower() in t.lower()]
        tag = ",".join(found) if found else "scan"
        print(f"  p{i+1:02d} [{tag}] {t[:100]}")

for z in sorted(root.glob("*.zip")):
    with zipfile.ZipFile(z) as f:
        for n in f.namelist():
            if n.lower().endswith(".pdf"):
                scan(f.read(n), z.stem)
