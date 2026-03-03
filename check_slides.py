import re

with open('presentation_final.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

# Find all slides
slides = re.findall(r'<div[^>]*class=\"[^\"]*slide[^\"]*\"[^>]*id=\"([^\"]+)\"[^>]*>', text)
print("Slides with id:", slides)

slides2 = re.findall(r'<div class=\"slide\" id=\"([^\"]+)\">', text)
print("Slides exact match:", slides2)

all_sections = re.findall(r'<section[^>]*id=\"([^\"]+)\"[^>]*>', text)
print("Sections with id:", all_sections)

all_div_ids = re.findall(r'<div[^>]*id=\"(slide\d+)\"[^>]*>', text)
print("Divs with id slideX:", all_div_ids)
