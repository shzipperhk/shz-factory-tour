import os
import base64
from bs4 import BeautifulSoup

def get_base64_image(filename):
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        return ""
    with open(filename, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode('utf-8')
    return f"data:image/jpeg;base64,{b64}"

with open('presentation_final.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

# Update Agenda (Slide 2)
agenda_html = """
<div class="feat-text agenda-list" style="margin-top: 30px;">
  <ul>
    <li class="agenda-item"><span class="agenda-phase">Phase 1</span><div class="agenda-content"><strong>Welcome &amp; Introduction</strong><span class="agenda-loc">4F Reception Area · Welcome Drink &amp; Overview</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 2</span><div class="agenda-content"><strong>Raw Materials &amp; Weaving</strong><span class="agenda-loc">5F · From raw yarn to woven tape</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 3</span><div class="agenda-content"><strong>Surface Treatment</strong><span class="agenda-loc">5F · Pre-painting &amp; painting processes for sliders</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 4</span><div class="agenda-content"><strong>Core Zipper Production</strong><span class="agenda-loc">4F &amp; 3F · Nylon, Metal &amp; Plastic zipper assembly</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 5</span><div class="agenda-content"><strong>Quality Assurance &amp; Safety</strong><span class="agenda-loc">5F &amp; 3F · Testing lab &amp; needle detector</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 6</span><div class="agenda-content"><strong>Sustainability &amp; ESG</strong><span class="agenda-loc">Roof &amp; G/F · Solar power, air &amp; wastewater treatment</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 7</span><div class="agenda-content"><strong>Warehouse</strong><span class="agenda-loc">1F · Goods waiting for pickup, etc.</span></div></li>
    <li class="agenda-item"><span class="agenda-phase">Phase 8</span><div class="agenda-content"><strong>Finished goods &amp; The Archive</strong><span class="agenda-loc">4F · Showroom &amp; The Archive</span></div></li>
  </ul>
</div>
"""
agenda_slide = soup.find('div', id='s2')
if agenda_slide:
    old_agenda = agenda_slide.find('div', class_='agenda-list')
    if old_agenda:
        new_agenda = BeautifulSoup(agenda_html, 'html.parser')
        old_agenda.replace_with(new_agenda)

# Defs of new slides
slides_data = [
    {
        "id": "s3", "badge": "Phase 2", "title": "RAW MATERIALS<br/>&amp; WEAVING", "loc": "📍 5th Floor — Weaving Department",
        "feats": [
            ("Weaving Department", "Precise yarn tension control with fully automatic needle looms ensuring uniform tape quality."),
            ("Nylon (Coil) Zipper Production", "High-speed coil production intertwining nylon monofilament onto woven tape."),
            ("In-line Quality Monitoring", "Constant tension and defect monitoring during the weaving process.")
        ],
        "imgs": ["5F weaving.jpg", "5F weaving 2.jpg"]
    },
    {
        "id": "s4", "badge": "Phase 3", "title": "SURFACE TREATMENT", "loc": "📍 5th Floor — Metal Zone & Painting",
        "feats": [
            ("Pre-painting & Painting", "Water-based drum painting and precision finishing for zipper sliders."),
            ("Surface Finishing", "Advanced treatments to ensuring durability and aesthetics of zippers."),
            ("In-house Tooling & Prototyping", "Custom puller shape manufacturing using precision tooling.")
        ],
        "imgs": ["5F pre painting.jpg", "5F painting.jpg"]
    },
    {
        "id": "s5", "badge": "Phase 4", "title": "CORE ZIPPER<br/>PRODUCTION", "loc": "📍 4th Floor & 3rd Floor — Assembly Lines",
        "feats": [
            ("Metal Zipper Assembly", "Die-casting & precision element stamping for metal zippers."),
            ("Plastic Zipper Assembly", "Injection molding of plastic zipper teeth directly onto the tape."),
            ("Nylon Zipper Assembly", "High-efficiency sewing and finishing of nylon coil zippers.")
        ],
        "imgs": ["Metal 3F.jpg", "Plastic 3F.jpg"]
    },
    {
        "id": "s6", "badge": "Phase 5", "title": "QUALITY ASSURANCE<br/>&amp; SAFETY", "loc": "📍 5th Floor & 3rd Floor — Testing Lab & Safety",
        "feats": [
            ("Physical & Chemical Testing Laboratory", "Full suite of tests including tensile strength, colorfastness, and durability."),
            ("Wash & Shrinkage Test Machines", "In-house simulation of industrial washes ensuring zipper performance."),
            ("Needle Detection", "Comprehensive safety checks on the 3rd floor to guarantee product integrity.")
        ],
        "imgs": ["5F testing room.jpg", "4F 檢針機.jpg"]
    },
    {
        "id": "s7", "badge": "Phase 6", "title": "COMMITMENT TO<br/>SUSTAINABILITY", "loc": "📍 Roof Level & Ground Floor",
        "feats": [
            ("Solar Panel Rooftop", "On-site renewable energy generation reducing the carbon footprint."),
            ("Wastewater Recycling Facility", "Closed-loop water treatment system minimizing environmental impact."),
            ("Air Purification & Exhaust Treatment", "Advanced treatment ensuring emissions meet environmental standards.")
        ],
        "imgs": ["Roof solar panel.jpg", "Wastewater Treatment Facility Ground floor.jpg"]
    },
    {
        "id": "s8", "badge": "Phase 7", "title": "WAREHOUSE<br/>&amp; LOGISTICS", "loc": "📍 1st Floor — Warehouse",
        "feats": [
            ("Climate-Controlled Warehouse", "Optimal storage conditions for raw materials and finished products."),
            ("Automated Inventory Management", "Efficient tracking and handling of goods waiting for pickup."),
            ("Streamlined Logistics", "Fast and reliable dispatch ensuring on-time delivery.")
        ],
        "imgs": []
    },
    {
        "id": "s9", "badge": "Phase 8", "title": "FINISHED GOODS<br/>&amp; THE ARCHIVE", "loc": "📍 4th Floor — Showroom & Archive",
        "feats": [
            ("Newly Curated Showroom", "A dedicated space presenting the latest and most innovative zipper collections."),
            ('"Diesel Archive" — Exclusive Room', "A curated display of signature zipper designs developed specifically for Diesel."),
            ("Custom Sustainable Swatch Book", "Personalised presentation tools highlighting eco-friendly product ranges.")
        ],
        "imgs": ["Sowroom.jpg", "showroom2.jpg"]
    }
]

# Create HTML for slides
new_slides_html = ""
for s in slides_data:
    feats_html = ""
    for h, p in s["feats"]:
        feats_html += f'''
        <div class="feat-text">
          <h3>{h}</h3>
          <p>{p}</p>
        </div>'''
        
    imgs_html = ""
    if s["imgs"]:
        imgs_html = f'<div class="ps-photos {"two-photos" if len(s["imgs"]) == 2 else "one-photo"}">\n'
        for img in s["imgs"]:
            b64 = get_base64_image(img)
            imgs_html += f'<img src="{b64}" alt="Photo">\n'
        imgs_html += '</div>'
    
    slide_html = f'''
    <div class="slide" id="{s['id']}">
      <div class="ps-left" {'' if s["imgs"] else 'style="width: 100%;"'}>
        <div class="phase-badge">{s['badge']}</div>
        <div class="ps-title">{s['title']}</div>
        <div class="ps-location">{s['loc']}</div>
        <div class="features-grid">
          {feats_html}
        </div>
      </div>
      <div class="ps-right" {'' if s["imgs"] else 'style="display: none;"'}>
        {imgs_html}
      </div>
    </div>
    '''
    new_slides_html += slide_html

# Also add the thank you slide (s10)
s10_html = '''
<div class="slide" id="s10">
  <div class="thank-you-slide">
    <div class="ty-text">
      <h2>THANK YOU FOR YOUR VISIT</h2>
      <p>We hope you gained valuable insights into our state-of-the-art manufacturing processes.</p>
    </div>
  </div>
</div>
'''
new_slides_html += s10_html

# Replace S3 to S10 elements
container = soup.find('div', class_='slides-container')
if container:
    # Remove existing slides from S3 to S10, and also any old phase slides that had weird IDs like S6, S7
    for slide in container.find_all('div', class_='slide'):
        if slide.get('id') not in ['s1', 's2']:
            slide.extract()
            
    # Append the new slides to container
    container.append(BeautifulSoup(new_slides_html, 'html.parser'))

# Find the script tag and update const TOTAL = 9; to const TOTAL = 10;
script_tag = soup.find_all('script')[-1]
if script_tag and "TOTAL" in script_tag.string:
    script_tag.string = script_tag.string.replace('const TOTAL = 9;', 'const TOTAL = 10;')

with open('presentation_final.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print("Rebuild of slides 3 to 10 completed.")
