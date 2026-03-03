from bs4 import BeautifulSoup

with open('presentation_final.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

script = soup.find('script')
if script:
    parent = script.parent
    script.extract()
    parent.append(script)

with open('presentation_final.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print("Script moved to end.")
