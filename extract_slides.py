from bs4 import BeautifulSoup

with open('presentation_final.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

slides = soup.find_all('div', class_='slide')
for i, slide in enumerate(slides):
    slide_id = slide.get('id', 'no-id')
    title_div = slide.find('div', class_='ps-title')
    title = title_div.text.strip().replace('\n', ' ') if title_div else 'No Title'
    if title == 'No Title':
        title_div = slide.find('div', class_='title')
        title = title_div.text.strip().replace('\n', ' ') if title_div else 'No Title'
    
    badge_div = slide.find('div', class_='phase-badge')
    badge = badge_div.text.strip() if badge_div else 'No Badge'

    print(f"Slide {i+1}: ID={slide_id}, Badge={badge}, Title={title}")
