from bs4 import BeautifulSoup
import re

with open('presentation_final.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

slides = soup.find_all('div', class_='slide')
if not slides:
    print("No slides found")
    exit(1)

parent = slides[0].parent

# Map of slides
slide_map = { s.get('id'): s for s in slides }

# Expected order
order = ['s1', 's2', 's6', 's7', 's8', 's5', 's4', 's9', 's10']

# Remove all slides from parent
for s in slides:
    s.extract()

# Define updates
updates = {
    's6': {'badge': 'Phase 2'},
    's7': {'badge': 'Phase 3'},
    's8': {'badge': 'Phase 4', 'title': 'CORE ZIPPER<br>PRODUCTION'},
    's5': {'badge': 'Phase 5'},
    's4': {'badge': 'Phase 6'},
    's9': {'badge': 'Phase 7'},
}

# Append in new order
for sid in order:
    if sid not in slide_map:
        print(f"Missing slide {sid}")
        continue
    
    s = slide_map[sid]
    
    # Update badge and title
    if sid in updates:
        badge_div = s.find('div', class_='phase-badge')
        if badge_div and 'badge' in updates[sid]:
            badge_div.string = updates[sid]['badge']
            
        title_div = s.find('div', class_='ps-title')
        if title_div and 'title' in updates[sid]:
            title_div.clear()
            title_div.append(BeautifulSoup(updates[sid]['title'], 'html.parser'))
            
    # Append back to parent
    parent.append(s)

# Save the modified HTML
html_output = str(soup)
# Make sure we don't mess up formatting completely. BS4 can alter self-closing tags, but usually it's fine for HTML5.
with open('presentation_final.html', 'w', encoding='utf-8') as f:
    f.write(html_output)

print("Reordering and updates complete.")
