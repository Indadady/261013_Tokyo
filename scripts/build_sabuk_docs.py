"""Rebuild 4 category PDFs for Jeongseon docs portal from Sabuk MS source files."""
from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path

import fitz

SRC = Path(
    r"G:\내 드라이브\1.여행행사관련\2.2026 행사"
    r"\1.진행후\260519 사북중 일본_오사카_진행\9.출발전서류"
)
LOCAL = SRC / "사북중학교-학교제출서류_일본현지"
OUT = Path(__file__).resolve().parent.parent / "files" / "demo-sabuk"
HTML_OUT = OUT / "html"


def append_path(writer: fitz.Document, path: Path) -> None:
    if path.suffix.lower() == ".pdf":
        src = fitz.open(path)
        start = writer.page_count
        writer.insert_pdf(src)
        src.close()
        print(f"  + PDF {path.name} (+{writer.page_count - start}p)")
        return
    if path.suffix.lower() in {".jpg", ".jpeg", ".png"}:
        img = fitz.open(path)
        pdf_bytes = img.convert_to_pdf()
        img.close()
        src = fitz.open(stream=pdf_bytes, filetype="pdf")
        writer.insert_pdf(src)
        src.close()
        print(f"  + IMG {path.name}")
        return
    raise ValueError(f"Unsupported file: {path}")


def append_zip_pdf(writer: fitz.Document, zip_path: Path) -> None:
    with zipfile.ZipFile(zip_path) as zf:
        name = next(n for n in zf.namelist() if n.lower().endswith(".pdf"))
        data = zf.read(name)
    src = fitz.open(stream=data, filetype="pdf")
    start = writer.page_count
    writer.insert_pdf(src)
    src.close()
    print(f"  + ZIP {zip_path.name} (+{writer.page_count - start}p)")


def save(writer: fitz.Document, out: Path) -> tuple[int, int]:
    out.parent.mkdir(parents=True, exist_ok=True)
    writer.save(out, garbage=4, deflate=True)
    pages = writer.page_count
    writer.close()
    kb = out.stat().st_size // 1024
    print(f"  => {out.name}: {pages} pages, {kb} KB\n")
    return pages, kb


def copy_html_assets() -> None:
    HTML_OUT.mkdir(parents=True, exist_ok=True)
    copies = {
        LOCAL / "호텔 조식정보_ 사북중.html": HTML_OUT / "hotel-breakfast.html",
        LOCAL / "식당_예약확인서_사북중-1.html": HTML_OUT / "restaurant-reservation.html",
    }
    for src, dst in copies.items():
        shutil.copy2(src, dst)
        print(f"Copied HTML -> {dst.name}")


def build() -> dict[str, dict]:
    categories = {
        "01-accommodation.pdf": [
            LOCAL / "Welina中之島.pdf",
        ],
        "02-vehicle.pdf": [
            SRC / "사북중 (5.19, 22) 차량서류.zip",
            LOCAL / "젯트버스.pdf",
        ],
        "03-meals.pdf": [
            LOCAL / "식당자료.pdf",
            LOCAL / "営業許可書ほたる　新.pdf",
            LOCAL / "Taru営業許可証.pdf",
            LOCAL / "一品営業許可書.jpg",
            LOCAL / "情　許可書.jpeg",
            LOCAL / "ほたる（事業活動総合保険）証券.pdf",
            LOCAL / "TARU（事業活動総合保険）証券.pdf",
            LOCAL / "情(事業活動総合保険）証券 13年5月21日まで.pdf",
            LOCAL / "信和株式会社様  賠償責任保険契約証明書.pdf",
        ],
        "04-insurance-safety.pdf": [
            SRC / "보험 - 58 PAX.pdf",
            LOCAL / "가이드관련" / "김동욱, 한주연 성범죄 동의서.pdf",
            LOCAL / "가이드관련" / "김동욱 TC앞.jpg",
            LOCAL / "가이드관련" / "김동욱 TC뒤.jpg",
            LOCAL / "가이드관련" / "김동욱 안전.png",
            LOCAL / "가이드관련" / "한주연 TC 앞.jpg",
            LOCAL / "가이드관련" / "한주연 TC 뒤.jpg",
            LOCAL / "가이드관련" / "한주연 안전.png",
            SRC / "5.19일- 22일 사북중학교 서류 (산아리관광).zip",
        ],
    }

    manifest: dict[str, dict] = {}
    for out_name, items in categories.items():
        print(f"Building {out_name}")
        writer = fitz.open()
        for item in items:
            if item.suffix.lower() == ".zip":
                append_zip_pdf(writer, item)
            else:
                append_path(writer, item)
        pages, kb = save(writer, OUT / out_name)
        manifest[out_name] = {"pages": pages, "kb": kb}

    print("Copying HTML supplements")
    copy_html_assets()
    return manifest


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    manifest = build()
    print("=== MANIFEST ===")
    for name, info in manifest.items():
        print(f"{name}: {info['pages']} pages, {info['kb']} KB")
