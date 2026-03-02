
import requests
from bs4 import BeautifulSoup

url = "http://ai.ruc.edu.cn/academicfaculty/szdwn/index.htm"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0 Safari/537.36'
}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print(f"Status: {resp.status_code}")
items = soup.select("ul.teacher-list li a")
print(f"Found {len(items)} items via ul.teacher-list li a")

if not items:
    # Try finding any link that looks like a profile
    print("Dumping all links:")
    for a in soup.find_all('a'):
        href = a.get('href', '')
        text = a.get_text(strip=True)
        if href and len(text) > 1: # Just dump meaningful links
             print(f"[{text}] -> {href}")
