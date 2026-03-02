
import requests
from bs4 import BeautifulSoup

url = "http://sf.ruc.edu.cn/xzyj/szdw/zzjs/axm/index.htm"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Referer': 'http://sf.ruc.edu.cn/'
}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print(f"Status: {resp.status_code}")
print(f"Title: {soup.title.string if soup.title else 'No Title'}")
print(f"Content Preview: {resp.text[:500]}")
for a in soup.find_all('a'):
    text = a.get_text(strip=True)
    if not text: continue
    if "教授" in text or "学系" in text or len(text) > 2:
        print(f"[{text}] -> {a.get('href')}")
