
import requests
from bs4 import BeautifulSoup

url = "http://stat.ruc.edu.cn/szdw/zzjs/index.htm"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Referer': 'http://stat.ruc.edu.cn/'
}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print(f"Status: {resp.status_code}")
items = soup.select("a[href*='jszy']")
print(f"Found {len(items)} items with css `a[href*='jszy']`")
if not items:
    print("Dumping all links:")
    for a in soup.find_all('a'):
        print(f"{a.get_text(strip=True)} -> {a.get('href')}")
else:
    print(f"First item: {items[0]}")
