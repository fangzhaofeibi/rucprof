
import requests
from bs4 import BeautifulSoup

url = "http://sf.ruc.edu.cn/xzyj/szdw/zzjs/index.htm"
headers = {'User-Agent': 'Mozilla/5.0'}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print(f"Title: {soup.title}")
print(f"Links count: {len(soup.find_all('a'))}")
for a in soup.find_all('a'):
    href = a.get('href')
    text = a.get_text(strip=True)
    if href and ('教授' in text or 'szdw' in str(href) or 'zzjs' in str(href)):
        print(f"[{text}] -> {href}")
