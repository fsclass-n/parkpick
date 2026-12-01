# -*- coding: utf-8 -*-
"""docs/프로젝트_발표자료.pptx → present.html 용 자산(assets/slides) 생성

- 슬라이드 이미지: PowerPoint(COM)로 1920x1080 PNG 내보내기 → ffmpeg 로 JPG 변환
- 발표 노트·제목: python-pptx 로 추출 → assets/slides/slides.js (window.SLIDES)
PPTX 를 고친 뒤 이 스크립트를 다시 실행하면 온라인 발표 화면이 갱신됩니다.
필요: Windows + PowerPoint, ffmpeg, python-pptx   실행: python docs/tools/export_present_assets.py
"""
import json
import os
import subprocess
import tempfile

from pptx import Presentation

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PPTX = os.path.join(ROOT, "docs", "프로젝트_발표자료.pptx")
OUT = os.path.join(ROOT, "assets", "slides")
os.makedirs(OUT, exist_ok=True)
tmp = os.path.join(tempfile.gettempdir(), "parkpick_present_export")
os.makedirs(tmp, exist_ok=True)
for f in os.listdir(tmp):
    os.remove(os.path.join(tmp, f))
for f in os.listdir(OUT):
    if f.endswith(".jpg"):
        os.remove(os.path.join(OUT, f))

ps = (
    "$p=New-Object -ComObject PowerPoint.Application;"
    f"$d=$p.Presentations.Open('{PPTX}',1,0,0);"
    f"$d.Export('{tmp}','PNG',1920,1080);$d.Close();$p.Quit()"
)
subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)

prs = Presentation(PPTX)
slides = []
for i, s in enumerate(prs.slides, 1):
    png = next(os.path.join(tmp, f) for f in os.listdir(tmp) if f.lower() in (f"슬라이드{i}.png", f"slide{i}.png"))
    jpg = os.path.join(OUT, f"s{i:02d}.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", png, "-q:v", "3", jpg], check=True)
    best, size = "", 0
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.size and r.font.size > size and len(r.text.strip()) >= 4 and not r.text.strip().replace(',', '').replace('.', '').isdigit():
                        best, size = r.text.strip(), r.font.size
    title = "parkpick — CCTV가 빈 자리 안내판이 됩니다" if i == 1 else best
    notes = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
    slides.append({"img": f"assets/slides/s{i:02d}.jpg", "title": title, "notes": notes})

with open(os.path.join(OUT, "slides.js"), "w", encoding="utf-8") as f:
    f.write("/* 자동 생성: docs/tools/export_present_assets.py — 직접 수정하지 마세요 */\n")
    f.write("window.SLIDES = " + json.dumps(slides, ensure_ascii=False, indent=1) + ";\n")
print(f"{len(slides)} slides ->", OUT)
