"""
apply_updates.py
Applies all phase/content/image corrections to presentation_final.html.
Run from: c:/Users/Ray/Downloads/presentation_final/
"""

import os
import re
import base64
import sys
sys.stdout.reconfigure(encoding='utf-8')

WORKDIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(WORKDIR, 'presentation_final.html')


# ── Image helpers ──────────────────────────────────────────────────────────────

def b64(filename):
    path = os.path.join(WORKDIR, filename)
    with open(path, 'rb') as f:
        data = f.read()
    ext = os.path.splitext(filename)[1].lower()
    mime = 'image/png' if ext == '.png' else 'image/jpeg'
    return f'data:{mime};base64,{base64.b64encode(data).decode()}'


# ── HTML builders ──────────────────────────────────────────────────────────────

def build_feat_item(icon, strong, desc):
    return (
        f'<li class="feat-item">\n'
        f'<div class="feat-icon">{icon}</div>\n'
        f'<div class="feat-text">\n'
        f'<strong>{strong}</strong>\n'
        f'          {desc}\n'
        f'        </div>\n'
        f'</li>'
    )

def build_slide_inner(badge, title_html, location, feats, img_files, img_alts):
    """
    feats: list of (icon, strong_text, desc_text)
    img_files: list of filenames (1 or 2), or empty list for no photos
    img_alts: list of alt strings
    """
    feat_items = '\n'.join(build_feat_item(*f) for f in feats)

    content = (
        f'<div class="ps-content">\n'
        f'<div class="phase-badge">{badge}</div>\n'
        f'<div class="ps-title">{title_html}</div>\n'
        f'<div class="ps-location">📍 {location}</div>\n'
        f'<div class="ps-div"></div>\n'
        f'<ul class="feat-list">\n'
        f'{feat_items}\n'
        f'</ul>\n'
        f'</div>'
    )

    if img_files:
        photos_class = 'one-photo' if len(img_files) == 1 else 'two-photos'
        img_tags = '\n'.join(
            f'<img alt="{alt}" src="{b64(fn)}">'
            for fn, alt in zip(img_files, img_alts)
        )
        photos = f'<div class="ps-photos {photos_class}">\n{img_tags}\n</div>'
    else:
        photos = ''

    return content + ('\n' + photos if photos else '')


def replace_photo_slide(html, slide_id, new_inner):
    """
    Replace the inner content of a photo-slide div, preserving the outer div tag.
    Handles both the case where the next element is another slide or s10/script.
    """
    start_tag_pattern = f'(<div class="slide photo-slide" id="{slide_id}">)'
    # Lookahead: stop just before next slide OR before s10 OR before <script
    end_lookahead = r'(?=<div class="slide|<script|</body)'

    pattern = start_tag_pattern + r'(.*?)' + end_lookahead

    def replacement(m):
        return m.group(1) + '\n' + new_inner + '\n</div>'

    new_html, count = re.subn(pattern, replacement, html, count=1, flags=re.DOTALL)
    if count == 0:
        raise ValueError(f'Slide {slide_id} not found in HTML')
    print(f'  ✓ Replaced slide {slide_id}')
    return new_html


# ── Slide content definitions ──────────────────────────────────────────────────

