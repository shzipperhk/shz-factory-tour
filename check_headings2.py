with open('presentation_final.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

import re
parts = text.split('<div class=\"slide\" id=\"')
for i, p in enumerate(parts):
    if i == 0: continue
    slide_id = p.split('\"')[0]
    h = re.search(r'<h[1-6][^>]*>(.*?)</h[1-6]>', p, re.IGNORECASE | re.DOTALL)
    heading = h.group(1).strip() if h else 'No Heading'
    heading = re.sub(r'<[^>]+>', '', heading)[:40].replace('\n', ' ')
    imgs = re.findall(r'<img[^>]+>', p)
    print(f'Slide {slide_id}: {heading} ({len(imgs)} images)')
