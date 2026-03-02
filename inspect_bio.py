
import requests
from bs4 import BeautifulSoup

url = "http://stat.ruc.edu.cn/jszy/zf/index.html"
headers = {'User-Agent': 'Mozilla/5.0'}
resp = requests.get(url, headers=headers)
resp.encoding = resp.apparent_encoding
soup = BeautifulSoup(resp.text, 'html.parser')

print("--- Checking significant divs ---")
# Print all div classes to guess
for div in soup.find_all('div'):
    if div.get('class'):
        print(f"Div class: {div.get('class')}")
        # Print first few chars of text if it looks like content
        text = div.get_text(strip=True)
        if len(text) > 50:
             print(f"  Content preview: {text[:100]}...")

print("--- Checking for specific text ---")
# Find where "个人简介" or "教育背景" is located
target = soup.find(string=lambda t: t and ("个人简介" in t or "教育背景" in t))
if target:
    print(f"Found keyword '{target}'. Parent tags:")
    p = target.parent
    while p and p.name != 'body':
        print(f"  Tag: {p.name}, Class: {p.get('class')}")
        p = p.parent