SLIDES = {
    's6': {
        'badge': 'Phase 2',
        'title': 'RAW MATERIALS<br/>&amp;<br/>WEAVING',
        'location': '5th Floor — Weaving Department',
        'feats': [
            ('🧵', 'Weaving Department',
             'Precise yarn tension control with fully automatic needle looms ensuring uniform tape quality.'),
            ('⚙️', 'Nylon (Coil) Zipper Production',
             'High-speed coil production intertwining nylon monofilament onto woven tape.'),
            ('📊', 'In-line Quality Monitoring',
             'Constant tension and defect monitoring ensures zero-defect output for every production run.'),
        ],
        'imgs': ['5F weaving.jpg', '5F weaving 2.jpg'],
        'alts': ['Weaving Department', '5F Weaving Line'],
    },
    's7': {
        'badge': 'Phase 3',
        'title': 'SURFACE<br/>TREATMENT',
        'location': '5th Floor — Metal Zone &amp; Painting',
        'feats': [
            ('🎨', 'Pre-painting &amp; Painting',
             'Water-based drum painting and precision finishing for zipper sliders and components.'),
            ('✨', 'Surface Finishing',
             'Advanced coating treatments ensuring durability, colour consistency, and aesthetics of each component.'),
            ('🏭', 'In-house Tooling &amp; Prototyping',
             'Custom puller shape manufacturing using precision tooling — from concept to physical sample within days.'),
        ],
        'imgs': ['5F pre painting.jpg', '5F painting.jpg'],
        'alts': ['Pre-painting Process', 'Painting Line'],
    },
    's8': {
        'badge': 'Phase 4',
        'title': 'CORE ZIPPER<br/>PRODUCTION',
        'location': '4th Floor &amp; 3rd Floor — Assembly Lines',
        'feats': [
            ('🔩', 'Metal Zipper Assembly',
             'Die-casting &amp; precision element stamping for brass, aluminium and zinc alloy metal zippers.'),
            ('🔧', 'Plastic Zipper Assembly',
             'Injection moulding of plastic zipper teeth directly onto tape for durable, lightweight solutions.'),
            ('🧵', 'Nylon Zipper Assembly',
             'High-efficiency sewing and finishing of nylon coil zippers to exact specification.'),
        ],
        'imgs': ['Metal 3F.jpg', 'Plastic 3F.jpg'],
        'alts': ['Metal Zipper Production', 'Plastic Zipper Production'],
    },
    's5': {
        'badge': 'Phase 5',
        'title': 'QUALITY<br/>ASSURANCE<br/>&amp; SAFETY',
        'location': '5th Floor &amp; 3rd Floor — Testing Lab &amp; Safety',
        'feats': [
            ('🔬', 'Physical &amp; Chemical Testing Laboratory',
             'Full suite including tensile strength, colorfastness, slider torque, and comprehensive zipper integrity tests.'),
            ('🧺', 'Wash &amp; Shrinkage Test Machines',
             'In-house simulation of industrial wash cycles verifying durability and dimensional stability.'),
            ('🔍', 'Needle Detection',
             'Comprehensive safety checks on the <strong>3rd Floor</strong> — every piece scanned to guarantee product integrity before release.'),
        ],
        'imgs': ['5F testing room.jpg', '4F 檢針機.jpg'],
        'alts': ['Testing Laboratory', '3F Needle Detector'],
    },
    's4': {
        'badge': 'Phase 6',
        'title': 'COMMITMENT<br/>TO<br/>SUSTAINABILITY',
        'location': 'Roof Level &amp; Ground Floor',
        'feats': [
            ('☀️', 'Solar Panel Rooftop',
             'On-site renewable energy generation significantly reducing our carbon footprint across daily operations.'),
            ('💧', 'Wastewater Recycling Facility',
             'Closed-loop water treatment — 100% recycled, minimising freshwater consumption across dyeing processes.'),
            ('💨', 'Air Purification &amp; Exhaust Treatment',
             'Advanced treatment system ensuring zero harmful emissions — certified to global environmental standards.'),
        ],
        'imgs': ['Roof solar panel.jpg', 'Wastewater Treatment Facility Ground floor.jpg'],
        'alts': ['Solar Panel Rooftop', 'Wastewater Treatment Facility'],
    },
    's9': {
        'badge': 'Phase 7',
        'title': 'WAREHOUSE',
        'location': '1st Floor — Warehouse',
        'feats': [
            ('📦', 'Climate-Controlled Warehouse',
             'Optimal storage conditions for raw materials and finished products awaiting pickup.'),
            ('🗂️', 'Automated Inventory Management',
             'Efficient FIFO tracking and handling of goods — every order visible and ready for dispatch.'),
            ('🚚', 'Streamlined Logistics',
             'Fast and reliable dispatch operations ensuring on-time delivery to DIESEL and other global partners.'),
        ],
        'imgs': ['zipper1.jpeg'],
        'alts': ['Warehouse Operations'],
    },
}

