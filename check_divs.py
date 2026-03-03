import re

with open('presentation_final.html', 'r', encoding='utf-8', errors='ignore') as f:
    text = f.read()

# Find all divs with id="sX"
divs = re.findall(r'<div[^>]+id=\"s\d+\"[^>]*>', text)
for d in divs:
    print("Found div:", d)
