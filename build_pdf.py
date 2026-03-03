#!/usr/bin/env python3
"""
Build premium PDF from slide screenshots already captured.
"""
import glob, io, sys
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas as rl_canvas

ARTIFACTS = Path(r"C:\Users\User\.gemini\antigravity\brain\b19e2d8a-807e-436c-b7c1-856f97d7eede")
OUTPUT_PDF = Path(r"c:\Users\User\Downloads\diesel visit\presentation_final\Diesel_Factory_Visit_2026_Premium.pdf")

PAGE_W, PAGE_H = landscape(A4)
C_DARK = colors.HexColor("#0D0D0D")
C_RED  = colors.HexColor("#E8001C")
C_GOLD = colors.HexColor("#C8A84B")
C_MID  = colors.HexColor("#A0A0A0")

def stamp(c, n, total):
    FH = 9*mm
    c.saveState()
    c.setFillColor(C_DARK);  c.rect(0, 0, PAGE_W, FH, fill=1, stroke=0)
    c.setFillColor(C_MID);   c.setFont("Helvetica", 6.5)
    c.drawCentredString(PAGE_W/2, FH*0.38,
        "Shun Hing Zipper Company Limited  ·  Diesel Visit — Feb 2026  ·  CONFIDENTIAL")
    c.setFillColor(C_GOLD);  c.setFont("Helvetica-Bold", 6.5)
    c.drawRightString(PAGE_W-10*mm, FH*0.38, f"{n} / {total}")
    BH = 2*mm
    c.setFillColor(C_RED);  c.rect(0, PAGE_H-BH, PAGE_W*0.55, BH, fill=1, stroke=0)
    c.setFillColor(C_GOLD); c.rect(PAGE_W*0.55, PAGE_H-BH, PAGE_W*0.45, BH, fill=1, stroke=0)
    c.restoreState()

# Find all slide screenshots (sorted)
slides = sorted(ARTIFACTS.glob("slide_0*.png"))
if not slides:
    print("ERROR: No slide screenshots found in", ARTIFACTS); sys.exit(1)
print(f"Found {len(slides)} slide images.")

c = rl_canvas.Canvas(str(OUTPUT_PDF), pagesize=(PAGE_W, PAGE_H))
c.setTitle("DIESEL Factory Visit — Shun Hing Zipper Company Limited")
c.setAuthor("Shun Hing Zipper Company Limited")
c.setSubject("Diesel Factory Visit — Feb / Mar 2026")
c.setCreator("SHZ PDF Generator")

FOOTER_H = 9*mm
TOP_BAR  = 2*mm
total = len(slides)

for idx, path in enumerate(slides):
    n = idx + 1
    print(f"  Page {n}/{total}: {path.name}", end="", flush=True)

    img = Image.open(path)
    iw, ih = img.size

    # Dark background
    c.setFillColor(C_DARK); c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    # Drawable area
    dw = PAGE_W
    dh = PAGE_H - FOOTER_H - TOP_BAR
    scale = min(dw/iw, dh/ih)
    fw, fh = iw*scale, ih*scale
    ox = (dw - fw) / 2
    oy = FOOTER_H + (dh - fh) / 2

    c.drawImage(str(path), ox, oy, width=fw, height=fh,
                preserveAspectRatio=True, mask="auto")
    stamp(c, n, total)
    print(" ✓")

    if n < total:
        c.showPage()

c.save()
sz = OUTPUT_PDF.stat().st_size / (1024*1024)
print(f"\n✅ PDF saved → {OUTPUT_PDF}")
print(f"   Size: {sz:.1f} MB  |  Pages: {total}")