# Phase 8 — new slide (id=s3) inserted before s10
PHASE8 = {
    'badge': 'Phase 8',
    'title': 'FINISHED GOODS<br/>&amp; THE ARCHIVE',
    'location': '4th Floor — Showroom',
    'feats': [
        ('🏛️', 'Newly Curated Showroom',
         'A dedicated space presenting our complete product range — from standard to fully custom luxury solutions.'),
        ('📖', '"Diesel Archive" — Exclusive Room',
         'A curated display of all past and present DIESEL × SHZ collaborations — your history, beautifully presented.'),
        ('♻️', 'Custom Sustainable Swatch Book',
         'Personalised presentation featuring GRS-certified recycled materials and eco-friendly colourways.'),
    ],
    'imgs': ['Sowroom.jpg', 'showroom2.jpg'],
    'alts': ['Showroom', 'Showroom 2'],
}


# ── Agenda text replacements ───────────────────────────────────────────────────

AGENDA_FIXES = [
    # Phase 5: 4F → 3F for needle detector
    (
        '5F &amp; 4F · Testing lab &amp; needle detector',
        '5F &amp; 3F · Testing lab &amp; needle detector'
    ),
    # Phase 7: rename + new sub + append Phase 8
    (
        '<div class="agenda-desc">Logistics &amp; Showroom</div>\n'
        '<div class="agenda-sub">Warehouse &amp; 4F · Finished goods &amp; The Archive</div>\n'
        '</div>\n'
        '</li>',

        '<div class="agenda-desc">Warehouse</div>\n'
        '<div class="agenda-sub">1F · Goods waiting for pickup, etc.</div>\n'
        '</div>\n'
        '</li>\n'
        '<li class="agenda-item">\n'
        '<div class="agenda-time" style="color:var(--gold)">Phase 8</div>\n'
        '<div>\n'
        '<div class="agenda-desc">Finished Goods &amp; The Archive</div>\n'
        '<div class="agenda-sub">4F · Showroom &amp; The Archive</div>\n'
        '</div>\n'
        '</li>'
    ),
]


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    print('Loading HTML…')
    with open(HTML_PATH, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Agenda fixes
    print('\n[1] Patching agenda (s2)…')
    for old, new in AGENDA_FIXES:
        if old not in html:
            print(f'  WARNING: agenda pattern not found:\n    {old[:80]}')
        else:
            html = html.replace(old, new, 1)
            print(f'  ✓ Agenda patch applied: {old[:60]}…')

    # 2. Replace each phase slide
    print('\n[2] Replacing phase slides…')
    for sid, spec in SLIDES.items():
        inner = build_slide_inner(
            spec['badge'], spec['title'], spec['location'],
            spec['feats'], spec['imgs'], spec['alts']
        )
        html = replace_photo_slide(html, sid, inner)

    # 3. Add new Phase 8 slide (id=s3) before s10
    print('\n[3] Inserting Phase 8 slide (s3)…')
    phase8_inner = build_slide_inner(
        PHASE8['badge'], PHASE8['title'], PHASE8['location'],
        PHASE8['feats'], PHASE8['imgs'], PHASE8['alts']
    )
    phase8_slide = (
        f'<div class="slide photo-slide" id="s3">\n'
        f'{phase8_inner}\n'
        f'</div>'
    )
    s10_marker = '<div class="slide" id="s10">'
    if s10_marker not in html:
        raise ValueError('s10 marker not found — cannot insert Phase 8 slide')
    html = html.replace(s10_marker, phase8_slide + s10_marker, 1)
    print('  ✓ Phase 8 slide inserted before s10')

    # 4. Update navigation total
    print('\n[4] Updating TOTAL…')
    if 'const TOTAL = 10;' not in html:
        print('  WARNING: TOTAL = 10 not found, skipping')
    else:
        html = html.replace('const TOTAL = 10;', 'const TOTAL = 11;', 1)
        print('  ✓ TOTAL updated 10 → 11')

    # 5. Save
    print('\n[5] Saving…')
    with open(HTML_PATH, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'  ✓ Saved: {HTML_PATH}')
    print('\nDone. Open presentation_final.html in a browser to verify.')


if __name__ == '__main__':
    main()
