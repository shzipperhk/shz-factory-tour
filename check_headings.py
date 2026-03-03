import re

with open('presentation_final.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

slides_match = re.finditer(r'<div[^>]*class=\"[^\"]*slide[^\"]*\"[^>]*id=\"([^\"]+)\"[^>]*>(.*?)</div>\s*(?=<div[^>]*class=\"[^\"]*slide[^\"]*|\Z)', text, re.DOTALL)

for match in slides_match:
    slide_id = match.group(1)
    content = match.group(2)
    heading_match = re.search(r'<h[1-6][^>]*>(.*?)</h[1-6]>', content, re.IGNORECASE | re.DOTALL)
    heading = heading_match.group(1).strip() if heading_match else 'No heading'
    # strip html tags from heading
    heading = re.sub(r'<[^>]+>', '', heading)
    
    # count images
    img_count = len(re.findall(r'<img[^>]+>', content))
    print(f"Slide {slide_id}: Heading: {heading[:50]}, Images: {img_count}")
