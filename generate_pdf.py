#!/usr/bin/env python3
"""
Premium PDF Generator for Diesel Factory Visit Presentation
Uses Playwright (sync) to capture each slide, then ReportLab to compose the PDF.
"""

import os
import io
import sys
import time
from pathlib import Path
from PIL import Image
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfgen import canvas as rl_canvas
from playwright.sync_api import sync_playwright

# ── Paths ─────────────────────────────────────────────────────────────────────
PRES_DIR = Path(r"c:\Users\User\Downloads\diesel visit\presentation_final")
HTML_FILE = PRES_DIR / "presentation_final.html"
OUTPUT_PDF = PRES_DIR / "Diesel_Factory_Visit_2026_Premium.pdf"

# ── Page layout (landscape A4) ────────────────────────────────────────────────
PAGE_W, PAGE_H = landscape(A4)   # 841.89 x 595.28 pts

# ── Brand colours ─────────────────────────────────────────────────────────────
C_DARK  = colors.HexColor("#0D0D0D")
C_RED   = colors.HexColor("#E8001C")
C_GOLD  = colors.HexColor("#C8A84B")
C_MID   = colors.HexColor("#A0A0A0")
C_WHITE = colors.white

NUM_SLIDES = 10


# ── 1. Screenshot via Playwright ───────────────────────────────────────────────
def capture_slides():
    html_url = HTML_FILE.as_uri()
    screenshots = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
        ctx = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = ctx.new_page()

        print(f"  → Loading: {html_url}")
        page.goto(html_url, wait_until="networkidle", timeout=60_000)
        time.sleep(2)   # let fonts/images settle

        for i in range(NUM_SLIDES):
            slide_n = i + 1
            print(f"  → Slide {slide_n}/{NUM_SLIDES}", end="", flush=True)

            if i > 0:
                page.keyboard.press("ArrowRight")
                time.sleep(0.9)          # animation

            png = page.screenshot(
                type="png",
                clip={"x": 0, "y": 0, "width": 1920, "height": 1080},
            )
            screenshots.append(png)
            print(" ✓")

        browser.close()

    return screenshots


# ── 2. Add header / footer ─────────────────────────────────────────────────────
def stamp_page(c: rl_canvas.Canvas, page_num: int, total: int):
    c.saveState()

    FOOTER_H = 9 * mm

    # Dark footer strip
    c.setFillColor(C_DARK)
    c.rect(0, 0, PAGE_W, FOOTER_H, fill=1, stroke=0)

    # Footer centred text
    c.setFillColor(C_MID)
    c.setFont("Helvetica", 6.5)
    c.drawCentredString(
        PAGE_W / 2, FOOTER_H * 0.38,
        "Shun Hing Zipper Company Limited  ·  Diesel Visit — Feb 2026  ·  CONFIDENTIAL",
    )

    # Page number (right, gold)
    c.setFillColor(C_GOLD)
    c.setFont("Helvetica-Bold", 6.5)
    c.drawRightString(PAGE_W - 10 * mm, FOOTER_H * 0.38, f"{page_num} / {total}")

    # Top accent bar (red + gold split)
    bar_h = 2 * mm
    c.setFillColor(C_RED)
    c.rect(0, PAGE_H - bar_h, PAGE_W * 0.55, bar_h, fill=1, stroke=0)
    c.setFillColor(C_GOLD)
    c.rect(PAGE_W * 0.55, PAGE_H - bar_h, PAGE_W * 0.45, bar_h, fill=1, stroke=0)

    c.restoreState()


# ── 3. Build PDF ───────────────────────────────────────────────────────────────
def build_pdf(screenshots):
    FOOTER_H = 9 * mm
    TOP_BAR  = 2 * mm

    c = rl_canvas.Canvas(str(OUTPUT_PDF), pagesize=(PAGE_W, PAGE_H))
    c.setTitle("DIESEL Factory Visit — Shun Hing Zipper Company Limited")
    c.setAuthor("Shun Hing Zipper Company Limited")
    c.setSubject("Diesel Factory Visit — Feb / Mar 2026")
    c.setCreator("SHZ PDF Generator")

    total = len(screenshots)

    for idx, png_bytes in enumerate(screenshots):
        page_num = idx + 1
        print(f"  → Page {page_num}/{total}", end="", flush=True)

        # Dark background
        c.setFillColor(C_DARK)
        c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

        # Drawable area
        draw_x = 0
        draw_y = FOOTER_H
        draw_w = PAGE_W
        draw_h = PAGE_H - FOOTER_H - TOP_BAR

        # Scale image to fit (letterbox)
        img = Image.open(io.BytesIO(png_bytes))
        iw, ih = img.size
        scale = min(draw_w / iw, draw_h / ih)
        fw = iw * scale
        fh = ih * scale
        ox = draw_x + (draw_w - fw) / 2
        oy = draw_y + (draw_h - fh) / 2

        c.drawImage(
            io.BytesIO(png_bytes),
            ox, oy, width=fw, height=fh,
            preserveAspectRatio=True,
            mask="auto",
        )

        # Header / footer
        stamp_page(c, page_num, total)
        print(" ✓")

        if page_num < total:
            c.showPage()

    c.save()
    print(f"\n  PDF saved → {OUTPUT_PDF}")
    file_size_mb = OUTPUT_PDF.stat().st_size / (1024 * 1024)
    print(f"  File size: {file_size_mb:.1f} MB")


# ── Main ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 62)
    print(" Diesel Factory Visit — Premium PDF Generator")
    print("=" * 62)

    print("\n[1/2] Capturing slides …")
    slides = capture_slides()
    print(f"  Captured {len(slides)} slides.")

    print("\n[2/2] Composing PDF …")
    build_pdf(slides)

    print("\n✅  All done!")
