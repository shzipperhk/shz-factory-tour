from bs4 import BeautifulSoup

with open('presentation_final.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

slides = soup.find_all('div', class_='slide')
for i, slide in enumerate(slides):
    slide_id = slide.get('id', 'no-id')
    print(f"--- Slide {i+1} ({slide_id}) ---")
    
    # Just print the text of the important div parts
    ps_content = slide.find('div', class_='ps-content')
    if ps_content:
        for p in ps_content.find_all(['div', 'li']):
            text = p.get_text(strip=True)
            if len(text) > 0 and 'ps-div' not in p.get('class', []):
                print(text)
    else:
        print("No ps-content")
    print("\n")
